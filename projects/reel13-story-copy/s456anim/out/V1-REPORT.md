# Scenes 4 to 6 step 2 v1 and the full reel v1 (lead, 2026-12-02)

- `s456anim/out/s456-step2-v1.mp4`: 48.5 s, 1455 frames, audio `media/half2/HALF2-mix.wav`
  (`build.py s456-step2-v1 --mix`).
- `media/full/FULL-v1.mp4`: 128.5 s, 3855 frames = `media/half1/HALF1-v2.mp4` + the above, one audio track
  `media/full/FULL-mix.wav` (`media/full/join_full.py s456-step2-v1 FULL-v1`). Audio checked against the wav: lag 0.
- No ending (Sourabh): the reel ends on the Scene 6 deep wide with the mix's soft music tail (the last frame is the
  wide, luma 98, no card, no black hold).

## Checked frame by frame (strips in `s456anim/out/chk-*.jpg`, `check.py`)
- Frame-to-frame change: spikes only at the white-in, the dissolves, the lid lift (42), the sit-back (43), the flip
  (53) and the dolly back (63); median step 1.07.
- Mouths on every syllable: 41 bully (open on Chal / aaaj, closed in the 2.42-2.88 gap and by 3.83), 44 boy (closed
  in the 18.60-18.95 gap, closed smile after 21.35), 61 boy lines 1-3 (small breathy mouths, closed between lines,
  lip tremble 36.6-36.8, wet blink and in-breath in the line 3 gap). No ghost lines, no paste boxes.
- Eyes: the gold eye is picture left in 44, 61 and 62 (61 checked at full size frame by frame); 61 wet eyes and tear
  line read at phone size; no red under the eyes in 61 or 62.
- Hands: 41 fingers walk to the lid edge, 44 bite, 53 chimta flip, 61 next bite: five fingers, right hands right.
- Fans 41, 43, 62: 12-frame hub sheets, the blades meet the housing at every angle (fix: `_hubcut` + `cut_hub`).
- Scene 5 window: the plates' drawn rain removed (`dry()`), day three is dry.
- The 80 s join: the first half fades to white over its last 4 frames, full white at 80.0, the classroom fades in
  over 0.35 s (as the reference, ref 96.0-96.3); no one-frame jump.

## Open (weak, not blocking)
1. 41: the lid crack is one hard step at 7.50 (thin gap to 01c's wide gap, hands higher), on the lid sound.
2. 42: the lid lift is 3 drawings; i1 to i2 at 8.63 is a big step (i0 was dropped when images were throttled).
3. 61: the fan stays still (fit fails) while the same room's fan turns in 41, 43, 62.
4. 44: the smile does not grow at the end (drawing dropped under the throttle); the hand swap h0 to h1 is about 10%
   bigger; the chew is subtle.
5. 51: her fingers do not roll with the knob; a faint dark arc on the wall (dark after the grade).
6. 43: the bully's head reads a touch larger in ib1 for 5 frames (inside the fast turn).
7. No new images were needed (Codex off); nothing in imgqueue/ from the lead.

## Full reel v2 on HALF1-v3 (81.0 s)
- `sound/half2/build_half2.py`: H1DUR 81.0 (the music read moves +1.0 s; continuity vs HALF1-music's last second -151.9 dB
  = sample identical), Scene 3 kitchen tail on the fix-2 shapes (S3DUR 25.5, sizzle B 22.1; rebuild error -20 dB as
  before); every voice and SFX time unchanged. `check_half2.py` on 81.0.
- `media/full/FULL-mix.wav` 129.5 s: first 80.8 s bit-identical to the new HALF1-mix; across 81.0 no click (step 0.036
  vs median 0.041), music 0.2 s windows -22.0 / -22.6 dB (no jump), speech per scene -11.2 / -11.23 / -11.3 / -11.17 /
  -11.21 LUFS; full -14.8 LUFS, true peak -1.9.
- `media/full/FULL-v2.mp4` 129.5 s (3885 frames) = HALF1-v3 + s456-step2-v1 + FULL-mix: white flash at 81.0 checked
  frame by frame (luma 40, 87, 134, 182, white 227 at 81.0, fade in), audio lag 0, ends on the wide.
- `s456-step2-v1.mp4` remuxed onto the rebuilt HALF2-mix (picture unchanged).
