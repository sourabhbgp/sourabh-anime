# Expressions, emotion and lip sync without a video model (2026-10-23)

Question (Sourabh): how have animators made characters talk and change emotion for the last 25+ years, and which of
those methods can we use for the lead? Video models are out for now.

## What we do today

`lab/lip-flap/`: one ChatGPT grid of the same face with 4 mouths, aligned and blended onto the held panel, and the
mouth state picked from voice loudness (`scripts/lipflap.py`). This is the anime method (below), automated. Its
limits: the face never changes expression mid-line, eyes never blink, and the mouth ignores the actual sounds.

## How the craft splits the face

Every studio method splits a face into parts that move on their own timing:

1. **Pose / key expression**: the big drawing (happy, hurt, angry). It changes only on acting beats.
2. **Eyes and brows**: blinks, looks, brow raise or knit. This is where most emotion reads.
3. **Mouth**: dialogue. Changes many times per second.
4. **Secondary**: head tilt, shoulders, breath, hair. Keeps a held frame alive.

A still face that only flaps its mouth reads as dead; a face that blinks, shifts its eyes and changes brows on the
beat reads as acting, even with crude lip sync.

## The methods

### 1. Anime limited animation (kuchipaku, 口パク)
- The face/body is a held drawing; mouths are drawn on a separate layer: usually closed, half, open (sometimes a
  fourth). Timing follows the voice rhythm, not exact phonemes (Japanese voices are often recorded after the art).
- Blinks: open, half, closed, half, open over a few frames, every 2 to 5 s, and on emotional beats.
- Emotion changes are a new key drawing with 1 to 3 inbetweens (e.g. smile to hurt: brows drop first, then mouth).
- Holds on twos or threes (12 or 8 drawings per second). Cheap, very stylised, and it is our look.
- **Fit for us: best.** We already do the mouth part. Missing: blinks, brow/eye changes, expression transitions.

### 2. Western mouth chart (Hanna-Barbera / Preston Blair)
- 6 to 9 mouth shapes mapped to sounds: M/B/P closed, ee, ah, oh, oo, F/V, L, rest.
- Real lip sync: the mouth makes the shape of the sound. Classic TV cartoons, The Simpsons, most YouTube 2D.
- Automatic timing today: **Rhubarb Lip Sync** (free, command line) reads the audio and outputs which of 9 mouths
  (A to H plus X rest) on which frame. Works on Hindi audio in its phonetic mode (language-independent).
- **Fit for us: strong upgrade** over loudness flap: same pipeline, 6 to 9 mouths per face instead of 4, Rhubarb
  replaces `lipflap.py`. Cost: one more mouth grid per face angle. Risk: too-exact lips can look less "anime".

### 3. Cut-out / puppet rig (South Park, Toon Boom Harmony, Moho, Adobe Character Animator)
- The character is drawn once in parts (head, eyes, brows, mouth set, arms). Software swaps mouths and eyes and
  moves parts on bones. Character Animator even drives the face from a webcam and audio live.
- **Fit for us: medium.** Fast once built, but every angle needs its own rig, and it tends to look stiff and
  "Flash cartoon". Character Animator is paid (Adobe), not allowed by our free-tools rule.

### 4. Live2D (VTubers, gacha games, visual novels)
- One layered anime illustration is meshed and deformed: head turns ~30 degrees, eyes blink, brows and mouth morph
  smoothly, breathing, hair sway. Emotions are blended presets. This is the closest to "fluid anime face" without
  drawing every frame. Free editor for individuals and small businesses under 10 million yen yearly sales.
- **Fit for us: worth a test, with a warning.** It needs a layered art file (separate hair, eyes, brows, mouth,
  face): ChatGPT gives flat images, so the parts must be cut and painted by hand or by us. And it deforms the
  drawing, which is close to the "no part warps" rule (that rule was about bending a flat still; a proper Live2D rig
  is designed for it, but the review must check it). One fixed angle per rig. Limit: small head turns only.

### 5. Full hand-drawn (Ghibli, feature films, anime key scenes)
- Key drawings for each acting beat, inbetweens for every change, often on ones for emotional moments.
- **Fit for us:** the principle, not the labour. We can do it on short emotional beats: 3 to 5 ChatGPT drawings of
  one transition (neutral, brows drop, eyes lower, mouth tightens, held hurt) played as a short sequence.

### 6. 3D with toon shading (Guilty Gear, many modern anime CG scenes)
- A 3D model with shape keys for every expression and mouth; renders like 2D. Fully fluid, any angle.
- **Fit for us: later.** Big modelling job; this is where the Blender lab leads, not a quick win.

## Techniques every method uses (cheap wins for us now)

- **Blink track**: 3 eye drawings (open, half, closed) per face. Random every 2 to 5 s, plus on emotion changes.
- **Eye darts and looks**: eyes look away before a hard line, back on the payoff word.
- **Brows lead the emotion**: brows change 2 to 4 frames before the mouth does.
- **Anticipation and hold**: a tiny opposite move before the change, then hold the new face still long enough to read
  (emotional beats hold longest, matches our "emotion = held frames" rule).
- **Talk on accents, not every syllable**: mouth opens widest on stressed words; small words get half or closed.
- **Breathing/idle**: a slow 1 to 2 px rise on the whole body layer keeps holds alive (whole layer, not a part).
- **Dope sheet**: the animator writes the line frame by frame, then times mouths, blinks and beats to it. Our
  equivalent: a timing file per line (word times from the audio) driving all tracks.

## Recommendation

Build on method 1 (it is our look and half done), add the cheap wins, and test method 2 for the mouth:
1. Per face angle, one ChatGPT grid set: 6 to 9 mouths (Rhubarb set) + 3 eyes (blink) + 2 to 3 brow/eye states.
2. Rhubarb times the mouths from our audio; a blink track and emotion-beat cues come from the script.
3. Emotion change inside a line = 2 to 4 full-face drawings (not patches; patches ghosted before).
4. A side test of Live2D on one lead portrait only if the above still looks stiff.

Test: one lead line with an emotion turn in it (warm to hurt), both mouth methods, side by side.

## Sources
- Live2D licence (free under 10M yen sales): https://help.live2d.com/en/?p=2172 , https://www.live2d.com/en/?p=586
- Rhubarb Lip Sync (9 shapes, Hanna-Barbera basic six): https://github.com/wzpan/rhubarb-lip-sync (mirror of danielswolf/rhubarb-lip-sync)
- Limited animation, separate mouths, mouth charts: https://pixune.com/blog/what-is-limited-animation/ ,
  https://digitalcommons.georgiasouthern.edu/curio-symposium/2020/2020/22
- Lip sync in limited animation research: https://www.mlab.phys.waseda.ac.jp/portfolio/voice-animator-automatic-lip-synching-in-limited-animation-by-audio/?lang=en
