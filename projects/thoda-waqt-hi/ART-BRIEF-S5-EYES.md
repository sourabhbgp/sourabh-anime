# Brief: Scene 5 laugh shot S5-04, eyes OPEN (worker "s5eyes", Opus). Never call the advisor. Do not commit.
Sourabh (21:3x) approved fixing QA blocker B8 (`anim/JOIN/QA-S1-S5.md`, proof `anim/JOIN/work/qa15/verify-s5.jpg`):
in S5-04 (Scene 5 ~9.8 s to the end; film 127.29-129.54) he and friend A laugh with CLOSED crescent eyes the whole shot
and friend B's eye shuts from 128.44. His rule (memory eyes-open-laughing): laughing faces keep their eyes OPEN.
Also fix in the same pass (QA S20, S21): B's mouth wide open ~6 frames into the silent pause (move B's pause smile from
S5 t 10.92 to 10.70) and his half-open laughing mouth with no voice at 128.48-128.93 (hold his closed smile from 127.75).
Builder `anim/S5/build_s5_v2.py` (faces in `anim/S5/faces`, `faces2`; REPORT-v2.md, FINAL.md, timing-s5-v2.json).
1. Draw open-eyed laughing eyes (+ brows if needed) for him, A and B on the LOCKED heads of S5-04: features only
   (memory head-locked-features-only), same style, bright eyes, the laugh still reads (cheeks up, eyes open). Use
   `scripts/codex_image.py` edits of crops; every mouth state for the laugh rebuilt on the new eyes; drop B's
   squeeze-shut states. Put before/after (all three faces, at full size and at phone size) on
   `anim/S5/eyes.html` (http://127.0.0.1:8771/S5/eyes.html), write `anim/S5/EYES-READY.md`, report "eyes ready", STOP.
2. After Sourabh's yes: render `S5-v3.mp4` + `-30fps` (only S5-04 changes; null-test the audio and the earlier shots),
   and `S4S5-join-v3.mp4`. Report in 2 lines.
Mac 16 GB: one heavy render at a time (other workers render too).
