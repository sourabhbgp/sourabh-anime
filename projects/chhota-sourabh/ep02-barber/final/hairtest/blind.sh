#!/usr/bin/env bash
# usage: blind.sh <image> <answer-out> [q1only] : fresh Codex, no context, image alone in an empty folder
set -e
SP=/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/7f8ab101-c0a4-41bc-9d36-53162dbb3208/scratchpad/blind
out="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"
Q="Look at the attached image. Answer two questions, one line each. 1) What is on this boy's face? One line. 2) Does it look like cut hair after a haircut, dirt, stubble, or something else?"
[ "$3" = q1only ] && Q="Look at the attached image. What is on this boy's face? One line."
d=$(mktemp -d $SP/q.XXXX); cp "$1" $d/face.png
cd $d && codex exec --skip-git-repo-check -s read-only --ephemeral -o $d/ans.txt -i face.png -- "$Q" </dev/null >/dev/null 2>&1
cp $d/ans.txt "$out"
