#!/bin/bash
S=/private/tmp/claude-501/s/491380379694/scratchpad; IFS=: read q v m <<<"$1"; d=$(mktemp -d); cd $d; o=$S/ans/$v-$m.txt
if [ $m = codex ]; then cat $S/$q.txt $S/t/$v.txt | codex exec --skip-git-repo-check -s read-only -o $o - >/dev/null 2>$o.err
else cat $S/$q.txt $S/t/$v.txt | claude -p --model $m --tools "" --settings '{"advisorModel":""}' >$o 2>$o.err; fi
[ -s $o ] && rm -f $o.err && echo "$1 ok" || echo "$1 EMPTY $(tail -c 200 $o.err)"
