# Round 2: retry the failed keys (4 seeds, two-colour eye line first), then mouths + blinks for passed keys.
F=lab/expression-test/art/face; B=$F/base-face.png
EYE="His two eyes are DIFFERENT colours: the eye on the picture left is bright honey GOLD, the eye on the picture right is dark BROWN. "
E(){ for s in 33 34 35 36; do python3 lab/expression-test/face_edit.py $B $F/$1-s$s.png $s "$EYE$2" 2>&1 | tail -1; done; }
E k5-hurt "Change ONLY his facial expression: quietly hurt and let down, eyebrows raised in the middle and slanting down at the sides, eyes lowered looking down, lips pressed together, no smile. Dry eyes, no tears."
E k6-choked "Change ONLY his facial expression: deeply hurt, holding back his feelings, eyebrows tilted up in the middle, eyes looking down, lips pressed tight. Eyes completely DRY: no tears, no tear drops, no wet streaks."
E k7-resolve "Change ONLY his facial expression: a small brave crooked half smile with the lips closed, eyebrows relaxed, eyes a little sad but warm, like he is letting it go."
V(){ k=$1; src=$F/$2; mkdir -p $F/$k; for spec in "m0|lips closed, relaxed, no teeth" "m1|mouth slightly open while talking, a small gap between the lips" "m2|mouth open while talking, jaw dropped a little, tongue visible inside" "m3|mouth wide open saying AAH" "e1|ONLY his eyes: both eyelids HALF closed mid-blink" "e2|ONLY his eyes: both eyes fully CLOSED mid-blink, relaxed lids"; do
  n=${spec%%|*}; d=${spec#*|}; case $n in m*) c="Change ONLY his mouth: $d. Same eyes and eyebrows, same expression.";; *) c="Change $d. Same eyebrows and mouth.";; esac
  python3 lab/expression-test/face_edit.py $src $F/$k/$n.png 12 "$EYE$c" 2>&1 | tail -1; done; }
V k1 k1-excited-s31.png; V k2 k2-confused-s31.png; V k3 k3-irritated-s31.png
