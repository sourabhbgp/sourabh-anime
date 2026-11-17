# Brief: S7 kitchen, GIF approach v2: lip sync + steady shoulder (worker "kgif2", Opus). Never call the advisor. Do not commit.
Sourabh (22:0x): the GIF approach (`anim/S6-S7/kitchen/gif/`, `kitchen-gif-preview.mp4`; NOTES.md, build_gif.py,
chart.json, masks/, mouths/, draw/) is the best so far; refine it, do not restart. His notes:
1. LIP SYNC is off in places (in this one and in the video try). Fix it FIRST: his "Dho liye!" (9.4-10.37) and her
   "Chal hat!" (11.0-11.99, teasing, smiling), plus his laugh start if in the window. Per syllable: the mouth opens on
   each vowel onset of that character's own voice stem (`audio/S6-S7/stems/`, `timing.json`/`timing-v4.json`,
   `CHAL-FINAL.json`), closes on the consonants/pauses, nothing moves on silence; shapes from the existing mouth states
   (gif/mouths/), merged cleanly (no edge, no double lip). Make a strip per line: every frame + the voice envelope under it.
2. SHOULDER: in the GIF version his shoulder/upper arm jumps between drawings while he reaches (the arm drawings are
   pasted on the locked body, so the joint snaps). In the video-model try (`anim/S6-S7/moves/kvid3/`, preview
   `kitchen/kitchen-video3-preview.mp4`, left = P1-only seed 777) the shoulder moves right: small, smooth. Combine:
   take the shoulder/upper-arm MOTION from the video (track its shoulder point and angle per frame over his reach and
   bite), and make the GIF drawings follow it: per drawing, align the arm drawing to the tracked shoulder (rotate/shift
   the arm layer about the shoulder joint), and include the jacket shoulder + upper arm in the arm matte with a soft
   seam inside the sleeve, so the joint never snaps. If one drawing still jumps, hold its neighbour or redraw it as a
   Codex in-place edit of P1 ("only his right arm, shoulder as image 2" with the video frame as image 2).
3. Few frames to improve: the tap must land ON the back of his right wrist (ladle bowl touching it); the potatoes in
   the kadhai = P1's except the one he takes; drop or redraw any drawing whose hand doubles back.
Keep: room/stove/wall = P1 (diff 0 outside the tight limb mattes), heads locked, eyes open, timing on the sounds.
Deliver `anim/S6-S7/kitchen/gif2/` + `kitchen-gif2-preview.mp4` (9.0-12.6, the E1 mix if present else v4) + the lip
strips + a shoulder-track plot. Show order: lip sync first: write `gif2/LIPSYNC-READY.md` when the lips are fixed (I
show him that), then continue with the shoulder and frames and write `gif2/READY.md`. Time box 40 min. Report in 2 lines
at each of the two points. Fable (fable7) may send a better idea through me; keep your work modular.
