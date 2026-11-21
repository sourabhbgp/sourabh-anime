# Chhota Sourabh sample v1: notes

`out/sample-v1.mp4`: 13.0 s, 1080x1920, 30 fps, -14.2 LUFS, true peak -1.6 dBFS. Key frames in `out/frames/`.
Source: `video/` (HyperFrames project; `compositions/scene.html` is the whole scene, `index.html` holds the sound).

## What the drawings did vs what code did

**Drawings (10 files):** every face and every pose. Six kid poses, two Mummy poses, the teddy, the room.
Nothing about expression came from code.

**Code (HTML + GSAP), everything else:**
- Mouth flap: swapping scold-open / scold-closed per syllable (about 8 swaps a second), timed from a
  syllable list per line, so the flap has speech rhythm instead of a metronome.
- Finger wags: swap to scold-down and back, with squash before, stretch after, a 2 degree lean.
- Body: squash and stretch on stressed syllables and wags, idle breathing (1.2 % scale), the startle jump
  with stretch up, squash on landing and an elastic settle, a 10-step tremble while caught, the sheepish sway.
- One blink (3 frames).
- Teddy: guilty flinches and a slow double wobble, then it tips 90 degrees on its stool leg with two small bounces.
- Mummy: slides in from behind the door post, clipped to the doorway with a CSS `clip-path`, little laugh
  shakes, a squash-settle on her pose swap, a slow sway.
- Camera: slow push the whole film (characters 1.00 to 1.08, room 1.00 to 1.045, so the room moves slower:
  the parallax), a punch-in at the catch, an ease back at the grin.
- All graphics drawn in code: speech bubble (pop, squash-swap to line two, exit), title pill and both titles
  (per-word pop, blur-out), "?" badge, shock lines, sweat drop, landing dust puffs, "hehe", hearts, sparkles,
  floor shadows (kid shadow shrinks during the jump).
- Sound: 11 SFX placed so each peak lands one frame after its picture, music ducked under the bubble pops and
  the catch.

Small art prep done in Python (copies in `video/assets/`, originals untouched): erased the "((" wag marks
beside the finger on scold-open (only that pose had them, so they would have flickered with the mouth flap),
and cut the teddy's baked floor shadow (it would have rotated with the teddy when it tips).

## What was hard

- **Fitting it in 1080 px width.** Kid at 40 % height + teddy on his left + Mummy in a doorway that sits
  centre-right. The kid ends up centre, not left-centre, and Mummy only reads because her head sits above his.
  In my first render his head covered her face during the jump (right at the reveal); fixed by moving her
  46 px right (her back edge now hides behind the post, which reads as peeking) and a lower jump.
- **Where the teddy falls.** It cannot fall left (it would leave the frame) so it falls right, towards the
  kid, and lands behind his legs.
- **The wall tube light** sits right under the title line and looked like a stray underline; the title now
  sits on an opaque pill.
- Loudness: HyperFrames has no master bus limiter, so the render came out at -16.8 LUFS. I raised it 2.7 dB
  with an ffmpeg limiter afterwards (video stream copied, not re-encoded).

## What looks fake (honest)

- **Pose swaps are hard cuts.** Down-pointing arm, caught, grin: the arm teleports between drawings. Squash
  hides it a little but it reads as "cut-out animation", not drawn animation. Real in-betweens need more drawings.
- **The whole body squashes as one piece.** Code moves the full image; no head-leads, arms-follow overlap.
  Splitting the drawings into head/body/arm layers would fix most of this.
- **The mouth flap only has two shapes** (open, closed), so it is South-Park lip flap, not lip sync. Fine for
  a speech bubble with no voice; with a voice you would want 4 to 6 mouth shapes.
- **The fallen teddy** lies half behind the kid's legs: readable but messy. The cleanest fix is a drawing of the
  teddy lying on its side, or a different layout.
