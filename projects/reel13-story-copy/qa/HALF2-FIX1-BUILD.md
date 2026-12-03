# Second half fix round 1: Part BUILD (lead, 2026-12-02)

Outputs: `s456anim/out/s456-step2-v2.mp4` (48.5 s, 1455 frames, audio `media/half2/HALF2-mix.wav`) and
`media/full/FULL-v3.mp4` (= `media/half1/HALF1-v3.mp4` 81.0 s + the above, one audio track `media/full/FULL-mix.wav`,
129.5 s). Still of the last frame with the CTA buttons: `s456anim/out/FIX1-last-frame.png` (full) and
`s456anim/out/FIX1-last-frame-phone.png` (360 px wide).

## Fixed (BUILD items of qa/HALF2-V1-VISUAL.md and qa/HALF2-V1-TECH.md)

| Item | Fix | Checked |
|---|---|---|
| VISUAL #3 / TECH #3 double heads 62 to 63 | `s456anim/fit63.py` registers the deep wide on the two-shot at 44.7: each head matched on its own, the zoom from their spacing, centred between them (the two drawings space the pair the same once matched: spacing ratio 1.00). Residual: boy 1 px, bully 9 px (output px). 63 starts on that framing (zoom 2.50) and dissolves in over 6 frames (was 24, unregistered) inside the pull back. | strip `out/chk-v2-6363.jpg`: one boy, one bully through the dissolve; the legs and desks below are drawn differently in the two plates and overlap for about 4 frames (soft, under the faces). |
| TECH #5 soft start of the dolly | 63's plate is upscaled to 2880 wide (Real-ESRGAN x4, `HDW` in build.py): at the 2.5 zoom the 1080 frame is a 0.98x sample, sharp. | frames 44.7-45.5 at 100%. |
| VISUAL #4 sit-back in three steps, box sliding | `s456anim/lock43.py`: the box in ib2 (24 px left) and the B3 drawings (47 px left) moved back to the press position (the press drawing's own box pasted, nothing warped), his hands and forearm kept in front of it (their own pixels), the strip it left filled with his shirt (mirrored) and the press drawing's desk (seamless clone). DRAW's new in-between `43-ib0` (torso half risen). Timing: press 12.3, ib0 12.9, ib1 13.0, ib2 13.133, B3 13.3 (hard swaps, no blend: a 2-frame blend showed a soft double face, removed). | frame steps 4.3 / 4.1 / 5.0 grey levels (were three spikes); strip `out/chk-v2-43sit.jpg`: the box never moves. |
| TECH #4 music rests (crying line and the others) | `sound/half2/build_half2.py`: five held-chord bridges as `build_half1.py` (a held copy of the chord before each rest, 3 dB under it, in under the decay, out under the next chord): 5.0-5.95 (hesitation hole), 16.75-17.95 ("Lagta hai aaj"), 20.7-22.4 (into the kitchen, out under the new phrase), 30.35-31.2 (before line 1), 38.9-40.05 (the line 3 gap before "phir bhi aap"). Logged in `media/half2/cues.json` (`held_chord_bridges`). | the whole reel's music, 1 s windows vs its running level (10 s median): worst dip 4.5 dB (at 6.4, the planned hesitation lowering); before 8.9 dB at 39.5 and four spots over 6 dB. Entry at 22.2 now +8 dB in 0.1 s (a chord attack; was +19 dB from under the burner). |
| TECH #8 lips part in silence (40.03) | a real in-breath of the same take session (`s6l3-v3b` file 0.02-0.25) at 39.98, at line 3's gain, the same close dry chain, not counted as speech. | voice stem 39.98-40.25: -26.8 dB (was silent, -80). |
| TECH #11 ignition on a flame already lit | the burner now plays the steady flame (file 2.6, after its ignition) low from the cut, turned up on 22.0 with her hand (a 0.25 s +10 dB swell = the gas turn-up). No valve, no igniter tick. | stems around 22.0. |
| VISUAL #7 last image not landing | the pull back settles at 47.0 (was 47.9); the last wide holds 1.5 s with the fan turning (`mfx.Fan` fitted on the new 02b ceiling, `_hubcut` on its bell and housing), dust and window light alive, the music tail over it. | 12-frame fan sheet `out/chk-fan63.jpg`: blades meet the housing at every angle, pass behind the rod; no floating blade. |
| CTA (Sourabh, new) | Share / Comment / Follow text buttons in the reel eight ENDING4 style (pills 520 x 110, radius 55, SF Pro Bold 58, Share and Comment white 92 % with #1f1f1f text, Follow #d6336c with white text, soft drop shadow), stacked and centred at y 403-777 over the back wall: clear of the pair (heads at about 860), the fan, Instagram's top 250 px and its right-side buttons. ALL THREE fade in TOGETHER, one ease over 0.7 s (46.35-47.05) as the pull back settles; no pop, slide, scale or bounce; held to the last frame. No voice, no narrator, no icons. | strip `out/chk-v2-end.jpg` (every frame 46.2-48.5). |
| VISUAL #9 white strobe at the join | the first half ramps to the white over its last 10 frames (was 4) and the white is (226, 224, 218), luma about 225 (was 248); build.py's white-in uses the same white. | join frames, see below. |
| VISUAL #1 61 too wide (DRAW's call: digital push-in) | `MOVE["61"] = (1.36, 1.45, 0.47, 0.57, 6)` as DRAW measured: head about 40% of the width, the fan out of frame (also TECH #6). | strips `out/chk-v2-61mummy.jpg`, `out/chk-v2-61itni.jpg`: wet eyes and the tear line read at phone size, no red; "Mu" open, "itni" open on the loud part. |
| TECH #12 second-generation encode | build.py crf 15 tune animation (was 18); the join crf 14 tune animation (was 18). | |
| TECH #13 loudness | the join measures the mix and applies one linear gain to -14 LUFS, true peak kept at or under -1.0 dBTP. | see below. |
| TECH #2 full reel on HALF1-v3 | FULL-v2 and FULL-v3 both use `HALF1-v3.mp4` (81.0 s) and the FULL-mix built on its mix; confirmed. | |

## Checked frame by frame (v2)
- Frame-to-frame scan (`check.py diff`): spikes only at the white-in, the dissolves (41/42, 42/43, 43/44, 44/51, 53/61,
  61/62, the 6-frame 62/63) and the camera pull back (smooth, ends 47.0). 42 lid lift now four even steps (DRAW's iM);
  43 sit-back 4-5 grey levels; 53 flip even steps (DRAW's in-betweens).
- Strips: 42 lift (bare forearms), 43 sit-back, 53 flip (clock reads 4:40), 61 "Mummy" and "itni", 62/63 dissolve,
  the ending with the CTA (every frame).

## Open / for the next QA
- 62/63 dissolve: the two plates draw the legs and the near desks differently, so for about 4 frames the lower half
  shows both (the faces are single). A hard cut inside the move would remove it but Sourabh prefers soft transitions.
- 43: the ib2 and B3 drawings have a mirrored shirt patch where the box used to be (no placket line there); not
  visible at phone size.
- The CTA has no sound accent (Sourabh's correction: one gentle fade together).
- Sourabh's ear: the five music bridges (measured only).

## Part 2 v3: Sourabh's notes 1 and 2 (`qa/PART2-SOURABH-NOTES.md`)
Output: `s456anim/out/s456-step2-v3.mp4` = `media/view/PART2-v3.mp4` (48.5 s, 1455 frames, `HALF2-mix.wav` unchanged).
Only the changed ranges were rendered (`build.py --from/--to`): `out/v3p-43.mp4` 10.3-15.4 and `out/v3p-end.mp4`
38.8-48.5 (from v2's keyframe before 61 ended), stream copied into v2's untouched stretches by `s456anim/splice.py`.
Every join frame is identical to its source (max diff 0), decode clean, audio and video 48.500 s.

| Note | Fix | Checked |
|---|---|---|
| 1: the bully's hand through his box (0:14) | Codex in-place edits (`work-lead/raw/n1-ib2-a`, `n1-B3-c`) put his hands on the desk BESIDE the box; `n1fix43.py` takes only his arm zone from them, pastes the press drawing's own box at its locked place, his own hand pixels on top only where they are. New `43-ib2-lock2`, `43-B3-lock2`, `43-B3half-lock2`, `43-B3closed-lock2` (blinks = their eyes on the new B3). Every 41 drawing checked: forearms rest behind the box, no overlap. | strip of every frame 12.8-13.8 at the box: box never moves, no hand crosses it. |
| 2: no S6-02 wide, pull back from the crying close | 62 and 63 dropped; 61 runs to 48.5. From 42.60 one eased zoom out (4.6 s, log-scale, about one fixed point) over `out/ENDWIDE.png` (endpull's outpaint, the close 1:1 inside it); the live 61 drawing is pasted into its rectangle every frame (soft edge), its 61 light fading into the wide's over the first second; a slow wet blink at 44.10 and 47.70 (`endblink61.py`: the blink eyes on his last pose); dust in the sun on the held wide 47.2-48.5. | strip every 4th frame 42.4-47.6 (`out/chk-v3-pull.jpg`): no cut, no jump, no seam (45.0 at full size `out/chk-v3-45.png`). |
| CTA pills | the boy is now mid-frame, so the stack moved up into the ceiling band: pills 440 x 82, gap 12, SF Pro Bold 44, y 236-506 (under Instagram's top bar, above his hair at y 512, left of the bully's head). Same single 0.7 s fade together at 46.35, held. | every frame 46.2-47.3 (`out/chk-v3-pills.jpg`); last frame `out/FIX1-last-frame.png` and `-phone.png`. |

Open: the wide's fan does not turn (visible still 45.0-46.4, then under the pills).

## Full reel v4
`media/full/FULL-v4.mp4` = `media/view/FULL-v4.mp4`: `HALF1-v4.mp4` (= `media/view/PART1-v4.mp4`, 81.0 s) +
`s456-step2-v3.mp4`, one audio track `media/full/FULL-mix.wav` (HALF1-v4's audio is the same mix as v3's: lag 0, corr
0.999 against HALF1-mix.wav; FULL-mix's first 81 s are HALF1-mix bit for bit, the rest continues the music at 81.0).
129.5 s, 3885 frames. Join luma per frame 80.5-81.7: 28 ... 27, 47, 66, 86, 105, 125, 145, 165, 184, 204, 221 (white),
218, 210, ... 104, 98: an even 10-frame ramp, no strobe. Loudness -14.0 LUFS integrated, true peak -0.9 dBTP after AAC
(gain +0.87 dB); momentary 80.6 / 81.0 / 81.4 = -17.2 / -18.0 / -18.7 LUFS (no jump across the join).

## Part 2 v4 and full reel v5 (note 3: the approved end wide ENDWIDE2-B2)
- `s456anim/out/s456-step2-v4b.mp4` = `media/view/PART2-v4.mp4` (v4 without the b had a one-frame edge pop at 42.6 and
  was never shared). Only 38.8-48.5 re-rendered (`out/v4bp-end.mp4`), spliced into v3 by stream copy (join frames
  identical to their sources).
- The end: 61 plays on; 42.60-47.40 one eased log-scale pull on the 2880-wide upscale of ENDWIDE2-B2, the close
  registered on his head (`END_R0`: eye midpoint and face width) and riding the same move, match dissolve 42.75-43.75
  (one face through it; hands and hair a soft double for a few frames); the soft edge grows only as the close
  shrinks. Held wide: fan turning (motionfx Fan, `_hubcut` on the drawn rod/bell, 12-frame sheet: blades meet the
  housing at every angle), dust and window light, a slow blink at 47.70-48.0 (Codex closed-eye edit, eye band only,
  `endblink_ew2.py`). Pills on the back wall y 405-675 (under the fan's sweep, above both heads), one 0.7 s fade
  together from 46.35, held. Per-frame change: smooth bell up to 8.5 at the pull's middle, no spike.
- `media/full/FULL-v5.mp4` = `media/view/FULL-v5.mp4`: `HALF1-v5.mp4` (= `PART1-v5.mp4`, audio identical to v4) +
  part 2 v4b on `FULL-mix.wav`. 129.5 s, 3885 frames. Join: the same even 10-frame ramp (luma 27 -> 221 -> 98);
  momentary 80.6 / 81.0 / 81.4 = -17.2 / -18.0 / -18.7 LUFS. Whole reel -14.0 LUFS, true peak -0.9 dBTP after AAC.
