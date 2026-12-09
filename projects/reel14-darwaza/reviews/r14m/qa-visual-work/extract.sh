V=$1; W=$2
for r in 1132:1376 1629:1720 2325:2857 2899:2962 3425:3732 3750:3870 4075:4231; do
 a=${r%:*}; b=${r#*:}; n=$((b-a))
 t=$(python3 -c "print($a/30)")
 ffmpeg -hide_banner -loglevel error -ss $t -i $V -frames:v $n -q:v 2 -start_number $a $W/f/%05d.jpg
done
