# 2026-11-15 early morning: FILM DONE, uploaded to YouTube (private, scheduled by Sourabh)

https://youtu.be/ne0gbmORk-Y "Mummy ka Birthday". Final file `copy/render/film02-copy-final.mp4`. Next steps are in
`docs/STATE.md` (top). Rebuild order for any change: `copy/STAGE-NOTES.md` (patch steps: phones, motion, rewind,
lips2; note in FINAL-NOTES that phones build.py crashes on s4 now that S4 shot 3 has no phone). Live approval page:
`python3 copy/live/live.py` -> localhost:8765.

---

# 2026-11-15 night: the COPY is built (supersedes the block below)

Final: `copy/render/film02-copy-final.mp4`. Every frame approved by Sourabh. Next: his notes on the final; then the
YouTube thumbnail + title, push media to HF, merge. Notes: `copy/render/FINAL-NOTES.md` (open items: hk-floor tile line,
struggle is the rough-v2 clip as planned), how the 16:9 stage works: `copy/STAGE-NOTES.md`, phone shots:
`copy/new/PHONE-SHOTS.md`, every art fix: `copy/new/FIXES.md`.

---

# NEXT SESSION (Sourabh, 2026-11-15, final version): the POSTED reel, copied, with three changes

Base: the posted Instagram reel, reel four part 1 (`projects/everyday-ai-mummy-birthday-hi/out/final-instagram-c.mp4`,
2:20.8, 1080x1920). Copy it frame to frame: same animation, same timing, same places, same everything, EXCEPT:

1. **Son replaced** by the lead (yellow-eyed lead, average build, locked outfit), same pose, place and size.
2. **Mummy replaced** by the film 02 Mummy (the detailed Mummy used in `projects/film-02-mummy-birthday/`), same pose,
   place and size.
3. **The AI scene** (Beta asking AI) is replaced by the film 02 struggle: Mummy going out alone, the road, the temple
   trip (`render/rough-v2.mp4` cuts S2-06 to S2-10, about 40.75 to 54.75 s, art in `frames/A-hook-s1-s2/`, audio in
   `audio/film-audio-v5.wav`).
4. **Made for YouTube** (16:9).

Open points to settle with him at the start (my defaults in brackets):
- 9:16 to 16:9: [widen each frame left and right with the same set, the original picture in the middle; never crop a
  character]. The film 02 struggle frames are already 16:9.
- Audio: [posted audio unchanged around the new scene; the struggle scene keeps its film 02 audio; join with the
  music smooth]. If the lead's lines need a new voice, he says.