- **Mummy's swap** (laughing to smiling) is a one-frame swap with a tiny squash; it works because she is small
  in frame.
- Rotation of the stool on one leg is rigid (no bend), which suits a plastic stool.

## Honest limits noticed

- Code gives unlimited, cheap, exact motion of **whole drawings**: timing, squash, camera, parallax,
  effects, text, sound sync. That part is strong and fast to change (a timing tweak is one number).
- Code cannot make a new **pose or expression**. Every acting beat costs a drawing, and the drawings must be
  registered (same scale, feet in the same place). These were well registered (open/closed/blink match
  to 1-2 px; scold-down needed a 10 px nudge).
- Readability ceiling at phone size: the kid's face is the only thing big enough to act; Mummy's expression
  barely reads at 9:16 without a cut to a closer shot.
- Rendering is not the bottleneck: 13 s rendered in about 15 s.

## Time per step (wall clock, about 16 min in all)

| Step | Time |
|---|---|
| Read brief, HyperFrames skill, pipeline | 3 min |
| Inspect art, measure registration, prep (wag marks, teddy shadow) | 5 min |
| Write the composition (one file, about 310 lines) + sound | 3 min |
| Check + two snapshot passes and fixes (safe zones, title pill, hearts) | 3 min |
| Render (17 s), frame-by-frame QA, loudness fix, one re-render | 2 min |

## Checks run

- `hyperframes check`: 0 errors. Warnings left: TikTok/YouTube Shorts title safe zones (Instagram passes),
  file length, a 2 ms tween overlap.
- Every frame distinct (390/390), no freeze over 0.25 s. Contact sheets of all 390 frames reviewed: kid's feet
  stay put across open/closed/blink swaps, Mummy only inside the doorway, nothing cut off, text readable.
- Loudness measured, not listened to.

---

# v2: voice and the new cute design

`out/sample-v2.mp4`: 17.6 s, 1080x1920, 30 fps, -14.0 LUFS, true peak -1.5 dBFS. Key frames in `out/frames-v2/`.
Same project (`video/`). The v1 render stays in `out/` and the unused v1 kid copies are gone from `video/assets/`.

## What changed

- **Voice drives everything.** `voice/take2-b.mp3` starts at 0.3 s. I checked the line times against the waveform,
  not only Whisper: Whisper skipped Mummy's soft laugh (5.95-7.2 s) and the kid's giggle "Hehe" (9.8-11.3 s), and
  folded them into the next words. Film beats: lines 1-2 run 0.3-6.0, laugh + line 3 6.25-9.9, giggle + line 4
  10.1-14.5, line 5 14.85-16.55.
- **No bubbles, no second title, no "?" or "hehe" text.** Only the hook pill, from frame 0 to the end. "Mummy" in it
  gives a small hop when she appears.
- **Lip flap from loudness** (`scripts/lipflap.py` on the leveled voice, values written into the scene by
  `video/fill_flap.py`): closed / half / open per frame, one frame ahead of the sound. Each character only flaps
  inside their own voice ranges. Line 3 has no flap (hand over mouth), as briefed. The laugh and line 3 instead drive
  her shoulder shakes and nods, timed to the voice's loud onsets.
- **Mouth-only flap sets** (`video/prep_v2.py`). The new kid drawings are redrawn per pose, and their legs drift up to
  16 px between "closed" and "open". Swapping whole drawings at flap speed would make him jitter. So each set keeps
  one base drawing and pastes only the other drawing's mouth (connected non-skin pixels near the mouth, holes
  filled) onto it after erasing the base mouth with skin colour. The "half" mouth is that open mouth squashed to 55 %
  in code. Result: scold, down, grin and Mummy-smile each get closed/half/open drawings that differ only in the mouth.
  Pose swaps (up, down, caught, grin) are registered on head + feet; the feet stay on one line.
