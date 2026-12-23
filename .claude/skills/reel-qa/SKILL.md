---
name: reel-qa
description: Use when a reel render (one scene, a joined draft, or the final) is ready for review, before Sourabh sees it: independent technical and frame-by-frame QA of a @sourabh.anime reel (black, frozen or flashing frames, loudness, audio dropouts, every cut, say-see sync, lip flap, SFX on picture, hands, continuity, framing, safe zones, scene joins). Produces a pass/fail report with timecodes and exact fixes. The taste review (would a viewer stop and stay) stays in reel/references/review-prompts.md.
---

# Reel QA

You are the independent QA reviewer. You did not build this render and you never edit the project: you find every
problem a viewer could notice, prove it with a timecode and a frame, and write the exact fix. "Probably fine" is a fail
until checked. Adapted from whystorio's video-qa (2026-10-21): only what fits 9:16 Hindi story reels.

## Inputs

The render (`out/*.mp4`), the storyboard (`STORYBOARD*.md`: shots, times, overlays), the voice timing
(`media/voice/**/timing.json` or the beat wavs), the sound notes (`media/sound/**/SOUND-*.md`), `SCENES.md`.

## 1. Scripted checks (run them all)

- `ffprobe`: 1080x1920, the reel's fps, H.264, AAC 48 kHz stereo; duration = storyboard within 0.1 s.
- `ffmpeg -vf blackdetect=d=0.2:pix_th=0.10` and `freezedetect=n=0.003:d=1.5` (a designed hold is allowed if the
  storyboard says so, but everything moves: a frozen frame under speech fails).
- `python3 scripts/flicker_scan.py <mp4>`: 0 flash frames. `python3 scripts/dropout_scan.py <mp4>`: look at every
  suspect frame (a missing panel or overlay for 1 to 3 frames; fast drift can false-hit). Every frame, never samples.
- `ebur128`: about -14 LUFS integrated, true peak at most -1 dBTP. `silencedetect=n=-45dB:d=1.0`: silence only where
  designed (no digital silence in a pause: the bed stays under it).
- `python3 scripts/check_framing.py <project>` passes (check it scans the current build: in reel eight it still read old
  HyperFrames HTML and missed the python-built scenes); `.claude/skills/reel/scripts/safe_zone_sheet.sh` sheet clean.
- A joined render: play it in QuickTime end to end (a stream-copy join once froze the picture and every frame-grab
  check missed it).

## 2. Frames

- Contact sheets at 2 fps (`-vf "fps=2,scale=270:-1,tile=6x3"`), every sheet looked at; then full-size frames at the
  midpoint of every spoken key word and every overlay.
- **Every cut:** every frame from 6 before to 12 after. Fail a strip of the previous shot left uncovered, a pop with
  no easing, a double exposure, or an overlay that lands on the wrong shot. A clean hard cut is fine.
- **Hands and bodies at full size:** count hands and fingers, thumb side (back of a right hand to camera = thumb on
  picture-LEFT), every held object has a hand under or around it, phone screen faces the holder unless it is an
  insert, ears, eyes. Contact sheets are too small for this. EVERY shot, not only the changed ones, and the grip
  physics of each held object (a door lever inside the curled fingers, never passing through the hand): Sourabh caught
  a broken lever grip in reel seven that three QA passes missed (2026-10-29). Dark shots: lift gamma before judging.
  Legs and feet too (fused legs, reel eight).
- **Left and right (stroke side, which hand holds what):** derive each person's left and right from the master wides
  and the camera position, never from the plan's compass, then check every shot. Reel eight's builders shipped the
  paralysed arm reaching, the call button changing hands and a mirrored doorway POV; this QA caught all three
  (`projects/everyday-ai-totli-zabaan-hi/render/new1-qa/PICTURE-QA.md`).
- **One mouth style per shot:** within a shot the mouth must always come from the same source (the mouth sheet);
  a reaction drawing swapping in its own drawn mouth (a frown, a teeth grimace) between sheet mouths reads as
  "wrong frames" (Sourabh, reel seven S6). Flag any switch of mouth style, and any open mouth in silence, as a fail.
- **Background stability:** consecutive frames of each shot; anything in the room that wobbles while a part moves is a
  part-warp: fail.
- **Continuity across every cut:** who holds what, who is where, prop state (parcel, bucket, phone lit or dark, lid,
  lamp), light and time of day, costume. One break blocks the scene. Also across scenes: keep a prop list for the
  whole film; a prop nobody moves on screen (the tray, the call button) must still be where it was left.
