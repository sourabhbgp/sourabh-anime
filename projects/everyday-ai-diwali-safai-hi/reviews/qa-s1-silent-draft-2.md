# QA: s1-silent-draft-2.mp4 (S1 hook, SILENT version, 18.30 s)

Reviewer: independent QA (reel-qa skill), 2026-10-22. Render: `out/s1-silent-draft-2.mp4`. Inputs:
`STORYBOARD-S1-silent.md`, `media/sound/s1-silent/SOUND-S1-silent.md`, `ART-MAP.md`, `video/compositions/s1-silent.html`,
the previous report `reviews/qa-s1-silent-draft-1.md`. First scene: no scene-join check. Accepted by design (not
faulted): no lines, no music, no stickers; shots 2 and 3 are one continuous camera on the new `fc` panel (the cut at
5.80 is invisible, only her face changes); the mix at -18.5 LUFS.

What changed since draft 1 (from the composition and the frames): shot 1 panel 40 px lower (mirror-filled sky at the
top), push 1.00 to 1.008; shots 2 and 3 on the new `fc` panel with new `fc-*` face patches, push 1.00 to 1.05 from the
first frame of shot 2, then 1.05 to 1.03; the `wipe` hand patch is gone; W1 re-edited (parcel); "2025" at 96 px with a
heavy shadow. **The audio is bit-identical to draft 1** (same md5 of the audio stream), so every sound issue is
unchanged.

