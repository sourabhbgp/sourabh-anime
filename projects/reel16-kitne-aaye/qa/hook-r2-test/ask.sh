#!/bin/bash
# ask.sh clip n model : one blind viewer, empty temp folder with 12 frames + words
R=$(cd "$(dirname "$0")/../.." && pwd); o=$R/qa/hook-r2-test/answers/$1-$2-$3.txt; W=$(mktemp -d); cd "$W"
cp "$R"/video/hook-r2/packet/$1/* .; Q=$(cat "$R/qa/hook-r2-test/QUESTIONS.txt")
if [ "$3" = codex ]; then I=(); for f in *.jpg; do I+=(-i "$f"); done
 printf '%s\n\n%s\n' "$Q" "$(cat words.txt)" | codex exec --skip-git-repo-check -s read-only "${I[@]}" -o "$o" - >/dev/null 2>err
else printf '%s' "$Q" | claude -p --model "$3" --settings '{"advisorModel":""}' --allowedTools Read >"$o" 2>err; fi
[ -s "$o" ] && echo "$1 $2 $3 ok $(wc -c <"$o")" || echo "$1 $2 $3 EMPTY $(tail -c 300 err)"