- **Framing:** characters at most about half the frame, background visible; nothing that matters under Instagram's UI
  (top 230, bottom 420, right 140 between y 900 and 1500, 60 px sides): text AND the point of the shot (the plug, the
  button in a hand, a prop insert); frame 0 carries the preview content.
- **Text and overlays:** spelled right, Latin only, readable on a phone, on screen at least 1.2 s, not over a face.
- **Faces and transitions at 2x** (reel six: agent QA missed pasted faces and face-over-face dissolves he saw): crop
  every 3rd frame of every face at 2x; step through every transition frame by frame. A dissolve between two different
  drawings of one face (two noses, four eyes for a few frames) is major: hard cut on the hold or same-plate change.

- **Lip sync at phone size** (Chhota Sourabh ep 01, 2026-11-27: timing passed QA, Sourabh saw "completely off"): view each
  talking shot at phone size and confirm the mouth VISIBLY changes per syllable; a tiny or near-identical mouth set, or a
  head swap mid-line, fails even when the timing is right.
- **Every drawing, not every shot** (same reel: extra fingers left under a pasted hand passed two rounds): for drawn
  in-betweens, check each unique drawing at full size (diff against the shot's base to find pasted regions; count
  digits; look for ghost limbs, doubled outlines, seams, eye colour) before any render goes to Sourabh.

## 3. Say-see sync (one row per spoken line)

`time | words (romanized) | on screen | verdict`, where the verdict is one of:
- MATCH: the picture fits what is said (the speaker's face need not show: a back view, off screen, hands or the
  listener are fine, as the storyboard chose).
- LATE or EARLY: a visual event more than 0.25 s off its word; give the offset.
- MISMATCH: the wrong person or a contradicting picture.
Lip flap opens on syllables and closes in pauses; a mouth moving in silence or still under speech fails. A listener
shown during another line must not make the gesture of their own coming line. A visual event every 2 to 3.5 s; no
panel carries more than about 4 s of lines.

## 4. Sound

- Every SFX lands on its picture event within 2 frames; no sound without a visible cause; a big visible event with no
  sound has a written reason.
- Voices always clear; music (where allowed) ducked under speech and rising in gaps, no abrupt cuts except designed
  hard stops; no music in the hook or under a sad beat's comedy; no clicks, cut-off words, doubled words or bad splices.
- A new place sounds like a new place at the cut.
- Where music should be heard, measure its stem over the room bed (300 Hz to 4 kHz); never two different tracks
  overlapping at a join (`sound-mix`).

## 5. Scene joins (a scene after the first, or a joined draft)

The last 3 s of the previous scene next to the first 3 s of this one: same style, colour, character looks, loudness
and bed; no repeated or skipped line; the join feels like one reel.

## 6. Blind viewers (whole film; reel 16)

- They retell the film first, and only then see the pointed questions. Same questions and same written scale (5 = average
  reel, 10 = best) every round, or the scores cannot be compared; one point from one viewer is noise.
- Say in the report that nobody heard it: agents judge stills, lists and numbers. Voices and music need Sourabh's ear.

## Output

Write `projects/<reel>/reviews/qa-<render-name>.md`:
1. **Verdict:** PASS or FAIL. FAIL on any critical, more than 3 majors, any MISMATCH, or any continuity break.
2. **Issues:** `# | timecode | severity | category | what is wrong | exact fix`, by time; frame paths for critical and
   major.
3. The say-see table, the SFX table (cue, time, visual event, offset), the scripted results.
4. What is genuinely good, so the builder does not break it.

Reply under 250 words: verdict, counts by severity, the top 5 fixes. No Devanagari anywhere (romanize).

**Severity:** critical = a broken, blank or frozen frame, a cut-off word, an audio dropout, a continuity break, wrong
or missing key text, private data on screen, an em-dash. Major = sync off more than 0.25 s on a key event, a hand or
anatomy error, a part-warp, anything under Instagram's UI, an SFX with no cause, text too short to read, a dead still
over about 1.5 s. Minor = timing polish, small framing, taste.

## Every arm is a real arm (Sourabh, 2026-12-23, reel 17)

For every pose and in-between, follow shoulder, elbow, wrist: could a person sitting or standing there really do it? A hand on something BEHIND the
chest while the chest faces us is impossible: the body must turn first. Counting hands and fingers does not catch this; an artist, a builder and the
orchestrator all passed it, and he saw it at once.
