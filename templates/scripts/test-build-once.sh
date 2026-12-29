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

# heavy commands never overlap, also from another repo
mkdir "$W/other"; : >"$W/log"
for i in 1 2 3 4; do role "r$i" "$W/other" run bash -c "echo start >>$W/log; sleep 0.4; echo end >>$W/log" & done; wait
ok "Heavy commands run one after another" "start end start end start end start end" "$(tr '\n' ' ' <"$W/log" | sed 's/ $//')"
role x "$W/other" run bash -c 'exit 7'; ok "Exit code is passed through" 7 $?

BUILD_WAIT=2 role x "$W/other" run "$BO" run true; ok "A nested call does not lock itself out" 0 $?

# lock timeout, then a killed holder
(cd "$W/other" && BUILD_ROLE=dead exec "$BO" run sleep 5) 2>/dev/null & pid=$!; sleep 0.7
BUILD_WAIT=1 role x "$W/other" run true; ok "Waiting stops at BUILD_WAIT" 75 $?
kill -9 $pid; wait $pid 2>/dev/null
BUILD_WAIT=2 role x "$W/other" run true; ok "A killed holder leaves no stale lock" 0 $?

# a background daemon must not keep the lock
role x "$W/other" run bash -c 'sleep 20 >/dev/null 2>&1 & echo $! >'"$W/daemon"
BUILD_WAIT=2 role x "$W/other" run true; ok "A background daemon does not keep the lock" 0 $?
kill "$(cat "$W/daemon")" 2>/dev/null

cd "$W/main"; for t in "$W"/home/*/*/build.tar; do echo junk >>"$t"; done
role pm "$W/main" get >/dev/null; ok "A corrupted build is refused" 6 $?
sed -i.bak 's/^BUILD_OUT=.*/BUILD_OUT="docs"/' build-once.conf; rm -f build-once.conf.bak
role pm "$W/main" build >/dev/null; ok "BUILD_OUT with tracked files is refused" 5 $?
ok "Tracked files are still there" d "$(cat docs/a.md)"
[ "$fail" = 0 ] && echo "all passed" || { tail -20 "$W/err"; exit 1; }