- **Cute motion:** soft sine hops with a squash on stressed words (fewer and softer than v1's punches), a lean towards
  the teddy on each point-down, giggle bounces with head tilts on every "he" of the giggle, a shy sway through line 4,
  a lean towards Mummy on the word "Mummy", and a happy hop with hearts and sparkles after her last line.
- **Camera, 4 framings** (both layers share the framing, so his feet never slide on the floor; only a slow drift has
  parallax): room 1.1x, then **1.9x on Mummy for the laugh and line 3** (her face is about 200 px wide, his caught face
  big in the lower left: a two-shot), back to him 1.3x for the giggle and line 4, then 1.45x two-shot for line 5.
- **Teddy:** no fall (it would land behind his legs again). Guilty flinches on each point, a startled hop on the catch.
- **Sweat drop** sits on his temple. Beside his head it read as Mummy's sweat in the 1.9x shot.

## Sound

- Voice leveled per line first (`video/prep_voice_v2.sh`). The raw take had the kid's stern lines at -18 LUFS, his
  sheepish line at -25.6, the giggle at -29.4, and Mummy at -27/-28. On a phone she would have been lost. Now kid
  stern -14.9, Mummy -17.6, giggle -20.6, line 4 -18.3. Stern stays a little louder.
- Music: v1 bed, one steady duck from 0.3 s to the last word (no pumping in the short gaps), about 10 dB under the
  voice. Comes up for the 1 s ending.
- SFX only in gaps between words: title pop at 0.0, whoosh as she slides in, a soft hit + landing click + sweat pop
  during her laugh (before "Arre"), two soft camera whooshes, sparkle after her last word.
- Render came out at -14.4 LUFS; +0.4 dB in ffmpeg (video copied) gives -14.0, true peak -1.5.

## What still looks fake (honest)

- **Pose swaps are still hard cuts.** Up-point to down-point to caught to grin teleport the arms. Squash hides some of it.
- **The down pose has a wider stance.** On each point-down his legs widen a little (different drawing). It reads
  roughly as weight going into the point, but it is not drawn motion.
- **Flap is 3 mouth shapes on a static face**: no jaw or cheek movement, eyes stay still while talking. It is
  anime-style flap, not lip sync, and it reads right at phone size.
- **Mummy talks behind her hand for line 3** (as briefed). It reads as amused, but viewers see her voice with no mouth.
- **Background softness at 1.9x.** The room is upscaled about 2.2x in the Mummy shot. The characters stay sharp, so
  it passes as depth of field, but a closer drawing of the doorway would be cleaner.
- **Body moves as one piece** (no head-lead, arms-follow). Same limit as v1.

## Checks run

- `hyperframes check`: 0 errors. Warnings left: TikTok/Shorts title safe zones (Instagram passes), and the camera
  layer "escaping" its parent (intentional zoom).
- Every frame reviewed in contact sheets (every 2nd frame, 528 frames). Full-res checks at each pose swap: feet on
  the same line, head shifts only a few px. ffmpeg freezedetect found no frozen stretch. Mummy only inside the
  doorway; her mouth opens only on line 5, his only on his own voice. Title readable throughout.
- Loudness measured, not listened to.
- Render needs `HYPERFRAMES_BROWSER_PATH=~/.cache/hyperframes/chrome/chrome-headless-shell/mac_arm-152.0.7977.30/chrome-headless-shell-mac-arm64/chrome-headless-shell`:
  the CLI tried to download a newer headless Chrome and timed out.

## Time (about 45 min)

| Step | Time |
|---|---|
| Read brief, v1, words file; waveform check (found the skipped laugh and giggle) | 6 min |
| Registration + mouth-only flap sets (first try put a ghost nose on the patch; redone on the mouth shape) | 14 min |
| Voice leveling + flap states | 5 min |
| Scene rewrite + sound | 8 min |
| Snapshots, 3 fixes (sweat drop, line 5 two-shot, hearts off her face), render, loudness, frame QA | 12 min |
