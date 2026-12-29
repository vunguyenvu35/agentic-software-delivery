#!/usr/bin/env bash
# Checks build-once.sh in throwaway repos. Run: templates/scripts/test-build-once.sh
set -uo pipefail
BO="$(cd "$(dirname "$0")" && pwd)/build-once.sh"
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
export BUILD_HOME="$W/home" GIT_CONFIG_GLOBAL=/dev/null GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t
fail=0
ok() { if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1: expected [$2], got [$3]"; fail=1; fi; }
builds() { wc -l <"$W/count" | tr -d ' '; }
role() { local r=$1 d=$2; shift 2; (cd "$d" && BUILD_ROLE=$r "$BO" "$@" 2>>"$W/err"); }

mkdir "$W/main"; cd "$W/main"; git init -q -b main; : >"$W/count"
printf 'dist/\n' >.gitignore; echo v1 >app.txt; mkdir docs; echo d >docs/a.md
cat >build-once.conf <<C
BUILD_CMD="echo x >>$W/count; mkdir -p dist; sleep 1; cp app.txt dist/app; if [ -f slow ]; then sleep 2; fi"
BUILD_OUT="dist"
BUILD_IGNORE="^docs/"
BUILD_TOOLCHAIN="echo tool-1"
C
git add -A; git commit -qm init
git worktree add -q -b feat "$W/eng"; cd "$W/eng"; echo v2 >app.txt; git commit -qam feat

role tester "$W/eng" get >/dev/null; ok "Tester cannot build when nothing is stored" 3 $?
ok "Engineer builds" BUILT "$(role eng "$W/eng" build | head -1 | cut -d' ' -f1)"
echo report >docs/handoff.md; git add -A; git commit -qm handoff
git worktree add -q --detach "$W/tst" feat
ok "Tester reuses after a docs-only commit" REUSED "$(role tester "$W/tst" get | head -1 | cut -d' ' -f1)"
ok "Tester gets the Engineer's files" v2 "$(cat "$W/tst/dist/app")"
cd "$W/main"; git merge -q --no-ff -m merge feat
ok "PM reuses after merging an up-to-date branch" REUSED "$(role pm "$W/main" build | head -1 | cut -d' ' -f1)"
ok "One build for three roles" 1 "$(builds)"

echo v3 >app.txt; role pm "$W/main" build >/dev/null; ok "Uncommitted source is refused" 4 $?
git commit -qam v3
ok "Changed source is rebuilt" BUILT "$(role pm "$W/main" build | head -1 | cut -d' ' -f1)"
ok "Profile gives a separate build" BUILT "$(BUILD_PROFILE=debug role pm "$W/main" build | head -1 | cut -d' ' -f1)"

# three roles ask for the same new source at the same moment
echo v4 >app.txt; git commit -qam v4; git -C "$W/eng" checkout -q --detach main; git -C "$W/tst" checkout -q --detach main
before=$(builds)
for d in main eng tst; do role "$d" "$W/$d" build >"$W/out.$d" & done; wait
ok "Three simultaneous requests, one build" 1 "$(( $(builds) - before ))"
ok "The other two reuse it" 2 "$(cat "$W"/out.* | grep -c '^REUSED')"

# a reader that stops early must not trigger a second build
before=$(builds); (cd "$W/main" && "$BO" build 2>/dev/null | head -1 >/dev/null; "$BO" get 2>"$W/pipe" | true)
ok "A closed pipe is not a missing build" "0 0" "$(( $(builds) - before )) $(grep -c 'no stored' "$W/pipe")"

# heavy commands never overlap, also from another repo
mkdir "$W/other"; : >"$W/log"
for i in 1 2 3 4; do role "r$i" "$W/other" run bash -c "echo start >>$W/log; sleep 0.4; echo end >>$W/log" & done; wait
ok "Heavy commands run one after another" "start end start end start end start end" "$(tr '\n' ' ' <"$W/log" | sed 's/ $//')"
role x "$W/other" run bash -c 'exit 7'; ok "Exit code is passed through" 7 $?

BUILD_WAIT=2 role x "$W/other" run "$BO" run true; ok "A nested call does not lock itself out" 0 $?

# lock timeout, then a killed holder
(cd "$W/other" && BUILD_ROLE=dead exec "$BO" run sleep 5) 2>/dev/null & pid=$!; sleep 0.7
BUILD_WAIT=1 role x "$W/other" run true; ok "Waiting stops at BUILD_WAIT" 75 $?
BUILD_WAIT=0 role x "$W/other" run true; ok "BUILD_WAIT=0 does not wait" 75 $?
kill -9 $pid; wait $pid 2>/dev/null
BUILD_WAIT=1 role x "$W/other" run true; ok "A killed script keeps the lock while its command still runs" 75 $?
msg=$(cd "$W/other" && BUILD_WAIT=0 "$BO" run true 2>&1); case "$msg" in *"Holder: dead"*) r=yes ;; *) r=no ;; esac; ok "Its holder is still named" yes $r
BUILD_WAIT=9 role x "$W/other" run true; ok "The lock is free once that command ends" 0 $?

