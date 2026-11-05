# Scene 4 v6 and Scene 5 build notes, draft E1 (make_hf_e1.py, video-e1/)

Build: `build/make_e1_states.py` (patches, into `build/e1-states/`), then `build/make_hf_e1.py --wav audio-s4-s5/mix-S4S5v6.wav`. Shot log `build/e1-shots.json`. Plates `build/up-e1/` = `board/chatgpt/s4-final` padded to 941x1672, Real-ESRGAN animevideov3 x2.
`render/e1-pic.mp4` 1890 frames, 63.00 s. `render/s1-s5-E1a.mp4` = the previous, close framing. `render/s1-s5-E1.mp4` = first 1497 frames of C17 + e1-pic, 3387 frames, 112.90 s, audio mix-film-E1-final.wav, crf 14, -16.7 LUFS, peak -2.4.
n45 files, Scenes 1 and 2, and the mix are untouched. Scene 5 is D4's list shifted (+2.70): same frames as D4 to within encoding, sampled every 40 frames.

## Decisions (mine, within the plan)
- Backgrounds of the medium and peak sets are pixel-identical after the upscale (diff 0.0 outside head and hand), so one plate plus patches: the room cannot move.
- MED is one shot under the inserts: z = 1.00 at 2.40, 1.05 at 21.40, linear, anchor (0.10, 0.44): tray, lamp and room whole throughout (his framing note, replaces the 1.25 in the brief). Inserts fade out over it, so it keeps moving. Shot 13 stays on the same clock (1.07 to 1.08).
- Face changes: M to M4 and M6 to M8 happen under the inserts. M4 to M5 is a 6 frame crossfade (features within 4 px). M5 to M6 and M8 to M9 are landmark morphs (D3's method), 7 and 5 steps on twos, 14 and 10 frames, centred on the cut.
- Hands: no released frame exists, so release goes back to the open hand. Open before each press. Fades 3 frames ending on the click, 3 frames starting on the release.
- Clicks: press full at frames 300 and 369 (t 10.00, 12.30), releases start 312 and 392 (t 10.40, 13.07). 13.05 is frame 391.5, so the second release is 0.02 s after the sound. Mix unchanged.
- Peak: P-word is the single geometry: bindi, nose, ears, jaw, tear, neck never change. Other states are eyes and brows only, in two soft shapes, shifted so eye corners land on P-word (measured: peak -5/-6, strain +7/+5, stop +3/+1, smile -3/-4 native px). This is stronger than registering whole frames: their noses sat up to 18 px apart.
- Push: one exponential zoom, no keys, 1.00 at 32.00 to 1.15 at 45.70, anchor (0.45, 0.55), set per frame (his framing note, replaces 1.75). Head from 30 % to about 34 % of height. He said about 1.2; 1.2 would put the head at 36 %, over his third, so 1.15. Rail, lamp and room stay.
- Mouths in shot 14 are all from the sheet (cells affine-registered to P-word by SIFT, residual 1.4 px at 2x), one soft ellipse, closed always on underneath. The smile mouth is P-smile's own, in the same ellipse, faded over 20 frames. P-strain's and P-word's drawn mouths are not used.
- Bursts: Be ee, be ee, bai aa, bai aa; stutter press/ee; loud be aa; ta aa through its end. Sobs get a 3 frame press, the breath in a small ee.
- Blinks: two, frames 991 and 1126. Strain to word is a 3 frame fade under the second blink, in the take's empty gap. Longer fades washed the brows out grey (they are 10 px apart); same reason stop is 4 frames and smile's eyes 10 (mouth 20).
- Shot 11 states are lower-face patches only; the take's `ee` in the old states file is not used, frames were set from the take's loudness (bursts at 714 to 725 and 751 to 765).
- Shot 11: push only 1.00 to 1.02, anchored toward the door. The plate cannot pull back further without new art; head 28 to 29 %.
- Shot 13 to 14: fully down in 10 frames, swap at full black (frame 960 mean 0.0), up in 10. Never two faces. Shot 14 to 15: dip to 90 %, 45.25 to 46.25, swap at the low point; both still moving. Shorter than 'slow' might mean: the smile is at full strength from 44.77, so this gives it 0.48 s before the dark starts. Earlier dip left 0.23 s.
- Opening rise 0.95 to 0 over 1.0 s (D4 was 0.4). Dissolves: 14 frames (0.47 s) between layouts, 18 for bowl to glass.
- Shot 7: tilt 352 px, sine out, done by 15.95, then a slow push of 1.2 % around the plug. Crop 720 wide.
- Per frame sets sit 0.0005 s before their frame. Without this, times rounded up and a frame repeated in the tilt. make_hf_n45's peak has the same bug; not touched.

## Local repairs (nothing redrawn)
- M5: ghost of the open hand left of the pressing hand, blanket cloned from just left of it. M6 takes the same patch.
- Button registered: hand and button of M5 carried +8 px, M6 +30 px, by a static baked falloff (the art map's jump). Nothing animates; the forearm above stays.
- M9: smeared left edge of the fist. M-medium's blanket outside, a drawn outline on the edge.
- S13b warped onto S13a (features only), so the swallow's fades do not double.
- Mouth and eye patches get a per channel gain to the plate's skin at their edge.

## Plan or brief not fully honoured
- Second release 1 frame late against 13.05 (above).
- Faces in the M chain are not the same head: M5 to M6 reads as a small head turn, and M8 to M9 as her face tightening. Both morphs carry 14 and 10 frames with slight softness mid-way.
- Hand changes show two hands for 2 frames each (298, 299, 313, 314, 367, 368, 393, 394). Frame 367 and 393 are the clearest. A longer fade would be worse.
- The hand6 patch carries the blanket's dimple and folds with it, so they change with the hand over those 3 frames. Reads as the blanket giving under the press; not separated from the hand.
- Lip strips of shots 11 and 14 cover every talking frame, but at reduced size, not the 2x the QA skill asks for.

## Weak spots to look at
- The feet shot: a to b is a small change at phone size.
- I12 is one drawing for 1.8 s: push only, the hand does not move.
- I3b's steel looks more rendered than the cel frames, I3a's tray has a raised rim (art map).
- Bowl alone on screen about 0.7 s, inside the 1.2 s slot.
- Word: take 5.0 to 5.5 s and 7.0 to 7.5 s (about -45 dB) stay closed by choice. If he hears voice there, the mouth is still.
- Blink eyes come from a sheet cell whose lids sit a little off; 6 frames, gap only.
- Shot 15 mean luma 38 of 255: dim but readable on the sheet; check on a phone.
- Upscaled plates, `build/up-e1/`, `build/e1-states/`, `video-e1/assets`: heavy media, keep out of git.

## Checks run
Lint 0 errors (one too-large warning, known). ffprobe 3387 frames, 112.90 s. Join 1490 to 1505: dip down and rise, no jump. Freeze: one 1.73 s at film 7.67 to 9.40, in Scene 1 (not this build). Black: only the 0.3 s before Scene 5. No repeated frame in Scene 4 except the last, on black. Strips: every talking frame of shots 11 and 14 (mouth states land on the planned frames; patch edges looked at 2x on 1072 to 1074 and the eye patches on 1129 to 1136: no seam), the joins at 9.40, 11.60, 19.00, 32.00, 45.70 and the insert dissolves. Independent QA not run.

## Final framing pass
Brows wash for 1 to 2 frames at each eye state change (2627, 2763, 2831 in the joined file): a fade between brows 10 px apart. Press frames and join re-checked on the first close-framed render only; the last render changed eye fades only. Previous close version: `render/s1-s5-E1a.mp4`. It was overwritten in place once, before the temp-name note could take effect; the final swap used a temp name.
