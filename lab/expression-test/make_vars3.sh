# Mouths + blinks for the round-2 keys (hurt, choked, resolve). Same recipe as make_keys2.sh.
F=lab/expression-test/art/face
EYE="His two eyes are DIFFERENT colours: the eye on the picture left is bright honey GOLD, the eye on the picture right is dark BROWN. "
V(){ k=$1; src=$F/$2; mkdir -p $F/$k; for spec in "m0|lips closed, relaxed, no teeth" "m1|mouth slightly open while talking, a small gap between the lips" "m2|mouth open while talking, jaw dropped a little, tongue visible inside" "m3|mouth wide open saying AAH" "e1|ONLY his eyes: both eyelids HALF closed mid-blink" "e2|ONLY his eyes: both eyes fully CLOSED mid-blink, relaxed lids"; do
  n=${spec%%|*}; d=${spec#*|}; case $n in m*) c="Change ONLY his mouth: $d. Same eyes and eyebrows, same expression. No tears.";; *) c="Change $d. Same eyebrows and mouth. No tears.";; esac
  python3 lab/expression-test/face_edit.py $src $F/$k/$n.png 12 "$EYE$c" 2>&1 | tail -1; done; }
V k5 k5-hurt-s35.png; V k6 k6-choked-s33.png; V k7 k7-resolve-s35.png
