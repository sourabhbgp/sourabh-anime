# Director brief: Thoda Waqt, Scene 1 (rain breakup), cut sheet for Studio

You are the director. Small job: fine-tune the written direction of Scene 1 into a frame-by-frame cut sheet. Do NOT
re-direct the story; the script's camera notes are Sourabh's and stay unless something cannot be built.

## Read first
- `projects/thoda-waqt-hi/script.md` (the whole film, Hindi + English; you plan Scene 1 only, 0:00 to 0:43, but read
  Scene 2's match cut: your last frame is its start).
- `.claude/skills/reel-direction/SKILL.md` (load it), `docs/research/composition-from-reference-reels.md`.
- `studio/CONTRACT.md` (only the konte.json part) and the konte.json format at the top of
  `.claude/skills/rough-board/scripts/ekonte.py`.
- Refs: `projects/thoda-waqt-hi/refs/lead-sheet-C.png` (the boy = our yellow-eyed lead), 
  `brand/characters/home-night-sheet.png`, `projects/film-01-do-thaliyan/prod/look/LOOK-B-night.png` (background
  painting style), `brand/characters/lead/expressions/D2-heartbroken.png`, `D1-quiet-sad.png`.

## Decisions already made (do not change)
- Format 9:16 vertical reel. Look: characters flat anime cel like lead-sheet-C (clean ink, one shadow tone); backgrounds
  painted like LOOK-B-night (blue night, soft depth haze, ONE warm light pool: the gate lamp).
- The boy = the lead. Locked face and eyes (gold eye = his right eye, on the LEFT of the picture; brown on the right).
  Outfit: his navy ringer tee (mustard collar and cuffs), black shorts, white flip-flops, soaked dark. Average build.
  No birthmark on the hand (parked). Hair: his own hair, rain-flattened and heavy; when he bows, the wet fringe falls
  over his eyes (this is how we do the script's "long wet hair"; a ref picture will show it to Sourabh).
- The place: HIS house gate at night (Bengaluru lane, the home in home-night-sheet). She came to say it and walks away
  down the lane; Scene 6 later returns to this same gate. 
- The girl: adult, about 20, her face is NEVER shown: back or over-shoulder only, and when she turns to leave she turns
  AWAY from camera (no profile, no cheek). She holds an umbrella (she is dry, he is soaked: say it with the picture).
- Rain is NOT drawn into the frames as falling streaks (a moving rain layer is added later); frames carry wetness
  only: wet hair and cloth, puddles, sheen on the ground, drips on the gate, a haze around the lamp.
- Character about half the frame at most in wides; faces in the upper third; nothing important in the bottom 20%.
- One camera side for the whole scene (camera behind and a little beside her shoulder, as written). Keep screen sides
  fixed: decide who is screen left/right and never flip.

## What to write (all in `projects/thoda-waqt-hi/board/`)
1. `konte.json` for Scene 1. Title "Thoda Waqt", fps 30. Cuts `S1-01`, `S1-02`... Every panel has
   `"img": "frames/<id>.png"` (one picture per cut: `S1-03`; several: `S1-03a`, `S1-03b`). Per cut: secs (sum about
   43), action, camera (move, start and end framing), dialogue (Hindi romanized, in Latin letters only), sound.
   Panels = the drawings needed: a new drawing only where the pose or face really changes (lips part, frozen, gaze
   drops, kneel start, kneel mid, settled). Close-up beats on one head are feature-only changes of one drawing: say so
   in the panel note ("same drawing as S1-03a, only mouth open"). Do not plan in-betweens.
   Also put a first cut `S0-REF` with three panels: `S0-lead-wet` (soaked lead sheet: front, 3/4, back, and a bowed-head
   close with the wet fringe over his eyes), `S0-girl-back` (the girl's back design, umbrella, no face), `S0-gate`
   (character-free night master of the gate and lane, the floor plan of the whole scene; wide enough that later frames
   are crops or edits of it). secs 0 for S0-REF.
2. `DETAILS.md` (Scene 1): floor plan and the line in words (where the gate, lamp, lane, each person; which way each
   faces; which way she exits), real-life details (what each wears at night in rain, footwear, what is wet, the
   umbrella, what the lamp lights), and the LAST frame's exact bowed-head position (screen position of the head as
   percent of the frame, head size as percent of frame height, angle): Scene 2's match cut copies it.
3. `S1-PLAN.md`: the shot list in plain short lines, one per cut (what we see, camera, how long). Sourabh reads this;
   no jargon, no em-dashes anywhere.

Never use em-dashes. No Devanagari in any file you write (romanized Hindi only). Do not draw any image. When done,
reply with one line: the number of cuts and panels, and anything in the script you had to change and why.
