# Brief: Scene 5 v2, LIP SYNC + motion design (worker "s5v2", Opus, fresh). Never call the advisor. Do not commit.

Load `reel-expression`, `reel-art`, `reel-qa`. Read `anim/S5/REPORT-v1.md`, `anim/S5/build_s5.py`, `anim/S5/faces/`,
`audio/S5/timing.json` + stems, `LEARNINGS.md` (lip sync on one plate, mouths frame by frame, blinks only at changes,
no part warps, no wind on hair/cloth), Scene 3's mouth work (`anim/S3/faces/`, `anim/S3/friends/`) and its lessons
(S3-01b: Codex mouths once gave a double lower lip: always one contour; check every state at full size).
Sourabh on v1 (`anim/S5/S5-v1.mp4`): "lots of issues: the LIP SYNC is not right; the LAUGH: how he laughs, his lips are not
moving; work on the lip sync, the motion design and the small details." (In-betweens / video model: later, his call.)
## 1. Lip sync, rebuilt properly
- His line "Aur suna, tera kya chal raha hai?" (S5-02): a real mouth set drawn for HIS face at this angle (closed, slight,
  aa, o/u, ee; plus the smile-closed), Codex edits of a tight upscaled crop of the approved S5-02 face, pasted through
  one fixed mask; timed per syllable from the voice stem (`scripts/lipflap.py` + a hand check against the words: "Aur"
  o, "su" u, "na" aa, "te" ee, "ra" aa, "kya" aa, "chal" aa, "raha" aa, "hai" ai); closed in every pause. Strip-check
  every frame.
- A's murmur reply (S5-02/03): a small 3-state set from his face, on his murmur stem.
- THE LAUGHS (S5-04, and his short laugh): drawn LAUGH states per face (his, A, B): closed smile, half-open laugh, wide
  open laugh (teeth, cheeks up, eyes squeezed), cycling on the laugh stem's bursts (about 5 to 6 a second on a burst,
  bigger on the loudest, settling to a smile); the laugh may move the cheeks/eyes too (a whole-face state, drawn), never
  a warp. If a face is in profile and a drawn state fails twice, redraw that face's laugh as whole-face states.
## 2. Motion design and small details
- The uncle (wiping a glass): 3 drawn states of his wiping hands looping slowly, and the two glass sounds (1.45 set
  down, 11.15) get a matching hand move (or drop those sounds: say which).
- Keep and improve v1's layers (drips, ripples, wet shimmer, steam, leaf light, birds, blossoms) where they read weak at
  phone size; add only what the plan supports (e.g. a slow cloud drift/sun break, tarp edge drip trails, steam curling).
- Scene 4's title still fading over the first 0.3 s: end it before the dissolve's midpoint (a tiny edit in the join
  only), or note why not.
## 3. Build + QA
`S5-v2.mp4` (+30fps), `S4S5-join-v2.mp4`, `REPORT-v2.md` (full reel-qa: every mouth frame strip, laugh strips, hands,
joins), add v2 at the top of `anim/S5/watch.html`. One render at a time. Report in 4 lines, stop.