- Timing changes only where the AI scene is swapped (the struggle is about 14 s; the AI scene's length to be measured).
- Method: each frame with a character = an edit replacing only that character, registered, pasted through his/her
  region only, so the room and the animation stay the posted ones. Simple moves (mouths, blinks) stay held drawings;
  complex moves use the GIF approach. Media: `.venv-voice/bin/python scripts/media.py pull
  projects/everyday-ai-mummy-birthday-hi` if the posted art is not local.

---

# DROPPED 2026-11-15 by Sourabh after hook v6 ("Drop it. I think you will not able to create it.")

Hook v6 (`render/hook-v6.mp4`): keyframes + motion design, GIF approach for the slip and fall. Continuity check
`render/CHECK-hook-v6.md`: 6 FAIL (ladle fall path floats, mask ghost by the fingers, ladle/puddle state and light jump
at the feet-to-wide cut, ladle depth, cheek blush). He dropped it without notes. Files kept for the record:
`director/HOOK-v6-CUTS.md`, `director/HOOK-v6-BRIEFS.md`, `video/cuts/hook-v6/build_hook6.py`. Do not resume unless he asks.

---

# Film 02: RESUME HERE. Update 2026-11-14 night (hook session, closed by Sourabh unhappy)

**Sourabh: next session he says "resume": work on the HOOK first (this block). The older notes below hold for S1 to S8.**

## AGREED PLAN for the hook (Sourabh, 2026-11-14): keyframes + motion design, watchable in about 30 minutes

Why the last session failed (discussed with him): over-built every shot into full animation, no locked plan before
drawing (hand flips, mirrored room, 4 face redraws), image edits redraw the whole picture so code compositing ghosted,
slow serial review loops, AniSora lowered quality, and no early warning that the target was out of reach.

1. **10 min:** use the six beats he liked (`frames/A-hook-s1-s2/h5/HOOK-frames-full-1.png`) in their corrected v4
   versions: K1b (arch wide calling, right hand), K2a-stove (face close, smile) + hurt state, K3 (hand), F5 (feet,
   ladle falling), K5-final (main frame). Hand and camera facts are locked in STAGE-SHEET "Kitchen: floor plan".
2. **20 min, in parallel (herdr panes):** one builder makes the MOTION-DESIGN cut on the locked audio (slow push/pull
   per shot, soft cuts except the shout and the clang, steam and light alive, rewind, real whip to the clock, calendar);
   one drawer makes the slip-and-fall in-between sheet (the ladle leaving her hand, contact and splash on the clang in
   the feet shot); one makes the face change as 2 to 3 held drawings (hard swaps, no alpha mix). Only these two
   moments get drawn frames; everything else is camera and light. No video models.
3. **One continuity check, then Sourabh watches.** Fixes only after his notes.

## Where the hook stands
- Latest hook render: `render/hook-v5.mp4` (13.9 s, 334 f). QA 6.8/10 (`director/QA-hook-v5.md`), v4 was 6.0
  (`director/QA-hook-v4.md`, checker `director/CHECK-hook-v4-render.md`). **Sourabh: "not right... quality is the
  problem with the video model... many issues."** K1 to K3 in v5 are AniSora clips (soft, drift): he rejected that
  route. The drawn version (`ANI=0` in `video/cuts/hook-v3/build_hook.py`) is the base to improve.
- Approved by him tonight: the main frame after the clang (side view, `frames/A-hook-s1-s2/h5/v4/K5-final.png`, fixed
  arch + hair) and the method "sequence sheet first" (one 6-panel image of the scene, then full-size redraw per panel,
  then in-between sheets per move). The face-drain sheet (`h5/v4/mo/SH-face2b.png`, `SH-face2c.png`) is strong.
- Locked kitchen floor plan + cameras: `STAGE-SHEET.md` "Kitchen: floor plan". Ladle always in her RIGHT hand. Calling
  shots from the ARCH camera. Plan `director/HOOK-PLAN-v3.md`, ledger `director/HOOK-LEDGER-v4.md`.
- Plates (all in `frames/A-hook-s1-s2/h5/v4/`): K1b (arch wide calling), K2a / K2a-stove (face close), K3 (hand), F5 +
  F5-clean + F5-puddle (feet), K5-final + K5-noladle + SIDE-clean, ARCH-clean-a, CLOCK-close, CAL-morning; motion
  sheets in `mo/`. Build: `video/cuts/hook-v3/build_hook.py` (`ANI=0` drawn only).

## Open fix list (QA v5 + checker), in order
1. Show the ladle leaving her hand (drawn slip sheet, swaps on ones, no dissolves); contact and splash in the FEET shot
   on the clang (8.41), then cut to the wide with the same puddle.
2. K1: drawn stir with in-betweens on twos, eyes level just right of the lens, the K1 mouth set from `mo/SH-mouth1b.png`.
3. K2: use the drawn face sheets b and c as hard swaps (no alpha mix), bindi from the plate, stove fixed behind her.
4. Rewind to clock: real whip (directional blur out, cut, blur in), no cross blend.
5. Calendar overlay: heart beside 19, "Mummy" in the 19 cell, readable at phone size.
6. One face model: bring K5's face and hair toward the K2 face, or the close-ups toward K5 (ask him which).
7. Audio: the "swell 6.21" in the plan is not in `audio/film-audio-v5.wav` (check with him).

## Rules learned tonight (also in memory)
- Time-box: a short scene gets a watchable result in about 30 minutes; lock floor plan, hands and cameras first.
- Never mirror an image to fix a side; fixes in a FRESH session with a better prompt describing the motion.
- Run the continuity checker on every sequence sheet and every render (`continuity-check` skill).
- Video models (AniSora) lower the quality: not for final picture.

---

# Film 02 "Mummy ka Birthday": RESUME HERE (written 2026-11-14, end of session)

Sourabh says "resume film 02" -> read this file top to bottom, then `README.md`, then start at "First steps".
Branch `film/02-mummy-birthday`. Latest cut: `render/rough-v2.mp4` (3:10, 77 cuts, audio v5). QA score **6/10**
(rough-v1 was 5/10). Target: **at least 8.5, and it must feel better than the posted Instagram reel**.

## How we work (his rules from this session; all also in memory)

1. **The loop:** build a cut -> visual QA + continuity check + taste QA score it -> show Sourabh the video, the score and
   the planned fix list, whatever the score -> his notes -> only then the next fix loop. Never loop on my own.
2. **Quality over speed.** No time boxes on film 02. "If you need time, take time. But I need better result."
3. **Never give the model a wrong image to "improve".** Every fix is a FRESH image session with clean refs only
   (sheets, clean masters, crops without the mistake). Second fail on a frame = switch method.
4. **continuity-check skill** (`.claude/skills/continuity-check/`, copied from the Do Thaliyan branch: merge it to main
   with this branch). Stage sheet `STAGE-SHEET.md` + ledger `LEDGER.md`; drawers self-check Q1 to Q10; a separate
   fresh checker gates every frame.
5. **Before ANY cut reaches him, I check every cut's first frame myself at full size:** eyeline (looking at the person
   she speaks to), age (a mother of about 38 to 40, never coy, girlish or flirty), the expression against the LINE she
   says, light and time of day, the room behind (no corridors that are not ours), hands, text on screens.
