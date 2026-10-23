# Key faces for every line (2 seeds each), klein edits of the base head crop. Run from the repo root.
F=lab/expression-test/art/face; B=$F/base-face.png
E(){ for s in 31 32; do python3 lab/expression-test/face_edit.py $B $F/$1-s$s.png $s "$2" 2>&1 | tail -1; done; }
E k1-excited "Change ONLY his facial expression: happy and excited, big warm smile with the lips CLOSED (no teeth), eyebrows raised, bright eyes."
E k2-confused "Change ONLY his facial expression: confused and caught off guard, the smile gone, eyebrows pulled together and one raised, eyes looking slightly to the side, mouth closed and slightly crooked."
E k3-irritated "Change ONLY his facial expression: irritated and frustrated, eyebrows lowered, eyes narrowed, jaw tight, mouth closed and pressed, a little annoyed frown. Not yet furious."
E k5-hurt "Change ONLY his facial expression: quietly hurt and let down, eyebrows raised in the middle and slanting down at the sides, eyes lowered and looking down, lips pressed together, no smile. Sad but holding it in. No tears."
E k6-choked "Change ONLY his facial expression: deeply hurt, about to cry but holding it in, eyebrows tilted up in the middle, eyes glassy and shining and looking down, lips pressed tight and trembling. No tears on the cheeks."
E k7-resolve "Change ONLY his facial expression: a small brave crooked half smile with the lips closed, eyebrows relaxed, eyes a little sad but warm, like he is letting it go."
