#!/bin/sh
# Search the WoW Forever knowledge base bundled with this skill.
#
#   sh "<skill dir>/scripts/kb_search.sh" "<term>" [more terms...]
#
# Finds references/ relative to its own location, so it works wherever the
# skill is installed. Several terms are matched as alternatives (OR),
# case-insensitively, as fixed strings. Prints matching lines as
# references/<file>:<line>:<text>. POSIX sh; needs only grep, find and sed.
# Prints a note and exits 0 when nothing matches or a file is missing, so a
# missing knowledge base never breaks the caller. Exits 2 only when called
# with no search term.

usage() {
  echo "usage: kb_search.sh <term> [more terms...]" >&2
  exit 2
}

[ "$#" -gt 0 ] || usage
have_term=0
for t in "$@"; do
  [ -n "$t" ] && have_term=1
done
[ "$have_term" -eq 1 ] || usage

case "$0" in
  */*) self_dir=${0%/*} ;;
  *)   self_dir=. ;;
esac
here=$(CDPATH= cd -- "$self_dir" 2>/dev/null && pwd) || here=""
if [ -z "$here" ]; then
  echo "kb_search.sh: cannot resolve the script location; use the web lookup in SKILL.md"
  exit 0
fi
refs=$(dirname -- "$here")/references

if [ ! -d "$refs" ]; then
  echo "kb_search.sh: no references/ folder beside the scripts/ folder; use the web lookup in SKILL.md"
  exit 0
fi
for tool in grep find sed; do
  if ! command -v "$tool" >/dev/null 2>&1; then
    echo "kb_search.sh: $tool is not available; read the files in references/ directly or use the web lookup in SKILL.md"
    exit 0
  fi
done

tmp=$(mktemp -d 2>/dev/null) || tmp=""
if [ -z "$tmp" ] || [ ! -d "$tmp" ]; then
  echo "kb_search.sh: cannot create a temporary directory; read the files in references/ directly"
  exit 0
fi
trap 'rm -rf "$tmp"' EXIT HUP INT TERM

for t in "$@"; do
  [ -n "$t" ] && printf '%s\n' "$t"
done > "$tmp/patterns"

find "$refs" -type f \( -name '*.md' -o -name '*.txt' \) 2>/dev/null | LC_ALL=C sort > "$tmp/files"
if [ ! -s "$tmp/files" ]; then
  echo "kb_search.sh: references/ has no .md or .txt files; use the web lookup in SKILL.md"
  exit 0
fi

: > "$tmp/out"
while IFS= read -r f; do
  grep -n -i -F -f "$tmp/patterns" -- "$f" 2>/dev/null | while IFS= read -r line; do
    printf '%s:%s\n' "${f#"$refs"/}" "$line"
  done >> "$tmp/out"
done < "$tmp/files"

if [ ! -s "$tmp/out" ]; then
  echo "kb_search.sh: no matches for: $*"
  echo "Try a shorter or different key noun, or use the web lookup in SKILL.md (Wowhead, Blizzard news) and cite the page."
  exit 0
fi

sed 's|^|references/|' "$tmp/out" | sed -n '1,80p'
total=$(wc -l < "$tmp/out" | tr -d ' ')
if [ "$total" -gt 80 ]; then
  echo "... $total matching lines in total; showing the first 80. Search a more specific term to narrow."
fi
exit 0
