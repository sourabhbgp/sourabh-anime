# Avatar lab (session eleven, 2026-10-01)

How the avatar (`brand/characters/sourabh/`) was found. His photos (`ref/`) and the test images
stay local (`.gitignore`); this note keeps the lessons.

- **Likeness judge:** an independent agent compared each sheet with his photos and scored "would
  friends instantly say that is young him". Scores: soft storybook face 12 to 35%, anime 18%, a
  broad-face fix 45%, four variants in one grid 42 to 62%, the locked face about 65 to 70%.
- **What made it work:** his broad face with firm jaw corners (every early sheet drew a slim
  V-chin "handsome boy"), heavy-lidded eyes covering the top of the iris, a broad nose, full lips,
  the mole, and straight-on photos (selfie and mirror) as references.
- **ChatGPT habits:** in-place edits change little, so start a clean chat to get a real change. It
  drifts back to its earlier style inside one chat, skin drifts orange (give hex codes), the face
  slims and gets younger when small in a full-body row, so attach `face-final.png` every time.
  Asking for a 2x2 of variants in one image is the fastest way to compare.
- **Sourabh's calls:** age 19 (not 17), homely and not gadget-y (goggles and robots rejected),
  plain dark clothes (an oversized tee and shorts at home, grey tee), Beta's messy hair, livelier
  expressions, and a subtle brass key as the one mystery item.

## Signature item round (after version one)

Sourabh: the key is a mystery, not a differentiator. He wants something like Luffy's hat or Naruto's
headband, so the face is not "any AI young man". He liked the navy oversized tee and black shorts
look best (`navy-look.png`, from `outfits-sheet.png`).

- **Rejected by him:** gamchha around the neck or as a headband ("he is not a field worker, he is
  modern and educated"), headphones ("very common"), and a blue hair streak, a backwards cap or a
  chest emblem (all "common"). Also glasses and a hair antenna (`signature-test.png`).
- **Design round:** three independent designer agents (silhouette and shape, Indian audience
  memory, anime storytelling) proposed nine concepts. An independent critic scored them: Prompt Note
  7.5, symbol note 7.5, brass binder clip 6, focus clip, highlighter and charger 5.5, sweater knot
  and hair knot 5, pencil 4.5. None reached 9.
- **Critic's merged concept, about 9: the Prompt Note.** A palm-sized canary-yellow sticky note
  (`#FFD23F`) on the upper left chest of the navy tee, tilted about 10 degrees, bottom-right corner
  curling, with a hand-drawn `>_` (the prompt cursor). Words are never drawn by the image model:
  when a reel needs one, it is a HyperFrames overlay on a blank note. Comedy: the note sets up the
  joke, Mummy sticks the dhobi list on him. Hero: what he writes comes true, and the note becomes
  his crest. Runner-up: Dadaji's brass binder clip (kept for a superhero film).
- **Test:** `prompt-note-test.png`, four poses. The note stayed the same in size, place and tilt, and
  the glyph stayed clean, in all four. Sourabh has not decided yet. He will look at other anime
  for ideas and brainstorm again.

## Main character chosen: Ambi, the gold-eye boy (2026-10-15, open models on the Mac)

Sourabh dropped the "clone of me" avatar: the lead is an ORIGINAL manga-India character, name to come.
After 8 manga-India concepts (`concepts-manga-2026-10-15.md`) and 14 single-trait ideas, he picked
**M02 Ambi**: right eye honey gold, left eye dark brown (heterochromia), messy black hair with one front
curl, slim 19, warm brown skin, indigo wrap top with a mustard sash, black dhoti-cut trousers, mustard sandals.
Base image: `lab/open-image/out/MG2-M02-full.png` (local). Live lab page: https://claude.ai/artifact/TfZRiZAPWDyxstdYKyDq5S

- His idea: the eye colour can change in the story (both eyes gold when something happens); a clean
  single edit can do it (AMB-03).
- Liked as options to borrow: Indian angrakha cut (AMB-04), sleek fringe showing only the gold eye (AMB-08),
  white birth lock (N05), red and blue odd sneakers (N08), yellow monsoon cape (N09).
- Lessons: edits sometimes lose or swap the gold eye (check every image); laughing with eyes shut hides it;
  hair shapes are ignored by Z-Image text prompts (edit with FLUX.2-klein instead); "spiky + orange" becomes
  Goku and "cap + spiky" becomes a Pokemon trainer; small face traits vanish in full-body images.
- **Next (his call): work on his FACE first: close-ups, face structure variations, then lock it and train a LoRA.**

### Hair round (2026-10-16)
- Sourabh's favourite hair so far: `lab/open-image/out/HAIR-14-longer-b.png` (messy layered black hair, front fringe
  to the eyebrows, sides past the ears). Good neighbours: `HAIR-20-b-collar` (a touch shorter at the back),
  `HAIR-22-b-volume` (more lift), `HAIR-22-b-windswept`.
- FLUX.2-klein 4B limits found: no sense of "a little" (small edits change nothing or everything), "spikes" and
  "long bangs" go wild, it rewrites all the hair when asked to change only the back, and it confuses left and right
  (covered the gold eye). Options raised: ChatGPT for precise hair design, or test Qwen-Image-Edit-2511 (20B, Apache)
  on free Hugging Face GPU time; masks need a licence-safe model.
