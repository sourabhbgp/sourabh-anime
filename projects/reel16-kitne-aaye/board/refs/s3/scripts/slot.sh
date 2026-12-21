# bash scripts/slot.sh <file.png> <slot> "<note>"  (only an empty slot)
F=../../frames; [ -e $F/$2.png ] && { echo "$2 is filled"; exit 1; }; [ -e ../../studio/hold.json ] && cat ../../studio/hold.json
printf '{"by":"art-s3","note":"%s","source":"ChatGPT via Codex"}' "$3" > $F/$2.json; cp $1 $F/.$2.tmp.png && mv $F/.$2.tmp.png $F/$2.png && echo ok $2
