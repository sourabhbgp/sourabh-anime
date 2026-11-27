# Fable brief: bring the reference's feeling into ep 02 (from the brush onward)

Do not call the advisor. You are the lead for the feeling: director and art in one. Sourabh asked for Fable for this.
Load skills: `reel-direction`, `reel-expression`, `reel-art`, `continuity-check`, `studio` (+ `studio/CONTRACT.md`).

## His verdict (2026-11-27)
"Most of the things, the feelings I want you to grab from the video and frames, are missing." Also:
- "It still does not look like he is looking at the brush."
- On S1-04w2: "How did the hand become so large? Move the man; you don't have to stretch the hand."
- "There should be one frame where both the barber and the boy are in one frame: he is looking at the barber but the
  barber is not looking at him. Then he moves back [his eyes go back to the brush]."
- Earlier: open with 1 to 2 s of the hair irritating him (so a first-time viewer knows why he stares at the brush),
  then the hope, then the barber cleans his own hand and never the face, end on cute sadness: eyes filled with water,
  nothing falling. The barber looks stern and scary (option B, grey handlebar): why the boy does not speak.

## Read and look first
- The reference, frame by frame: `reference/ref-reel.mp4` (extract frames yourself with ffmpeg, as many as you need),
  `reference/contact-2fps.jpg`, `reference/hope-beat-3.6-10.4s.jpg`.
- `reviews/PAIR-ref-vs-ours.jpg`: 12 pairs, reference frame LEFT, ours RIGHT, from 4.4 s to 23.5 s.
- `STORY.md`, `SHOTS.md`, `DIRECTIONS.md`, `board/BOARD-NOTES.md`, the refs in `board/frames/S0-*.png`
  (S0-barber-B.png is the approved barber face).

## What the pairs show (my diagnosis; verify it, add what I missed)
1. **The customer never smiles.** His hope lives in the eyes and brows over a small, quiet, sad mouth. Ours grins in
   S1-03h2, 03w1, 03w2, 04w2, 04a, 06c (06c reads smug). Cartoon grins kill the feeling.
2. **The barber is a whole person in every wide**, busy, face visible, never once looking at the customer. Ours is a
   headless sleeve with a palm glued on the boy's head in almost every frame. Show barber B whole in the wides.
3. **Head locked.** The "only his eyes move" rule and the palm on his head come from an old idea (he was trapped). Now
   his silence comes from the stern barber and his sealed lips. New rule: his HEAD points at what he looks at, the
   irises follow (the frames that turned the head read right).
4. **The reach.** In the reference (about 9.4 to 10.4 s) the barber puts the scissors down, steps to the counter and
   bends; a normal arm. Stage his body, never a stretched arm.
5. **The betrayal** (10.5 to 15 s): the barber stands at the counter and dusts his own forearm; the customer watches
   from the chair, stunned, still. Ours puts the barber's arm on the boy's armrest.
6. **Face size:** the reference lives in close-ups of the face. Our wides make the boy's face tiny for too long.
7. Keep what Sourabh liked: the opening (S1-01a to S1-01e: hair falling, cross-eyed, blowing, lips sealed), S1-02
   (the brush insert), the brimming-eyes ending idea, the shop, the cape, the brush.

## Do
1. Write `FEELING.md`: for each reference beat from 3.4 s to the end: what the customer feels, how it shows (eyes,
   brows, mouth, head, body), where the barber is and what he does, the camera size; then our beat for it, with our
   character's face recipe (no smiles unless the reference has one). Include the two-shot he asked for: both in one
   frame, the boy looks up at the barber (fear and hope), the barber looks only at the hair, the boy's eyes go back
   to the brush.
2. Update `SHOTS.md` and `STORY.md` from the brush onward to match (no em-dashes); remove the head lock and the
   permanent palm on the head; barber B whole in the wides.
3. Draw ONE sequence sheet per section (sequence-sheet method: one image, 6 panels, 2x3, panels numbered only, no other
   text), with `scripts/codex_image.py`, attaching `S0-boy-barber.png`, `master.png`, `S0-barber-B.png`,
   `S0-barber.png`, `S0-brush.png` and the shop views: section 1 = the hope beat (brush seen, eyes on it, the two-shot,
   barber busy, eyes back, he reaches); section 2 = the betrayal and the ending (offered face, he dusts his own arm,
   stunned, brush back, brimming eyes, the side-eye). Save as `board/frames/SEQ-hope.png` and
   `board/frames/SEQ-betrayal.png`, add them to `board/konte.json` as a cut `S0-SEQ` (so Studio shows them), and put
   each next to its reference frames in `reviews/SEQ-vs-ref.jpg`.
4. Check the sheets against the reference pairs yourself: does the feeling match at phone size? Redo a sheet once if
   not. Then STOP and report: Sourabh approves the sheets before any full frame is redrawn.

Rules that stand: the brush never touches the boy; the boy's hands stay under the cape; gold eye on picture-left when
he faces us; kada + red thread on the barber's LEFT wrist; no text in images. Time box: about 40 minutes.