# files somebody else put into an output are kept, not deleted
kept() { find "$W/main/.git" -name "$1" 2>/dev/null | wc -l | tr -d ' '; }
cd "$W/main"; role eng "$W/main" build >/dev/null; echo mine >dist/mine-1
echo k1 >app.txt; git commit -qam k1; role eng "$W/main" build >/dev/null; ok "Build works although somebody wrote into the output" 0 $?
ok "Their file is kept" 1 "$(kept mine-1)"
echo mine >dist/mine-2; role eng "$W/main" get >/dev/null; ok "get keeps their file too" 1 "$(kept mine-2)"
ok "The output is the stored build again" no "$([ -e dist/mine-2 ] && echo yes || echo no)"

# a failed build leaves files behind; the next one still works
echo k2 >app.txt; sed 's#^BUILD_CMD="#&mkdir -p dist; echo part >dist/part; [ ! -f broken ] || exit 9; #' build-once.conf >c && mv c build-once.conf
touch broken; git add -A; git commit -qm broken; role eng "$W/main" build >/dev/null; ok "A failed build reports its exit code" 9 $?
git rm -qf broken; git commit -qm fixed; role eng "$W/main" build >/dev/null; ok "The build after it works" 0 $?

# a job left in the background has to queue like everyone else
role x "$W/other" run bash -c "(sleep 1; BUILD_WAIT=0 '$BO' run true; echo \$? >'$W/left') >/dev/null 2>&1 &"
role y "$W/other" run sleep 3; ok "A leftover background job does not skip the queue" 75 "$(cat "$W/left")"

# killing the process that holds the lock does not free it while the command runs
(cd "$W/other" && exec "$BO" run sleep 4) 2>/dev/null & pid=$!; sleep 1
kill -9 $(pgrep -P $pid); wait $pid 2>/dev/null
BUILD_WAIT=1 role x "$W/other" run true; ok "Killing the lock's own process does not free it early" 75 $?
BUILD_WAIT=9 role x "$W/other" run true; ok "It is free after the command" 0 $?

# a background daemon must not keep the lock
role x "$W/other" run bash -c 'sleep 20 >/dev/null 2>&1 & echo $! >'"$W/daemon"
BUILD_WAIT=2 role x "$W/other" run true; ok "A background daemon does not keep the lock" 0 $?
kill "$(cat "$W/daemon")" 2>/dev/null

cd "$W/main"; for t in "$W"/home/*/*/build.tar; do echo junk >>"$t"; done
role pm "$W/main" get >/dev/null; ok "A corrupted build is refused" 6 $?
printf 'data/\nlink\n' >>.gitignore; git add -A; git commit -qm ignore
conf() { sed "s#^BUILD_OUT=.*#BUILD_OUT=\"$1\"#" build-once.conf >c && mv c build-once.conf; git commit -qam "out $1"; }
mkdir data; echo keep >data/x; conf data
role pm "$W/main" build >/dev/null; ok "An output this script did not make is refused" 5 $?
ok "Its files are still there" keep "$(cat data/x)"
ln -s data link; conf link/sub
role pm "$W/main" build >/dev/null; ok "BUILD_OUT through a symlink is refused" 5 $?
conf dist
sed 's#^BUILD_IGNORE=.*#BUILD_IGNORE="^docs/|^[^/]*\\.md$"#' build-once.conf >c && mv c build-once.conf; echo a >N.md; echo a >Nxmd; git add -A; git commit -qm n
k1=$(role pm "$W/main" status | head -1); echo b >N.md; git commit -qam n2; k2=$(role pm "$W/main" status | head -1)
echo b >Nxmd; git commit -qam n3; k3=$(role pm "$W/main" status | head -1)
ok "Backslashes work in BUILD_IGNORE" "same different" "$([ "$k1" = "$k2" ] && echo same) $([ "$k2" != "$k3" ] && echo different)"
sed 's#^BUILD_TOOLCHAIN=.*#BUILD_TOOLCHAIN="exit 3"#' build-once.conf >c && mv c build-once.conf; git commit -qam tool
msg=$("$BO" status 2>&1); case "$msg" in *"BUILD_TOOLCHAIN failed"*) r=yes ;; *) r=no ;; esac; ok "A failing BUILD_TOOLCHAIN says so" yes $r
sed -i.bak 's/^BUILD_OUT=.*/BUILD_OUT="docs"/' build-once.conf; rm -f build-once.conf.bak
role pm "$W/main" build >/dev/null; ok "BUILD_OUT with tracked files is refused" 5 $?
ok "Tracked files are still there" d "$(cat docs/a.md)"
[ "$fail" = 0 ] && echo "all passed" || { tail -20 "$W/err"; exit 1; }
