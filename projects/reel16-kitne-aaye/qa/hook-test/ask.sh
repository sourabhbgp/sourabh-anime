#!/bin/bash
# ask.sh VERSION:model:n   one blind reading (text only, no tools)
T=$(cd "$(dirname "$0")" && pwd); Q=$T/QUESTIONS.txt
IFS=: read v m n <<<"$1"; o=$T/answers/$v-$m-$n.txt; mkdir -p $T/answers; W=$(mktemp -d); cd $W
if [ $m = codex ]; then cat $Q $T/$v.txt $T/EXTRA.txt | codex exec --skip-git-repo-check -s read-only -o $o - >/dev/null 2>$o.err
else cat $Q $T/$v.txt $T/EXTRA.txt | claude -p --model $m --tools "" --settings '{"advisorModel":""}' >$o 2>$o.err; fi
if [ -s $o ]; then rm -f $o.err; echo "$1 ok"; else echo "$1 EMPTY: $(tail -c 300 $o.err)"; fi
