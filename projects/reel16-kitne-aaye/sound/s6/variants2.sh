D=/private/tmp/claude-501/s/453081858616/scratchpad/g3
mkdir -p $D
b() { n=$1; shift; bash run.sh build_grief.py $D/$n.wav "$@" >/dev/null; }
b m5 mt=10.1 mum=5 sis=1 & b m2 mt=10.1 mum=2 sis=1 & b m8 mt=10.1 mum=8 sis=1 & b m6-low mt=11.2 mg=-11 sis=1 &
wait
A=""; for f in $D/*.wav; do A="$A $f:5.2:17 $f:9:17"; done
../../../../.venv-voice/bin/python cryrank.py $A 2>/dev/null