Evidence frames (all 549, `fNNN.jpg` = frame NNN-1, t = (NNN-1)/30):
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/427672b8-731d-4a41-8a39-8ef976a0928d/scratchpad/qa2/full/`.
Montages in the same `qa2/` folder: `faces_a.jpg`, `faces_b.jpg`, `eyes.jpg`, `w1.jpg`, `f001s.jpg`, `f150s.jpg`,
`topleaf.jpg`, `f520s.jpg`, `nani.jpg`, `handsboth.jpg`, `sheet1.jpg` to `sheet3.jpg`.

## 1. Verdict: PASS

0 critical, 1 major, 9 minor. The draft-1 critical (parcel jump) and five of its six majors are fixed. The one new
major comes from a fix: the wipe hand patch was dropped but its cloth-rub sound was not.

## 2. Draft-1 issues: fixed or open

| Draft-1 # | Was | Now |
|---|---|---|
| 1 | major: Mummy's head under the top bar at frame 0 | **Mostly fixed, now minor.** Hairline at about y 230, eyes at about y 290; only the top of the hair and bun (y 115 to 230) is under the bar. The screen ends above y 1480 (the phone's red rim reaches about y 1510). |
| 2 | major: 1.5 s freeze after the 1.60 cut | **Fixed.** freezedetect finds nothing; the push runs from the first frame of shot 2, YDIF 0.36 to 1.26 from frame 51 on. |
| 3 | major: the glance looked picture-right | **Fixed.** `fc-glance` (2.00): irises in the picture-LEFT corners, eyes wide, down toward the phone. Reads clearly at phone size (`eyes.jpg` top). |
| 4 | major: phone and glow under the caption zone in shots 2 and 3 | **Fixed.** On `fc` the lit phone sits at about y 1340 to 1500, the screen above y 1480. The parcel's corner (bottom-right, x 960 to 1080, y 1440 to 1550) is under the caption and button zones: nothing important, see issue 4 below. |
| 5 | major: the guilt flick looked picture-right | **Fixed.** `fc-guilt` (6.70 to 7.30): irises picture-left, brows pinched, lips pressed (`eyes.jpg` bottom). |
| 6 | **critical: parcel jump at 7.80** | **Fixed.** W1's parcel now sits on the tiles just in front of the bucket, picture-right of her feet, about half the bucket's width (`w1.jpg`), matching f0 and `fc`. |
| 7 | minor: ringback 0.48 on, 0.11 off | **Open** (audio unchanged). |
| 8 | minor: shot 6 softness | Open, accept. |
| 9 | minor: `hope` already smiles, `still` reads content | **Open** (same patches, `nani.jpg`). |
| 10 | minor: jute creak at 14.93 with no movement | **Open** (audio unchanged). |
| 11 | minor: clay press on a static thumb | Open, accept. |
| 12 | major: "2025" too small | **Fixed.** About 96 px, heavy dark shadow, reads at phone size (`f520s.jpg`), on screen 16.45 to 18.20. |
| 13 | minor: "Amma" unreadable on the small phone | Open, accept (frame 0 established it; the glow reads). |
| 14 | minor: double eyelid mid-crossfade | Not seen on the new patches (5-frame fades). Closed. |
| 15 | minor: frame 0 face calm | Open, accept. |
| 16 | minor: no F3 angle change | Moot: shots 2 and 3 are now one camera by design. Closed. |
| 17 | minor: Nani's knee and palm in the right button zone | Open, accept. |

## 3. Issues in draft 2 (by time)

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 0.00 to 1.60 (f001, `topleaf.jpg`) | minor | art seam | The 40 px mirror fill at the top shows a seam: at about y 40 the top-left creeper leaves are cut into a mirrored diamond and a tiny floating leaf fragment. Under the Instagram top bar and small, but it is frame 0. | Paint the top 40 px with plain sky (sample the sky colour, a soft vertical gradient) instead of a mirror, or clip the leaf out of `f0-flip-fill.png`. |
| 2 | 0.00 to 7.80 | minor | safe zone | The top of her hair and bun (y about 115 to 230) sits under the top bar in shots 1 to 3. The face is clear. | Accept. |
| 3 | **3.50 to 4.20** | **major** | SFX, no cause | The cloth-rub foley (onset 3.53, about -28 LUFS, close) still plays, but the `wipe` hand patch is gone: her right hand lies still on her knee. A close cloth sound with nothing moving. | Either remove the cloth rub from the foley stem in `s1_silent_v2_mix.py` (simplest; the hesitation face carries the beat), or bring back a hand patch on `fc` (right hand curling into the dupatta 3.50 to 4.20). |
| 4 | 1.60 to 7.80 (f150) | minor | safe zone | On `fc` the parcel is a corner at the bottom-right edge, under the caption and the right button zone. It is a story prop (Beta takes it later), but here it is only set dressing. | Accept; it is clear in f0 and W1. |
| 5 | 1.60 to 1.99, 5.85 to 6.70, 7.45 to 7.80 (f050, f200, f232) | minor | expression | The `fc` base ("busy") face carries a faint smile, almost content. Right after the hesitation (5.85) she returns to a pleased-looking face, which softens the guilt that follows. | Next face batch: base `fc` mouth a flat tired line, corners neutral or slightly down. Or use the guilt patch's mouth for the 5.85 return. |
| 6 | 5.85 | minor | SFX | "Both hands back into the water" splash: in the one-camera version her right hand never leaves her knee; only ripples answer it. | Lower the splash about 4 dB so it reads as her left hand stirring, or accept. |
| 7 | 9.15 to 13.25 | minor | sound | Draft-1 #7 open: ringback 0.48 on, 0.11 off. | 0.40 s bursts, 0.20 s gap. |
| 8 | 13.35 to 14.70 | minor | expression | Draft-1 #9 open: `hope` smiles, `still` reads soft and content; the peak is carried by the sound. | Optional L-batch redo as written in draft 1. |
| 9 | 14.75 to 15.2 | minor | SFX | Draft-1 #10 open: jute creak about 14.93 with nothing moving. | Move it onto the 14.70 cut, 3 dB lower, or drop it. |
| 10 | 7.80 to 9.30 | minor | safe zone | W1's lit phone straddles y 1480 (screen y 1449 to 1503); the glow still reads. | Accept, or move `cam-4` up about 30 px. |

## 4a. Beat table (silent scene, read at phone size)

| Time | Beat | On screen | Reads at phone size? |
|---|---|---|---|
| 0.00 to 1.60 | The call: "Amma calling", her eyes on her diyas | f0, the big lit phone, pulse with each buzz | YES. Face now clear of the top bar |
| 1.60 to 2.00 | Cut in on her, still busy | `fc` base, push starts | YES (moving, no freeze) |
| 2.00 | **Glance toward the phone** | `fc-glance`, eyes wide to picture-left/down | **YES, clearly.** The best fix in this draft |
| 3.10 to 5.85 | **Hesitation** | `fc-hesitate`: lips parted, brows up, eyes on the phone; blink 4.9; push to 1.05 | **YES.** A 2.75 s hold, the strongest Mummy beat |
| 3.50 to 4.20 | The almost-answer | nothing on screen (patch dropped), cloth rub on the sound | NO picture: issue 3 |
| 5.85 | Back to work | face eases back to the busy base | YES, though the base's faint smile softens it (issue 5) |
| 6.70 to 7.30 | **Guilt** | `fc-guilt`: eyes flick picture-left, brows pinched, lips pressed, then a blink | **YES, but small**: an eye flick and brow pinch on a face about 13 % of the frame wide. It reads because the glance taught the viewer where the phone is |
| 7.80 to 9.30 | Small and alone, phone lit | W1, parcel now in place | YES |
| 9.30 to 11.60 | **Nani's hope**, ringback | M2 wide, pull-back, leaf | **YES**: eyes up and bright |
| 11.60 to 13.20 | The last ring | M2 medium | YES |
| 13.20 to 14.70 | **Ring stop**, 1.5 s of silence | click, `still` from 13.35, blink 14.2 | **YES, mostly through the sound**; the face change is gentle (issue 8) |
| 14.70 to 16.30 | **The smile** | P4, eyes down on the phone in her clay hands | **YES, clearly** |
| 16.30 to 18.30 | **The thumb**, "2025" | P5 insert, push | **YES**, both the thumb and now "2025" |

Visual events: every 0.4 to 1.8 s throughout (face patch, blink, ring pulse, ripple, leaf, cut). Speaker on screen and
lip flap: not applicable.

## 4b. SFX (audio identical to draft 1; onsets as measured there)

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| buzz 1 to 6 | 0.00, 1.67, 3.32, 4.97, 6.62, 8.27 | glow and ring pulse at 0.00, 1.65, 3.30, 4.95, 6.60, 8.25 | under 1 frame |
| drips | 1.00, 2.30, 4.60 | ripples at 1.00 (shot 1), 2.55, 4.25 (shot 2) | within 0.3 s, ok |
| cloth rub | 3.53 to 4.20 | **none** | issue 3 |
| hands into water | 5.85 | ripples 5.85 | ok (issue 6) |
| scrub | 6.00 to 9.45 | ripples 6.00 to 7.50, W1 ripples | ok |
| ringback | 9.15, 12.15 | J-cut, Nani with the phone | ok (pattern, issue 7) |
| call-dead click | 13.20 | `still` 13.35 | ok |
| jute creak | about 14.93 | none | issue 9 |
| clay press | 16.35 | thumb already pressed | accept |
| hard stop | 18.30 | end | ok |

## 4c. Scripted results

| Check | Result |
|---|---|
| ffprobe | 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 18.300 s PASS |
| blackdetect | none PASS |
| freezedetect | none PASS (draft 1 failed here) |
| flicker_scan | 549 frames, 0 flash frames PASS |
| dropout_scan | 549 frames, 0 suspect frames PASS |
| ebur128 | -18.5 LUFS (deliberate, not faulted), peak -1.6 dBFS, LRA 8.6 LU PASS |
| silencedetect (-45 dB, 1 s) | none PASS |
| check_framing.py | ok, all camera scales at or under 1.1 PASS |
| safe_zone_sheet (`out/s1-silent-safe-zone-2.png`) | faces and the lit screens clear; hair top, parcel corner and W1 phone edge as noted (minor) |
| cuts | 1.60, 5.80, 7.80, 9.30, 11.60, 14.70, 16.30 on the storyboard; 5.80 is invisible (YDIF 0.02 across it, by design); the rest clean hard cuts, frames 6 before to 12 after checked |
| hands (full size) | `fc`: right hand on the knee (four fingers, thumb hidden behind, plausible), left hand in the bucket, one thin gold bangle per wrist; f0 and W1 the same. Nani unchanged from draft 1. PASS |
| background stability | no part-warps; patches stay in their box PASS |
| continuity | parcel now consistent f0, `fc`, W1 (in front of the bucket, picture-right of her feet); phone lit at picture-left in every Mummy shot; hands, bangles, dupatta consistent PASS |
| em-dash, Devanagari, private data | none PASS |

## Pace (honest read)

- **The stall is gone.** 1.6 to 3.1 now moves: push from the cut, glance at 2.0, blink at 2.6, hesitation at 3.1.
- **The one-camera Mummy block (1.6 to 7.8, 6.2 s on one framing) holds**, because the face changes every 0.6 to
  1.5 s and the glance reads. It is near its limit: the push is only 1.05 now (was 1.10), and the stretch 5.85 to 6.70
  (busy face again) is the softest moment. If anything is trimmed, trim there (guilt at 6.4 instead of 6.7), not the
  hesitation hold.
- **Mummy half 9.3 s, Nani half 9.0 s**: balanced. Nothing rushed; the ring stop and the 1.5 s silence still breathe.
- Shot 1's push (1.00 to 1.008) is effectively static; the ring pulse and the drip carry it for 1.6 s. Fine.

## 5. What is genuinely good (do not break it)

- The new glance and hesitation on `fc`: the clearest Mummy acting in any draft. The viewer now sees her look at the
  phone and choose.
- The invisible 5.80 cut: one camera, only her face changes; it reads as one moment of decision.
- The parcel fix in W1, the readable "2025", the face out of the top bar.
- Everything praised in draft 1 still holds: the cross-cut sound (buzz on stone vs earpiece ringback), the J-cut at
  9.15, the bed-only silence after the click, Nani's pull-back, the P4 smile, the P5 thumb.
