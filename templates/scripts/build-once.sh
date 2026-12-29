#!/usr/bin/env bash
# build-once.sh - one heavy job at a time on this machine; Engineer -> Tester -> PM share one build.
# Mỗi thời điểm chỉ một việc nặng chạy trên máy; Engineer -> Tester -> PM dùng chung một bản build.
#
#   build-once.sh build       reuse the stored build for this source; build and store it only if missing
#   build-once.sh get         reuse only, never builds; exit 3 if there is no stored build (Tester)
#   build-once.sh run CMD...  run any other heavy command (dev build, full test suite) under the same lock
#   build-once.sh status      show the build key, whether it is stored, and who holds the lock
#
# Environment: BUILD_ROLE (name in the log), BUILD_PROFILE (default "default"),
#   BUILD_WAIT (seconds to wait for the lock, default 1800), BUILD_KEEP (builds kept per repo, default 10),
#   BUILD_HOME (default ~/.cache/build-once; must be the same for every role).
# Exit codes: 3 no stored build, 4 uncommitted or changed source, 5 bad config, 6 stored build corrupted,
#   75 lock wait timed out; otherwise the exit code of the command.
# Needs: git, tar, perl, and shasum or sha256sum. Local machine only, not a network drive.
set -euo pipefail

say() { echo "build-once: $*" >&2; }
die() { local code=$1; shift; say "$*"; exit "$code"; }
git() { command git "$@" 8>&- 9>&-; }      # a git daemon must not inherit the lock
sha() { if command -v shasum >/dev/null; then shasum -a 256; else sha256sum; fi | cut -d' ' -f1; }

cmd=${1:-}; [ $# -gt 0 ] && shift
case "$cmd" in build|get|run|status) ;; *) die 5 "usage: build-once.sh build|get|status|run CMD..." ;; esac

# The account's real home, so a changed HOME does not create a second lock.
HOME_DIR=${BUILD_HOME:-$(perl -e 'print +(getpwuid($<))[7]')/.cache/build-once}
ROLE=${BUILD_ROLE:-unknown}
PROFILE=${BUILD_PROFILE:-default}
HOLDER="$HOME_DIR/holder" TOKEN="$HOME_DIR/token" NESTED=
mkdir -p "$HOME_DIR"

