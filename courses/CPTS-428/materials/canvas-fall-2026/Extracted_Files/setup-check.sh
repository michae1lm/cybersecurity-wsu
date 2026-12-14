#!/usr/bin/env bash
# CptS 428/528 — environment check
# Read-only: this script installs nothing and changes nothing.
# Usage:  bash setup-check.sh

# Colour only when writing to a terminal, so redirected output stays clean.
if [ -t 1 ]; then G=$'\033[32m'; R=$'\033[31m'; Y=$'\033[33m'; B=$'\033[1m'; N=$'\033[0m'
else G=''; R=''; Y=''; B=''; N=''; fi

pass=0; fail=0; warn=0
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT

ok()   { printf '  %sPASS%s  %-22s %s\n' "$G" "$N" "$1" "$2"; pass=$((pass+1)); }
no()   { printf '  %sFAIL%s  %-22s %s\n' "$R" "$N" "$1" "$2"; fail=$((fail+1)); }
warn() { printf '  %sWARN%s  %-22s %s\n' "$Y" "$N" "$1" "$2"; warn=$((warn+1)); }
head2(){ printf '\n%s%s%s\n' "$B" "$1" "$N"; }

printf '\n%sCptS 428/528 — environment check%s\n' "$B" "$N"
printf 'run at %s by %s\n' "$(date)" "$(whoami)@$(hostname 2>/dev/null)"

head2 "Platform"
ARCH=$(uname -m)
if [ "$ARCH" = "x86_64" ]; then
  ok "architecture" "$ARCH"
else
  no "architecture" "$ARCH — this course needs x86-64. See Part 1C of the setup guide."
fi
OS=$(. /etc/os-release 2>/dev/null && echo "$PRETTY_NAME")
[ -n "$OS" ] && ok "os" "$OS" || warn "os" "could not read /etc/os-release"
DISK=$(df -BG --output=avail "$HOME" 2>/dev/null | tail -1 | tr -dc '0-9')
if [ -n "$DISK" ]; then
  [ "$DISK" -ge 25 ] && ok "free disk" "${DISK}G in \$HOME" \
                     || warn "free disk" "${DISK}G in \$HOME — 25G+ recommended"
fi

head2 "Build and debug"
for t in gcc make git file xxd objdump ltrace python3; do
  p=$(command -v "$t") && ok "$t" "$p" || no "$t" "not found — see Part 2.1"
done

if command -v gdb >/dev/null; then
  ok "gdb" "$(gdb --version | head -1)"
  if gdb -batch -ex 'python print(1)' >/dev/null 2>&1; then
    ok "gdb python" "scripting enabled"
  else
    warn "gdb python" "gdb built without Python — pwndbg will not load (528 only)"
  fi
  if gdb -batch -ex 'pwndbg' >/dev/null 2>&1 || [ -d "$HOME/pwndbg" ]; then
    ok "pwndbg" "installed"
  else
    warn "pwndbg" "not found — optional but strongly recommended (Part 2.3)"
  fi
else
  no "gdb" "not found — see Part 2.1"
fi

head2 "Can you actually debug?"
cat > "$TMP/t.c" <<'EOF'
#include <stdio.h>
int secret(int x){ return x * 3 + 7; }
int main(void){ printf("%d\n", secret(5)); return 0; }
EOF
if gcc -g -no-pie -o "$TMP/t" "$TMP/t.c" 2>/dev/null; then
  ok "compile" "built a test binary"
  [ "$("$TMP/t" 2>/dev/null)" = "22" ] && ok "execute" "test binary runs" \
    || no "execute" "built but will not run — emulation problem? See Part 1C"
  if gdb -batch -ex 'break secret' -ex run -ex 'info args' "$TMP/t" 2>/dev/null | grep -q 'x = 5'; then
    ok "gdb breakpoint" "hit a breakpoint and read an argument"
  else
    no "gdb breakpoint" "gdb cannot debug — on Docker add --cap-add=SYS_PTRACE and seccomp=unconfined"
  fi
  if gcc -fsanitize=address -o "$TMP/asan" "$TMP/t.c" 2>/dev/null; then
    ok "sanitizers" "ASan available"
  else
    warn "sanitizers" "ASan unavailable — not needed for Lab 1"
  fi
else
  no "compile" "gcc cannot build a test program — see Part 2.1"
fi

head2 "Ghidra"
if command -v java >/dev/null; then
  JV=$(java -version 2>&1 | head -1 | grep -oE '"[0-9]+' | tr -d '"')
  if [ -n "$JV" ] && [ "$JV" -ge 21 ]; then ok "java" "version $JV"
  else no "java" "version ${JV:-unknown} — Ghidra needs JDK 21 or newer"; fi
else
  no "java" "not found — install openjdk-21-jdk"
fi
GD="${GHIDRA_INSTALL_DIR:-$(ls -d "$HOME"/ghidra_*_PUBLIC 2>/dev/null | head -1)}"
if [ -n "$GD" ] && [ -x "$GD/support/analyzeHeadless" ]; then
  ok "ghidra" "$GD"
else
  no "ghidra" "not found — set GHIDRA_INSTALL_DIR (Part 2.2)"
fi

head2 "Python tooling"
# Labs 2-4 tooling (pwntools, AFL++, CodeQL) is checked by those labs, not this one.

printf '\n%sResult:%s %d passed, %d failed, %d warnings\n' "$B" "$N" "$pass" "$fail" "$warn"
if [ "$fail" -eq 0 ]; then
  printf '%sYour environment is ready for Lab 1.%s\n\n' "$G" "$N"
  exit 0
else
  printf '%sNot ready yet — fix the FAIL lines above.%s\n' "$R" "$N"
  printf 'Stuck? Post this entire output to the Canvas Discussion Board, or bring it to office hours.\n\n'
  exit 1
fi
