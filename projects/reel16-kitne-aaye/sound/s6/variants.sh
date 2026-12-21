D=/private/tmp/claude-501/s/453081858616/scratchpad/g2
mkdir -p $D
b() { n=$1; shift; bash run.sh build_grief.py $D/$n.wav "$@" >/dev/null; }
b A12-nomum-nomus mg=-60 music=0 & b B12-10.1-nomus music=0 & b C12-nomum mg=-60 & b D12-12.0 mt=12.0 &
wait
b E12-12.0-m7 mt=12.0 mum=7 & b F12-11.2-m3 mt=11.2 mum=3 & b G8-nomum papa=8 mg=-60 & b H11-nomum papa=11 mg=-60 &
wait
b I13-nomum papa=13 mg=-60 & b J12-11.6-soft mt=11.6 mg=-8 sis=1 & b K12-m1 mt=10.5 mum=1 sis=6 & b L12-m8 mt=10.5 mum=8 &
wait
P=../../../../.venv-voice/bin/python
A=""; for f in $D/*.wav; do A="$A $f:5.2:17"; done
$P cryrank.py $A 2>/dev/null &
for x in A12-nomum-nomus J12-11.6-soft K12-m1; do $P /private/tmp/claude-501/s/453081858616/scratchpad/chk.py $D/$x.wav 2>/dev/null | tail -2; done
wait