6. **Text on screens is never drawn by the image model.** Phone screens, the game and the clock are blank in the
   drawing; crisp overlay text is composited in, big enough to read on a phone.
7. Facts that are settled: hook stays as posted (beats, lines, timing; narrator opens the morning); no tears in this
   film; ornaments only when she goes out; she is never "perfect" (wear and tear by time of day); no rangoli; kaju katli
   only, the box closed with a red string; the hook and S5 are at NIGHT; the lead is an average build; Ask Maps is
   cut; the temple-trip struggle is in (S2-06 to S2-10); old music (Touching Moments Two, Sad Trio); no music under his
   game; part 1 only for now (ending decided after he watches part 1).

## His notes on rough-v2 (2026-11-14 evening), to fix in the next loop

1. **H1 (the first frame of the film):** she looks the WRONG way (right, toward the stove; his room is through the
   arch at frame LEFT); the face reads coy and flirty, not a mother calling her son; looks too young; freckle dots and
   a mole that are not on her model; cold blue tube light (the posted night kitchen was warm lamplight); a corridor seen
   through the arch (must be our hall); hair too wild for the start of the evening. Redraw fresh; H2 from the new H1.
2. **S1-03 (the twirl, "kaisi lag rahi hoon?"):** she giggles shyly with her eyes shut like a bashful girl. Must be a
   mother proudly showing off the saree to her son: one hand holding the pallu out, eyes open and ON him, brows lifted
   asking, warm proud smile mouth open on the line (posted 21.5 s is the model).
3. **S4 wishes:** the text is drawn by the image model (garbled, "Novembar"), too small. Fix: close on the phone in her
   hands, the screen filling most of the frame, the three wishes in big crisp overlay text sliding in; then a slow rack
   up to him laughing at the window; the screen goes dark in the same shot. No date line.
4. **S1 her entrance:** she pops into the doorway by magic (door shut, then she is standing there). His feet are giant
   in the foreground and his legs do not sit on the sofa right. "Work on this scene, the camera, the angle, everything,
   make it smooth"; "the mom is also not looking very good". -> a fresh director pass for S1 only (her door handle, the
   door opening in drawn steps with sun spilling, her stepping out in drawn motion, angles that keep both in one space,
   his pose physical, her a warm mother of about 40). Show him the S1 plan in words BEFORE drawing.
5. **H5 (frozen after the clang, "a very important frame"):** flat, symmetric, catalogue-like; she stands mid-floor
   away from the stove. My proposal (waiting for his yes): from the arch (his side), the dark doorframe soft in the
   foreground, a slightly high angle, her at the stove, back three-quarter, head bowed with a little of her lowered face
   in profile, the spoon and a little spilled milk by her feet, a warm lamp pool on her alone, the room falling dark,
   the dark blue window beyond; a slow pull back as the rewind begins. Same beat, timing and posture as posted.
6. **The day-to-night transition (S4-05 into S5-01) is bad:** an arch-shaped wipe with a ghost double exposure of the
   hall (AC, painting) over the kitchen. Do it like our earlier reels: reel eight (Totli Zabaan) Scene 8 ending and the
   Nani reel: a camera move through a window or across a fixed angle, one camera clock, never two drawings of a room
   dissolving into each other. Refs: `projects/everyday-ai-totli-zabaan-hi/board/fixes/ENDING-BRIEF.md`,
   `board/DIRECTOR-OPENING.md`, `board/DIRECTOR-S7-S8.md` (window-hole pull-out: the room plate behind a window hole
   cut in the exterior plate, one camera clock), and the Nani reel's transitions (`projects/everyday-ai-diwali-safai-hi/`
   SCENES and STORYBOARD files). The reel-direction skill has the rule ("Room to outside (or in)").
7. **General:** "many expressions are not aligned right", "the transition from one frame to another frame, the camera
   angle, many places there are many issues. Fix it." -> a full pass over every cut: expression against the line
   (EXPRESSION-ARC), cut-to-cut transitions (match moves, no pops), camera angles.