# fd 9 is the machine lock. The kernel drops it when its last holder ends, so a crashed agent leaves nothing stale.
# A call from inside a locked command must not wait for itself; it proves where it comes from with the token of the
# running command. It shares fd 8, and the next job waits for that too, in case it outlives the command that started it.
lock() {
  if [ -n "${BUILD_LOCK_TOKEN:-}" ]; then
    exec 8>>"$HOME_DIR/nested.lock"
    if perl -e 'use Fcntl ":flock"; open(my $f, ">&=", 8) or exit 1; $SIG{ALRM} = sub { exit 1 }; alarm 5;
         exit(flock($f, LOCK_SH) ? 0 : 1)' &&
       [ "$(cat "$TOKEN" 2>/dev/null)" = "$BUILD_LOCK_TOKEN" ] &&
       ! perl -e 'use Fcntl ":flock"; open(my $f, ">>", $ARGV[0]) or exit 1; exit(flock($f, LOCK_SH|LOCK_NB) ? 0 : 1)' "$HOME_DIR/machine.lock"
    then NESTED=1; return 0; fi
    exec 8>&-
  fi
  exec 9>>"$HOME_DIR/machine.lock"
  local code=0
  perl -e 'use Fcntl ":flock"; my ($wait, $holder, $nested) = @ARGV;
    open(my $f, ">&=", 9) or exit 1; open(my $n, ">>", $nested) or exit 1;
    exit 0 if flock($f, LOCK_EX|LOCK_NB) && flock($n, LOCK_EX|LOCK_NB);
    my $who = "?"; if (open(my $h, "<", $holder)) { $who = <$h> // "?"; chomp $who }
    print STDERR "build-once: machine busy, waiting. Holder: $who\n";
    exit 75 if $wait <= 0;
    $SIG{ALRM} = sub { exit 75 }; alarm $wait;
    exit(flock($f, LOCK_EX) && flock($n, LOCK_EX) ? 0 : 1);' "${BUILD_WAIT:-1800}" "$HOLDER" "$HOME_DIR/nested.lock" || code=$?
  [ "$code" = 0 ] || die "$code" "did not get the build lock; report it, do not build outside this script"
  echo "$ROLE, pid $$, since $(date '+%F %T'), $PWD" >"$HOLDER"
  export BUILD_LOCK_TOKEN="$$.$RANDOM$RANDOM.$(date +%s)"
  echo "$BUILD_LOCK_TOKEN" >"$TOKEN"
}

# Two processes besides this script keep the lock until the command ends, so killing any one of the three does not let a
# second heavy job start. The command itself does not inherit the lock, so a background process it leaves behind cannot
# keep it; removing the token makes that process queue like everyone else.
guard() {
  local token=; [ -n "$NESTED" ] || token=$TOKEN
  perl -e 'use POSIX (); my $token = shift;
    my $p = fork; exit 126 unless defined $p;
    if (!$p) { POSIX::close(8); POSIX::close(9); exec { $ARGV[0] } @ARGV; print STDERR "build-once: cannot run $ARGV[0]\n"; POSIX::_exit(127) }
    $SIG{$_} = "IGNORE" for qw(INT TERM HUP);
    my $w = fork;
    if (defined $w && !$w) {
      POSIX::close($_) for 0 .. 2;
      select(undef, undef, undef, 0.2) while kill(0, $p) || $!{EPERM};
      unlink $token if $token; POSIX::_exit(0);
    }
    waitpid $p, 0; my $s = $?; unlink $token if $token;
    if ($w) { kill 9, $w; waitpid $w, 0 }
    exit($s & 127 ? 128 + ($s & 127) : $s >> 8);' -- "$token" "$@"
}

if [ "$cmd" = run ]; then
  [ $# -gt 0 ] || die 5 "run needs a command"
  lock
  code=0; guard "$@" || code=$?
  exit "$code"
fi

ROOT=$(git rev-parse --show-toplevel); cd "$ROOT"
[ -f build-once.conf ] || die 5 "build-once.conf not found in $ROOT"
BUILD_CMD= BUILD_OUT= BUILD_IGNORE= BUILD_TOOLCHAIN=
. ./build-once.conf
[ -n "$BUILD_CMD" ] && [ -n "$BUILD_OUT" ] || die 5 "BUILD_CMD and BUILD_OUT are required"
IGNORE=${BUILD_IGNORE:-'^$'}
for out in $BUILD_OUT; do           # these paths get deleted and replaced, so check them first
  case "/$out/" in //*|*/../*|*/./*|*/.git/*) die 5 "BUILD_OUT must be a path inside the repo: $out" ;; esac
  [ -z "$(git ls-files -- "$out")" ] || die 5 "BUILD_OUT contains files tracked by git: $out"
  part=
  for step in $(echo "$out" | tr / ' '); do
    part="$part$step"; [ ! -L "$part" ] || die 5 "BUILD_OUT must not go through a symlink: $part"; part="$part/"
  done
  git check-ignore -q "$out" || git check-ignore -q "$out/" || die 5 "BUILD_OUT must be git-ignored: $out"
done

# What this script left in each output, as a checksum. It lives in this worktree's own .git folder.
STATE="$(cd "$(git rev-parse --git-dir)" && pwd -P)/build-once"
made() { echo "$STATE/made-$(echo "$1" | sha | cut -c1-12)"; }

# Checksum of a file or folder: names, contents, link targets and the executable bit.
tree() {
  perl -e 'use Digest::SHA; my $all = Digest::SHA->new(256);
    sub walk { my ($p, $rel) = @_;
      if (-l $p) { $all->add("l\0$rel\0" . readlink($p) . "\0") }
      elsif (-d _) { opendir(my $d, $p) or die "cannot read $p: $!\n"; $all->add("d\0$rel\0");
        walk("$p/$_", "$rel/$_") for sort grep { $_ ne "." && $_ ne ".." } readdir $d }
      elsif (-f _) { my $x = (stat _)[2] & 0100 ? "x" : "-"; open(my $f, "<:raw", $p) or die "cannot read $p: $!\n";
        $all->add("f\0$rel\0$x\0" . Digest::SHA->new(256)->addfile($f)->hexdigest . "\0") }
      else { $all->add("o\0$rel\0") } }
    walk($ARGV[0], ""); print $all->hexdigest, "\n"' "$1"
}
mark_out() { local out; for out in $BUILD_OUT; do [ ! -e "$out" ] || tree "$out" >"$(made "$out")"; done; }

# An output that was there before this script (node_modules, .venv, data) means a wrong config: refuse, touch nothing.
check_out() {
  local out; for out in $BUILD_OUT; do
    [ ! -e "$out" ] || [ -f "$(made "$out")" ] ||
      die 5 "$out already exists and was not made by this script; check it, then move it away yourself"
  done
}
# Moves each output away and deletes it only if it is exactly what this script left there; otherwise it is kept.
# Moving comes before checking, so a file written in between cannot be deleted unseen.
clear_out() {
  check_out
  local out old aside; mkdir -p "$STATE/kept"
  for out in $BUILD_OUT; do
    old=$(cat "$(made "$out")" 2>/dev/null || true); echo unfinished >"$(made "$out")"
    [ -e "$out" ] || continue
    aside=$(mktemp -d "$STATE/kept/$(date +%Y%m%d-%H%M%S).XXXXXX")
    perl -e 'rename($ARGV[0], $ARGV[1]) or exit 1' "$out" "$aside/out" ||
      { echo "$old" >"$(made "$out")"; rmdir "$aside"; die 5 "could not move $out, it was left as it is"; }
    if [ -n "$old" ] && [ "$(tree "$aside/out" || true)" = "$old" ]; then rm -rf "$aside"
    else say "$out held changes this script did not make; kept in $aside/out - delete that folder yourself if you do not need it"; fi
  done
}

# Worktrees of one repo share a store because they share the same .git folder.
STORE="$HOME_DIR/$(cd "$(git rev-parse --git-common-dir)" && pwd -P | sha | cut -c1-12)"

# The key comes from file contents, not the commit: a docs-only commit or a merge that adds nothing keeps it.
make_key() {
  local tools=
  if [ -n "$BUILD_TOOLCHAIN" ]; then tools=$(bash -c "$BUILD_TOOLCHAIN") || die 5 "BUILD_TOOLCHAIN failed: $BUILD_TOOLCHAIN"; fi
  { git ls-tree -r HEAD | IGNORE="$IGNORE" awk -F'\t' '$2 !~ ENVIRON["IGNORE"]'
    echo "$BUILD_CMD|$BUILD_OUT|$PROFILE|$(uname -sm)"
    if [ -n "$tools" ]; then echo "$tools"; fi
  } | sha | cut -c1-16
}
dirty() { git status --porcelain --untracked-files=all --no-renames | cut -c4- | IGNORE="$IGNORE" awk '$0 !~ ENVIRON["IGNORE"]'; }
clean() { [ -z "$(dirty)" ] || die 4 "commit these files first, a shared build must match a commit: $(dirty | head -5 | tr '\n' ' ')"; }

KEY=$(make_key); DIR="$STORE/$KEY"

in_place() {
  local out sums=; for out in $BUILD_OUT; do [ -e "$out" ] || return 1; sums="$sums$(tree "$out") " || return 1; done
  [ "$sums" = "$(sed -n 's/^outputs: //p' "$DIR/manifest")" ]
}
reuse() {
  [ -f "$DIR/manifest" ] || return 1
  local want; want=$(sed -n 's/^sha256: //p' "$DIR/manifest")
  [ "$(sha <"$DIR/build.tar")" = "$want" ] || die 6 "stored build $KEY is corrupted; delete $DIR and build again"
  check_out
  if ! in_place; then
    lock                                # never swap files under a running test
    clean; [ "$(make_key)" = "$KEY" ] || die 4 "source changed while waiting, run the command again"
    clear_out
    tar -xf "$DIR/build.tar" || die 6 "could not unpack stored build $KEY"
  fi
  mark_out
  echo "$(date '+%F %T') $ROLE reused" >>"$DIR/used-by"
  echo "REUSED key=$KEY sha256=$want"
  cat "$DIR/manifest" || true         # a closed pipe (| head -1) must not look like "no stored build"
}

case "$cmd" in
status)
  echo "key: $KEY"
  if [ -f "$DIR/manifest" ]; then cat "$DIR/manifest"; cat "$DIR/used-by" 2>/dev/null || true; else echo "stored: no"; fi
  [ -z "$(dirty)" ] || echo "uncommitted: yes (build and get will refuse)"
  echo "last lock holder: $(cat "$HOLDER" 2>/dev/null || echo none)" ;;
get)
  clean
  reuse || die 3 "no stored build for key $KEY; return the handoff to the Engineer, do not build it yourself" ;;
