# S3 and S4 sound (2026-10-29)

No dialogue, no music. Files: `media/sfx/s34/` (see its `SOURCES.md`). Levels: dBFS, 100 ms RMS (peak where said),
against the reel's normal speech at about -18. Times are local to each scene; the builder moves them to the real frames.

## S3: his room, afternoon, Choti Diwali (about 3.0 s; art S3a phone dark, S3b phone lit)

Mode: light, ordinary. He is on the chair at the window, hanging lights, earbuds in, eyes shut, nodding.

| Layer | File | Level | Notes |
|---|---|---|---|
| Colony through the window | `s3_colony_afternoon.wav` | -38 | birds, light wind in leaves. Window glass with the window open a crack: lowpass 7 kHz, the room's short reverb, panned toward the window (right). A different recording from S2's morning bed, so afternoon sounds like a later hour |
| Far kids | `s3_kids_far.wav` | -46 | voices only as texture, no words readable; right, behind the colony |
| Earbud leak | `s3_earbud_leak.wav` | -52 (barely there) | the tinny hi-hats and top of his song from the earbuds, panned with him (right of centre), dry. It tells us why he will not hear the phone. Must stay under the colony bed; mute it if a phone speaker makes it read as our soundtrack |
| Far cracker | `s3_cracker_far.wav` | peak -32 | one bang, far, right |
| Phone buzz | `../hook-v11/ring/vibrate_pulse.wav` | -38, lowpass 2.5 kHz (through the blanket) | left (the bed), on the S3b frame |

**What lands where:**
- 0.0 (S3a, on the cut from S2): colony, kids and the leak in at once (2-frame crossfade from S2's room).
- about 0.6: the far cracker, before the phone (a normal Diwali afternoon first).
- **S3b frame (phone lights): one soft buzz pulse**, 0.55 s, nothing else changes. He does not react, and the sound
  does not either: no ring, no sting, no ducking. The only cue is that the buzz is the same phone as the hook.
- After the buzz: the colony and the leak run on unchanged to the cut.

## S4: Nani's village courtyard at dusk, nobody (about 3.5 s; art C1 cold diya, C2 diya lit, C3 the empty space under the charpai)

Mode: still, slightly wrong. It must sound like a **new place** from the first frame: the cut changes every layer.

| Layer | File | Level | Notes |
|---|---|---|---|
| Crickets, far | `s4_crickets_far.wav` | -36 | the village at dusk; stereo-ish wide (pan the mono copy slightly both sides with a short delay) |
| One cricket, close | `s4_cricket_close.wav` | -42 | near the step, left; reel six's courtyard cricket |
| Neem breeze | `s4_neem_breeze.wav` | -40, ebbing | the leaves over the courtyard (the leaf shadow on the wall in C3) |
| Far dog | `s4_dog_far.wav` | peak -40, lowpass 2.5 kHz, long reverb (far across the village) | one bark |
| Wick catch | `s4_wick_catch_alt.wav` | peak -30, dry, close, centre (the diya), lowpass 6 kHz so it is a soft "fff", not a match | the one event |

**What lands where:**
- **Cut S3 to S4:** hard, on the picture cut: colony, kids, leak all out (2 frames), crickets, cricket and breeze in at
  full on the same frame. No pre-lap, no shared layer: the room tone changes from his room to open air.
- C1 (cold diya), about 0.4 s in: the far dog, once, then nothing new.
- **C2 (the diya lit): the wick catch starts 1 frame before the lit frame** (the flame catching is what lights it),
  peak on the lit frame. Nothing else on it, no swell, no sting. The breeze does not change: the flame lit itself in
  still air, which is the wrong part.
- **C3 (the empty space under the charpai): the hollow quiet.** On the cut to C3, the close cricket stops dead and the
  breeze fades out over 0.3 s; the far crickets drop 6 dB and get darker (lowpass 4 kHz). What is left is a thin,
  far, open-air hush: the courtyard sounds emptier the moment we see what is missing.
- S4's end: whatever comes next (S5) changes on its own cut.

## Checks

- With the picture off, S3 and S4 must be told apart in one second (indoor town afternoon vs open village dusk).
- On a phone speaker: the buzz in S3 is just audible; the leak is not mistaken for a soundtrack; the wick catch is heard
  as a small flame, not a match strike; the C3 drop is felt.
- Nothing in S3 or S4 is louder than the hook's thunders; no stingers, no music.