## The QA's fix list for the next loop (`render/QA-rough2.md`, section 6), ranked

1. Warm night kitchen (hook + S5), no blush on the hurt faces.
2. Unfreeze the actions (drawn motion): S1-03 twirl (GIF), S2-09 steps (GIF), S2-06 steps, S2-02 breath, S3-01 door +
   steps (KEY), S5-11 hand stop (KEY), S5-14 hands withdrawing (KEY), the stir loop (H1, S5-01, S5-12), blinks on held
   faces (S1-05, S4-04, S6-06, S7-12). Plan: `video/ANIMATION-PASS.md`.
3. One real painted game screen for every his-room shot; gunfire as screen light.
4. Score the struggle: a thin thread of her theme from S2-07 through the steps to the bell (sound).
5. Second trim, about -11.5 s (section 2), music re-conformed; he re-hears the audio.
6. Show the birthday: S1 opens on the calendar crop with the heart.
7. S1-07 cheek patch (soft cool pool, no pink).
8. S7 memory join: grey dissolve, not a white bleach; S7-09 to 1.0 s.
9. S7-12 / S7-13 mirrored room.
10. S4 merge into one phone shot (see his note 3) and S6-04 hold to 2.5 s.
Plus the motion design plan `video/MOTION-DESIGN.md` (section 5 build order; shared code is built:
`video/lib/motion.py`, `assemble.py`, `MOTION-NOTES.md`).

## The continuity gate's list (`frames/CHECK-1.md`, 38 items)

Rank by "would a viewer notice" (QA-rough2 section 3 says which). The big ones: his phone hand swaps between the call
shots (S3-01, S3-05, S4-03 left-handed vs S3-03 right-handed: make all one hand); S3 and S4 lit as golden 7:30 sun
instead of bright midday; his room mirrored between cuts (S7-02/S7-04, S7-05/S7-10, S7-12/S7-13); his far eye gold
in S5-04 and S7-13 (must be brown); the headphone cup off his ear in S5-03; floating bangles in S2-10-b; missing props
(her handbag on the chair in S1-01, his phone on the desk, the charging cable in S6-01, the moon in S6-01/S6-02); the
kitchen arch showing a corridor; the steel ladle (not a wooden spoon) in S5-12; the S1-05 background (her own door
behind her). Open calls for Sourabh: the hook pallu tuck (hook + S5 together or not), the S3-01 window position.

## First steps next session

1. Read this file, `README.md`, `DETAILS.md`, `EXPRESSION-ARC.md`, `STAGE-SHEET.md`, `LEDGER.md`,
   `render/QA-rough2.md`, `frames/CHECK-1.md`, `video/MOTION-DESIGN.md`, `video/ANIMATION-PASS.md`.
2. Ask Sourabh two things only: H5 direction yes or no (note 5); anything to add to the list.
3. Write the S1 re-staging plan (note 4) with a fresh director agent; show him in words; his yes.
4. Then the fix loop, in parallel agents (herdr panes): drawers (fresh sessions), the continuity checker, builders,
   sound. Build rough-v3, QA it, check every first frame myself, show him the video + score + next list.

## Where things are

- Frames: `frames/A-hook-s1-s2/`, `B-s3-s5/`, `C-s6-s8/` (each FRAMES.md marks the FINAL file per cut). Characters
  `chars/` (Mummy: `mummy-face-D2.png`, `mummy-sheet-E.png`, evening `-evening-d`, night `-night-d`, expressions
  `expr-cells/`; lead `lead-sheet-C.png`; phone-call pose `pose/call-ear.png`). Sets `set/` (HALL-M.png is the
  rangoli-free master, KITCHEN-N.png the night kitchen: make it WARM).
- Audio: `audio/film-audio-v5.wav`, `audio/timeline.json` (v5), `audio/NOTES.md`, `audio/CREDITS.md`, scripts in
  `audio/scripts/` (`zsh scripts/run.sh`).
- Build: per-block scripts `video/cuts/H1/build_A.py`, `video/cuts/_B/render_b.py` + `cuts_b.py`,
  `video/cuts/S6-01/build_C.py`; shared `video/lib/motion.py`; assembly `video/lib/assemble.py` -> run with
  `.venv-parler/bin/python` (system python has no numpy or PIL) -> `render/motion-assembly.mp4` (+ review copy).
- Old reel (the floor, every asset): `projects/everyday-ai-mummy-birthday-hi/` (pulled from HF; posted file
  `out/final-instagram-c.mp4`). Old-vs-new floor frames: `chars/floor/`.
- Codex image quota used this week: about 22 %.
