# QA: s1-silent-draft-1.mp4 (S1 hook, SILENT version, 18.30 s)

Reviewer: independent QA (reel-qa skill), 2026-10-22. Render: `out/s1-silent-draft-1.mp4`. Inputs:
`STORYBOARD-S1-silent.md` (shot table), `media/sound/s1-silent/SOUND-S1-silent.md` and `stems-v2/`, `ART-MAP.md`,
`video/compositions/s1-silent.html`. First scene: no scene-join check. Accepted by design (not faulted): no spoken
lines, no music, no stickers, the phone shows the "Amma / calling..." screen wherever it is lit (also in shots 3 and 4,
where the storyboard said glow only), the mix at -18.5 LUFS (levelled at the end).

Evidence frames (all 549 frames extracted, `fNNN.jpg` = frame NNN-1, t = (NNN-1)/30):
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/427672b8-731d-4a41-8a39-8ef976a0928d/scratchpad/qa/full/`.
Montages in the same `qa/` folder: `parcel.jpg`, `eyeline.jpg`, `faces2.jpg`, `safe.png`, `phonesize.jpg`, `cuts.png`.

## 1. Verdict: FAIL

1 critical (a prop continuity break), 6 major, 9 minor. Technical checks all pass. The Nani half (shots 5 to 8) is the
strong part; the Mummy half is where the problems are.

## 2. Issues (by time)

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 0.00 to 1.60 (f001) | major | safe zone, frame 0 | Mummy's hair and forehead sit at about y 80 to 230, under Instagram's top bar; her eyes are at about y 260, just clear. Frame 0 is the preview, and her face is half the hook. `qa/safe.png` tile 1 | Shift `f0` down about 120 px in shot 1 (the phone's bottom edge is at about y 1500 now, so also scale the push to start 0.97 and end 1.02, or crop f0 so her head top lands at y 250 or lower and the phone bottom at y 1480 or higher). If both cannot fit, keep her face clear and let the lower phone edge (buttons) go under the caption. |
| 2 | 1.63 to 3.13 (f049 to f094) | major | dead still | Shot 2 is a frozen frame for 1.5 s right after the cut: `freezedetect` flags 1.60 to 3.20, frame difference (YDIF) stays at 0.00 to 0.12 for 46 frames. The 2.60 blink, the ripples and the small phone's ring pulse are too small to see at phone size; the push only starts at 3.10. | Start the push at 1.70 (1.00 to 1.10 over 1.70 to 5.50, same eases), and move `hesitate` to 2.40. Or shorten shot 2 (see Pace). |
| 3 | 1.60 to 3.10 (f052, f061) | major | beat does not read | The `glance` patch looks **down and to picture-right** (toward the bucket and the parcel), not at the phone at lower picture-left. At phone size the beat reads as "she looks up from the water a little", not "she sees who is calling". `qa/faces2.jpg` tile 1, `qa/eyeline.jpg` tile 1 | Redraw `mummy-f-glance` (and its blink) in the next K batch: irises at the picture-LEFT corners of both eyes, looking down-left, head unchanged. Same box, `align_mouths.py cut`. |
| 4 | 1.60 to 7.80 (f060, f200) | major | safe zone | In shots 2 and 3 the phone with its "Amma" screen and glow sits at about y 1500 to 1730 (glow divs `g2` top 1500, `g3` top 1520), under the caption zone; the parcel too. The storyboard limit is y 1480. `qa/safe.png` tiles 2 to 4 | Move `cam-2`/`cam-3` up about 260 px (the sky and the railing tops can leave the top; her head stays below y 250), or re-crop F and F3 higher. Re-check the eyeline faces stay inside y 230 to 1480. |
| 5 | 6.70 to 7.30 (f205 to f220) | major | beat does not read | The `guilt` flick also goes **down and picture-right**, away from the phone at picture-left. Brows pinch and lips press (that part reads), but no viewer sees a look at the phone. `qa/faces2.jpg` tiles 3 to 5 | Redraw `mummy-f3-guilt` in the same K batch: irises in the picture-LEFT corners, a sideways glance toward the phone. |
| 6 | **7.80 (cut 3 to 4, f234 / f235)** | **critical** | continuity (prop) | **Nani's parcel jumps.** In f0, F and F3 it lies in front of the bucket, right of her feet (picture-right). In W1 it lies in front of her feet, centre-left, beside the phone and well left of the bucket, and it is drawn about as wide as the bucket. Same front-facing axis, so the move reads as a jump. `qa/parcel.jpg` | Edit W1 only (reel-art, one inpaint): remove the parcel from the centre-left tiles and draw it in front of the bucket, just beside her LEFT foot (picture-right), smaller (about two thirds of the bucket's width). Alternatively edit f0, F and F3 to match W1, but that is three images. |
| 7 | 9.15 to 13.25 | minor | sound | The ringback measures 0.48 s on, 0.11 s off, 0.48 s on (sheet says 0.4, 0.2, 0.4): the gap is short, the two rings almost merge. | In `s1_silent_v2_mix.py` set the tone bursts to 0.40 s with a 0.20 s gap. |
| 8 | 11.60 to 14.70 | minor | image quality | Shot 6 is a 2.07x enlargement of `m2-tilt` (window 521 wide to 1080): a touch softer than every other shot. Acceptable on a phone. | Accept, or use `tilt-4x.png` at its native scale if that window exists there. |
| 9 | 13.35 to 14.70 | minor | expression | `hope` already carries a faint smile (storyboard: no smile), and `still` reads soft, almost content. The drop at the peak is small on the face; the silence on the sound carries most of it. | Optional in the next L batch: `hope` lips parted, no smile; `still` mouth slightly down at the corners, eyes lower. |
| 10 | 14.75 to 15.2 | minor | SFX | The jute creak (foley onset about 14.93) plays "as she lowers the phone", but the phone is already in her lap at the cut; nothing moves. | Move the creak onto the cut (14.70 to 14.75), where the change of angle motivates a settle, and keep it 3 dB lower. Or drop it. |
| 11 | 16.35 | minor | SFX | The slow clay press (onset 16.35) has no visible press: the thumb is pressed in already and does not move (only the push moves). | Accept (it reads as the press continuing), or start the press 0.1 s before the cut so it carries over the cut. |
| 12 | 16.45 to 18.20 (f520) | major | text | "2025" is about 44 px on 1080, which is about 16 px on a phone: white on the sunlit beige earth, it barely reads in its 1.25 s. It is the reel's only time marker. `qa/phonesize.jpg` right | About 96 px, Baloo 2 800, white, a darker shadow (0 3px 12px rgba(0,0,0,.65)) or a soft dark pill behind it; keep it at y about 300 (clear of the top bar) and the same timing. |
| 13 | 1.60 to 9.30 | minor | text | "Amma" on the small phone in shots 2 to 4 is unreadable at phone size; only the glow reads. Frame 0 already establishes it, so it works. | Accept. |
| 14 | 6.80 to 6.95 (f205) | minor | patch crossfade | Mid-crossfade the two eyelid lines overlap (a faint double eyelid). 0.25 s, by design. | Accept, or shorten the crossfade to 0.15 s for eye-direction changes. |
| 15 | 0.00 to 1.60 | minor | expression | Frame 0's face reads calm, almost serene, more than "tired and busy". | Accept (the hook reads through the phone). |
| 16 | 5.80 | minor | direction | F3 is meant "from her left, over the bucket", but it is the same front angle as F, one step closer: the cut 2 to 3 is a cut-in on the axis. It works as "back to the work", but the angle change the storyboard wanted is not there. | Accept. |
| 17 | 11.60 to 18.30 | minor | safe zone | Nani's right knee (shot 6) and her left palm (shot 8) reach into the right-side button zone (x > 940, y 900 to 1500). Nothing important. | Accept. |

## 3a. Beat table (silent scene: one row per storyboard beat, read at phone size)

| Time | Beat | On screen | Reads at phone size? |
|---|---|---|---|
| 0.00 to 1.60 | The call: "Amma calling", her eyes on her diyas | f0, phone large, "Amma / calling..." pinned and pulsing | YES (Amma is big and clear). Her head is under the top bar (issue 1) |
| 1.60 | Glance at the phone | `glance` patch from the cut | NO: eyes go picture-right, away from the phone (issue 3); then 1.5 s frozen (issue 2) |
| 3.10 to 5.50 | Hesitation, the push in | `hesitate`: lips parted, brows up; push to 1.10 | YES, the clearest Mummy beat: torn and tired |
| 3.50 to 4.20 | The almost-answer (hand rubbed on the dupatta) | `wipe` hand patch | WEAK: the fingers curl slightly; at phone size almost nobody sees it. The cloth-rub sound does most of it |
| 5.80 to 7.80 | Back to work, a flicker of guilt | F3, both hands in the water; `guilt` 6.70 to 7.30 | HALF: back to work reads; the guilt look goes the wrong way (issue 5) |
| 7.80 to 9.30 | Small and alone, phone lit beside her | W1 through the balcony door | YES (but the parcel jumps, issue 6) |
| 9.30 to 11.60 | Nani's hope, the ringback | M2 wide, `hope`, pull-back, neem leaf | YES: eyes up and bright, the courtyard grows around her |
| 11.60 to 13.20 | The last ring | M2 medium, `hope` | YES |
| 13.20 to 14.70 | The ring stops, 1.5 s silence on her face (the peak) | click at 13.20, `still` from 13.35, blink 14.2 | YES, mostly through the sound; the face change is gentle (issue 9). The hold is not dead: drift, blink, birds |
| 14.70 to 16.30 | The small accepting smile | P4, phone in her clay hands | YES, clearly |
| 16.30 to 18.30 | Her thumb in the clay, "2025" | P5 insert, push | Thumb YES; "2025" barely (issue 12) |

Visual events: every 1.5 to 3 s except 1.63 to 3.13 (frozen). Speaker-on-screen and lip flap: not applicable (no
lines).

## 3b. SFX (measured on `stems-v2`, onsets at -45 dB)

| Cue | Sheet | Measured | Visual event | Offset |
|---|---|---|---|---|
| buzz 1 to 6 | 0.00, 1.65, 3.30, 4.95, 6.60, 8.25 | 0.00, 1.67, 3.32, 4.97, 6.62, 8.27 | ring pulse at 0.00, 1.65, 3.30, 4.95, 6.60, 8.25 | under 1 frame |
| cloth rub | 3.50 to 4.20 | foley 3.53 on | `wipe` patch 3.50 to 4.20 | 1 frame |
| hands into water | 5.85 | in the foley run from 3.53 | ripples from 5.85, cut 5.80 | ok |
| ringback 1 | 9.15 | 9.15 to 9.63, 9.75 to 10.23 | J-cut 0.15 s before the Nani wide | ok (pattern, issue 7) |
| ringback 2 | 12.15 | 12.15 to 12.63, 12.75 to 13.20 | Nani medium, phone at ear | ok |
| call-dead click | 13.20 | 13.20 (earpiece silent from 13.25) | `still` 13.35 | ok |
| jute creak | 14.75 | about 14.93 | none (issue 10) | no cause |
| clay press | 16.35 | 16.35 | thumb already pressed (issue 11) | static |
| hard stop | 18.30 | 18.30 | end | ok |

The ear-side switch works: every cut switches the sound with the picture (buzz on stone on Mummy's side, thin
earpiece on Nani's), the courtyard arrives by an equal-power crossfade centred on 9.30, and the peak (13.25 to 14.70)
is bed only, never digital silence.

## 3c. Scripted results

| Check | Result |
|---|---|
| ffprobe | 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 18.300 s (storyboard 18.30) PASS |
| blackdetect | none PASS |
| freezedetect | 1.60 to 3.20 (1.6 s), shot 2: FAIL (issue 2) |
| flicker_scan | 549 frames, 0 flash frames PASS |
| dropout_scan | 549 frames, 0 suspect frames PASS |
| ebur128 | -18.5 LUFS integrated (deliberate, not faulted), true peak -1.6 dBTP PASS, LRA 8.6 LU |
| silencedetect (-45 dB, 1 s) | none: the bed stays under every pause PASS |
| check_framing.py | ok, all camera scales at or under 1.1 PASS |
| safe_zone_sheet | FAIL: Mummy's head in the top bar at frame 0 (issue 1), the phone under the caption in shots 2 and 3 (issue 4) |
| cuts | 7 cuts at 1.60, 5.80, 7.80, 9.30, 11.60, 14.70, 16.30, exactly on the storyboard; every frame from 6 before to 12 after checked: clean hard cuts, no uncovered strip, no double exposure, overlays on the right shots |
| hands (full size) | Mummy: one thin gold bangle per wrist in every shot, two hands, fingers right. Nani: grey clay on both hands in M2, P4 and P5, red glass bangles, five fingers each; P5 right thumb on the correct side for a back-of-hand view from the front. PASS |
| background stability | no part-warps; patches stay inside their boxes PASS |
| continuity | dupatta over the same shoulder in all four Mummy panels, bangles, phone lit in every Mummy shot, basin cloth in M2 and P4, keypad phone with the band in M2, P4 and P5: PASS. Parcel position: FAIL (issue 6) |
| em-dash, Devanagari, private data | none PASS |

## Pace (honest read)

- **Nothing feels rushed.** Draft 1's problem (Nani speaking a second after the ring) is gone: the ring, the stop and
  the 1.5 s silence breathe.
- **One dead moment: 1.6 to 3.1.** Right after the cut to F nothing moves and the glance does not read, so it feels
  like the video stalled. This is the moment a viewer swipes.
- **The Mummy half is a little long for what the face shows.** Shots 2, 3 and 4 (7.7 s) say "she does not answer"
  three times, and two of its three face beats (glance, guilt) do not read. With the eyes fixed it carries; without
  them it drags. Suggested: shot 2 from 4.2 to about 3.2 s (glance 1.6, hesitate 2.3, wipe 2.6 to 3.2, push from
  1.7), scene about 17.3 s. Keep shots 3 and 4.
- **The Nani half (9.3 to 18.3) is right**: hope, last ring, silence, smile, thumb, each held long enough to feel and
  none too long. Do not trim it.

## 4. What is genuinely good (do not break it)

- Frame 0: "Amma / calling..." is big, clear and pulsing; the question is asked in one picture.
- The cross-cut sound: buzz on stone versus thin earpiece ringback, the J-cut at 9.15, the click at 13.20 and the
  bed-only silence after it. The peak works mostly because of this.
- The hesitation patch (3.10) with the push: the best Mummy moment.
- Nani's wide with the pull-back and the leaf; the cut-in on the axis for the last ring; the P4 smile; the P5 thumb.
- Clean hard cuts exactly on the storyboard, all eased moves, no warps, no flashes or dropouts, all continuity of
  bangles, clay, cloth, phones and dupatta held.