build)
  clean
  if reuse; then exit 0; fi
  check_out
  lock
  if reuse; then exit 0; fi         # someone built it while we were waiting
  say "building $KEY as $ROLE"
  clear_out
  code=0; guard bash -c "$BUILD_CMD" >&2 || code=$?
  mark_out
  [ "$code" = 0 ] || die "$code" "build failed, nothing stored"
  clean; [ "$(make_key)" = "$KEY" ] || die 4 "source changed during the build, nothing stored"
  mkdir -p "$STORE"; TMP=$(mktemp -d "$STORE/tmp.XXXXXX")
  # shellcheck disable=SC2086
  tar -cf "$TMP/build.tar" $BUILD_OUT || die 5 "BUILD_OUT not produced: $BUILD_OUT"
  SUM=$(sha <"$TMP/build.tar")
  SUMS=; for out in $BUILD_OUT; do SUMS="$SUMS$(cat "$(made "$out")") "; done
  printf 'key: %s\ncommit: %s\nprofile: %s\nbuilt-by: %s\nbuilt-at: %s\nsha256: %s\noutputs: %s\n' \
    "$KEY" "$(git rev-parse HEAD)" "$PROFILE" "$ROLE" "$(date '+%F %T')" "$SUM" "$SUMS" >"$TMP/manifest"
  rm -rf "$DIR"; mv "$TMP" "$DIR"
  # keep the newest builds only
  ls -1dt "$STORE"/*/ | tail -n +"$((${BUILD_KEEP:-10} + 1))" | while IFS= read -r old; do rm -rf "$old"; done
  echo "BUILT key=$KEY sha256=$SUM"; cat "$DIR/manifest" ;;
esac
