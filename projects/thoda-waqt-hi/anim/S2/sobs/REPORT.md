# Sobs pilot: his crying shoulders in S2-16c from the video model (no face), 2026-11-17

Brief: `projects/thoda-waqt-hi/ANIM-BRIEF-S2-SOBS.md`. v8 is untouched; nothing here is committed.

## Result

| What | File |
|---|---|
| Compare, full size (left v8, right the shoulders; 24.0 s to the end, 3 passes, v8's sound) | `S2-16c-compare.mp4` |
| The same at phone size | `S2-16c-compare-phone.mp4` |
| Right side alone | `work/final-right.mp4` |
| Stills | `work/final-peaks.png` (rest, catch 1, catch 2), `-phone.png`, `-strip-c1.png`, `-strip-c2.png` (every frame of each catch), `-edges.png`, `-drawings-hand.png`, `-drawings-neck.png`, `-body-rest-peak.png`, `-changed.png` |
| Numbers | `work/final-checks.json`, `work/final-schedule.json` (which drawing on which frame) |
| How the body moves in held-in crying, the spec | `RESEARCH.md`, `spec.py` |

## The setting that worked

- **Model:** Index-AniSora V3.2 on Modal (H100), 8 steps, guide 1.0, shift 5.0, 33 frames, **first frame = last
  frame = the plate**, `sobs_i2v.py` (Scene 1's script, unchanged). Four clips in one container.
- **Crop:** 812x868 plate px around the two of them, scaled 8/7 to 928x992 (`prep.py`). The model gave back 928x976
  (it squashes, it does not crop: checked), so it is scaled straight back onto the crop.
- **Used clips:** `r1c-one-ms3` (one caught breath, motion score 3.0) for both catches, `r1d-breath` (slow breathing,
  motion score 1.5) for the breathing. Prompts in `runs/run1.json`.
- **Mask (`masks.py`): his neck, shoulders, back and arms, and her hand on his far shoulder. His HEAD stays the
  plate**, with her hand on it and her forearm. Reason: the model lifts the whole upper body with the head, and in
  the two-catch clip it turned his face out and drew one. With the head pinned, the shoulders hitch up toward it,
  which is what the pose gives (she holds his head). The static things sit in front of what moves (hair over the neck,
  her forearm over his t-shirt), so the mask edge there is a real overlap edge and nothing has to be blended.
- **Retime (`render.py`):** every model frame is a whole drawing; nothing is warped. The travel of his shoulder line
  is measured in every model frame, and for each output frame the drawing nearest the spec curve is shown (chosen
  over the whole stretch at once). So the model's own timing does not matter: one clip of one catch gives both
  catches and they land on the sound.
  - Catch 1: sound 25.12, the snatch on frames 25.125 to 25.208, 10.6 px. Catch 2: sound 25.96, snatch 26.00 to
    26.04, 16 px. Snatch 2 frames on ones; held 0.25 s with every third frame dipping 2 to 3 px (the tremble); sink
    0.45 s on twos (steps 3, 3, 2.6, 0.8, 0.8 px); breathing on threes, 3.7 px then 2.7 px.
  - Catch 1 uses the clip's falling drawings played backward for its rise, catch 2 the rising ones, so the two
    catches are not the same drawings on the way up.
  - Rest holds ONE drawing (hopping between look-alike rest frames boils: 2 to 2.8 levels a hop).
  - The model's rest drawing takes over inside the S2-16b to 16c swap (24.83 to 25.00), so the plate-to-model change
    of texture (2 levels) is never seen on its own.
- Colour matched to the plate from frame 0; sharpness per frame with an unsharp mask (needed 0 to 0.04: the frames
  came back as sharp as the plate).

## Judgement (from frames and measurements; I cannot watch it play)

| Question | Answer |
|---|---|
| Faces | her face, her saree and braid, the room: 0 levels different from v8 on every frame (the plate's pixels). His face is never drawn |
| Jelly / warping | none: whole drawings. Her hand on his shoulder has five fingers and its bangles in every drawing used |
| Seam | none found at 2x and 4x (hair over neck, wrist, forearm, saree side, bottom fade). Model minus plate on the mask's soft edge: 3.6 levels at most |
| Sharpness | 7.36 to 7.56 inside the mask against the plate's 7.36 |
| Black / frozen | none; nothing still over 1 s (the push never stops) |
| Reads on a phone | the two catches yes, small: 52,000 and 69,000 changed pixels (the wind work's bar for "reads" is 30,000 to 40,000); on a 405 px wide phone picture they are about 4 and 6 px. The breathing (32,000) is felt more than seen |

**Pass on every measured point.** Open, for Sourabh's eye:

- **The tremble is small:** 2 to 3 px for one frame, twice per catch. It shows at full size, not on a phone. The clip
  has no drawing between the peak and 3 px under it, so a bigger shake needs another clip (first frame = last frame
  = a RAISED drawing, prompt "trembles"), about $0.30.
- **Size is a taste call:** 16 px is this clip's most. Smaller is one number (`gain` in `runs/plan-final.json`);
  bigger needs a new clip.
- His body also leans about 10 px toward her at the peak (the model's choice). It reads as hunching into her.
- His head does not move at all. If that looks pasted in motion, the next step is a second, small head layer.

## What failed (do not repeat)

| Tried | Result |
|---|---|
| 49 frames, "hitch up twice ... then slow breaths" (the brief's wording), r1b | he lifts his head and the model draws his face, mouth open: unusable. Do not ask the model for the sequence; ask for ONE move and retime |
| The mask over his head and her hand on it (first plan) | the head rises 8 to 11 plate px, and in r1a slides 8 px sideways: it would leave her shoulder and double the hair edge |
| Seed 4096, motion score 2.0 (r1a) | usable body, but the head slides; not needed |

## Cost

One run, four clips, 749 s of an H100: **$0.98** of the $6 cap (the two used clips are about $0.49 of it). Two more
tries were re-times on the Mac, no GPU.

## Rebuild

```
M=~/Desktop/personal-brand/experiments/voice-clone/.venv/bin/modal ; P=../../../../../.venv-parler/bin/python
$P prep.py ; $M run sobs_i2v.py --jobs runs/run1.json ; $P masks.py
$P analyze.py raw/r1c-one-ms3.mp4          # what a clip did, part by part
$P render.py --plan runs/plan-final.json --tag final ; $P checks.py --tag final
```
