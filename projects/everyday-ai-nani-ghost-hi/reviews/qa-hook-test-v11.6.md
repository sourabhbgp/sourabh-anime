# QA: hook-test-v11.6.mp4 (independent, 2026-10-28)

Reviewer did not build this. Checked against `hook-test/v11/NOTES.md` (v11.6), `hook-test/SOUND-v11.md`,
`hook-test/v11/cues_v116.py`, `render_v116.py`, the earshot sheet. Evidence: all 573 frames extracted, 2 fps sheet,
per-frame luma diffs of every frame, full-size frames 109, 117, 151, 230, 300, 350 to 397, 500; 2x to 3x crops of
the shadows, the slit hair, the curtain, the wake heads and the phone; 10 to 50 ms band envelopes of the ring 9.2 to
13.6 and of every hit. Scratch frames and crops:
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/v116/`.

## 1. Verdict: PASS (technically), with 2 majors to fix before Sourabh sees it

0 critical, 2 major, 6 minor. No MISMATCH, no continuity break. The J-cut ring works exactly as planned. The weak
spot is the night composites: the flash shadows are darker than the unlit room (they read as a black figure laid on
the door, not as a shadow), and the slit hair reads as pale scratches.

## 2. Issues

| # | time | sev | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 3.60 to 4.05 (flash 1), 5.00 to 5.45 (flash 2); `c109.png`, `c151.png`, `f117c.png` | major | composite (shadow reads pasted) | The shadow is darker than the room was before the lightning. Luma inside the SH1 body: 16.8 at frame 105 (no flash), 6.4 at frame 109 (flash), 5.1 to 5.5 through the decay (113, 116), while the lit door next to it is 35 to 55. Same for SH2 (17.9 before, 6.9 in flash). A shadow cast by the flash can only take the flash's light away, so it can never go below the unflashed room. Cause: `render_v116.py` 189 to 190, `FLASH = _fl * (1 - 0.85 * SHADOW)` (0.88 for SH2), then the blend `f + (lit - f) * lvl` pulls the shadow BELOW the plate on every frame where `lvl > 0`, so through the whole decay a near-black body sits on a dimming door. The outline is clean (soft 2 px edge, hinges show through, no halo), so it is the density, not the edge, that makes it read as a black figure. | Make the shadow a hole in the flash, not a darkening: in the shadow region use the unflashed night plate as the lit value, `lit = plate + (flash_lit - plate) * (1 - k * SHADOW)` with k about 0.9, so at most it returns to the room's level (about 16 to 18 luma, maybe 2 to 3 below for contact darkness). It then only shows while the flash is up and fades with it. Check frames 109, 113, 117, 151, 155 for shadow luma >= plate luma minus 3. |
| 2 | 6.8 to 11.3 (SH4 hair in the slit); `hair.png` (frames 300 and 230, 3x) | major | composite (hair reads painted) | The moved strands read as pale, glossy squiggles floating in the black gap (lit highlights, luma well above the slit's black), with no darker mass above them and their tops cut off straight. At phone size, and after the 9.4 punch-in to 1.15x, they look like scratches or light cracks rather than hair. They also sit at hip/knee height, which nobody will parse as a head. | Keep only the strand outlines' DARK value, or grade the strands down to just above the gap black (about +8 to +12 luma, not the current highlights), add a soft dark mass above them fading into the gap so they hang from something, and feather the cut tops over 15 to 20 px. Check frame 300 at 2x: they should read as hair in shadow, barely there. |
| 3 | 2.25 to 3.45 (curtain); `curt.png`, `curt2.png` | minor | motion (pops) | The curtain is three held drawings swapped on hard frames (2.25, 2.45, 2.65, 2.95, 3.2, 3.45): CB1 to CB2 moves the hem about 600 px in one frame, and each CB2 swap lifts the whole frame's mean luma 28 to 33 in one frame (CB2 curtain p99 225, brighter than the moonlit floor patch at 190). Composite edges are clean (no halo, no seam at x 700). It reads as stop-motion pops, against the fluid-inbetweens rule. | Cross-dissolve each swap over 3 to 4 frames, and grade CB2/CB3 down so the frame mean rises at most 2 luma (curtain p99 about 190, matching the floor light). |
| 4 | 4.07, 5.47, 6.63 (frames 123, 165, 200) | minor | light step | `after_dark` begins as a hard step: mean luma 26.6 to 21.2 in one frame (x0.78) at the end of each flash pattern, then climbs back over 0.5 s. With the grain the room visibly "dips" a beat after each flash. | Ease the onset: start `after_dark` 3 frames earlier, overlapping the flash tail, ramping 1.0 to 0.78 over those frames. |
| 5 | 11.3 to 12.9 (YA, YB, YC, Y1); `heads.png`, `wake.png` | minor | face composites (jumps) | No seams found at 2x (neck, collar, pillow, hair edge all clean; shirt, quilt, phone identical). But the head pose and hair mass change at every state: YA flat, YB turned 3/4 to picture-left with much bigger hair, YC chin up with eyes rolled half up, Y1 back frontal. Four head poses in 1.05 s read as a jump-cut series rather than one face waking. YC's half-rolled eyes (0.25 s) read a little "possessed". | Acceptable as is for a startle; if redrawn, keep YB's head angle and hair silhouette close to YA (only brows and eyes scrunch), and give YC eyes half open looking at camera or toward the phone, not rolled up. |
| 6 | 11.3 to 13.15 (phone glow); `phone.png` | minor | phone glow | The lit screen is a flat, uniform pale blue slab (mean 163, max 246) with no UI, and the "glow on the pillow" is barely visible. In Y2 his fingertips on the screen take no light. It reads more like a white sticker than a phone ringing. The off-switch at 13.17 is a single-frame hard off. | Add a faint incoming-call layout (dark gradient, a small avatar circle and a green/red pair, not readable) or at least a top-to-bottom gradient; lift the pillow glow around the phone to about +8 luma within 60 px; tint the fingertips slightly over the screen; fade the screen off over 3 frames. |
| 7 | 1.4 | minor | motion | D0 to D1: the door goes from shut to ajar in one frame under the creak. It is Sourabh's one-drawing rule, so it is allowed, but a 2 to 3 frame dissolve would read as the door easing open rather than a pop. | Optional 3-frame dissolve D0 to D1 starting on the creak onset. |
| 8 | 12.9 (Y1 to Y2) | minor | continuity (hair) | Hair volume drops from the big messy YA to Y1 hair to the flatter Y2 to Y4 hair. Same person, the cut hides most of it; noted only. | None needed now; match hair mass if the wake set is redrawn. |

No issues: frame 0 carries the preview (D0); no black or frozen frames; Latin text only, no em-dash, no private data;
PV text inside the safe zones (rows end at x 845, top at y 490); `check_framing.py` ok; the phone stays in the same
spot on the pillow YA to Y2; no part-warps (frame diffs over 4.7 occur only at the flashes, the curtain swaps, the pan,
the bell punch-in and the wake cuts).

## 3. Picture and sound events (no dialogue)

| time | sound | on screen | verdict |
|---|---|---|---|
| 1.4 | creak, onset 1.40 | D1, door ajar | MATCH (0 frames) |
| 2.1 to 3.45 | the gust | curtain CB1/CB2/CB3 | MATCH |
| 3.6 | thunder 1, rise 3.62 to 3.65 | flash 1 + SH1 shadow (frame 109) | MATCH (1 frame) |
| 5.0 | thunder 2, rise 5.01 to 5.06 | flash 2 + SH2 claw (frame 151) | MATCH (1 frame) |
| 6.3 | no thunder | empty flash (frame 190) | MATCH (by design) |
| 6.8 | none | hair strands appear in the slit | OK |
| 7.3 to 8.4 | quiet (room tone RMS -59 dBFS, not digital silence) | creep to the gap | OK |
| 8.43 | bangle clink | gap (off screen, by design) | OK |
| 9.4 | ring 1 bursts in, onset 9.40 | punch-in 1.15x + jolt (frame 283) | MATCH (0 frames) |
| 10.0 | ring 2 (muffled, roomy) | gap | MATCH |
| 11.2 to 11.3 | ring 3 starts muffled 0.1 s before the cut | D1 | MATCH |
| 11.3 | ring 3 opens to dry on the cut | YA asleep, screen lit | MATCH (see 4) |
| 11.8 | ring 4 | YB squeeze | MATCH |
| 12.1, 12.35 | buzz in the ring gap (12.4 to 12.85) | YC jolt, Y1 open | MATCH |
| 13.0 | ring 5 | Y2 reach | MATCH |
| 13.15 | ring stops (1 to 3 kHz 45.8 to 29.8 to 18 dB over 100 ms) | screen off at 13.17 (frame 396), fingers on the phone | MATCH (1 frame) |
| 13.6 | cooker through the wall | Y2 | OK |
| 15.3 / 15.9 | none | PV, push onto red Nani row | OK |
| 17.3 to 19.1 | morning bed | Y4 frown, 1.8 s | OK |

## 4. The J-cut ring (asked)

One continuous ring, no restart, no gap, no level jump at the cut. Cadence is steady: pairs at 9.4/10.0, 11.2/11.8,
13.0 (1.8 s period). Ring 3 begins at 11.20 in the dream and runs straight through the cut. At 20 ms resolution:
broadband 11.28 -15.3 dB, 11.30 -13.6 dB (+1.7 dB, inside the ring's own ring-up, which keeps rising to -10 by 11.40);
the 4.5 to 10 kHz band jumps about +12 dB exactly at 11.30, which is the low-pass opening: the muffled-to-dry change
lands on the cut. No click or phase step heard in the envelope. The dream's muffled part of ring 3 is only 0.1 s,
which is fine: rings 1 and 2 already set the muffled, roomy sound.

## 5. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 19.100 s (NOTES: 19.1).
- blackdetect (0.2 s, pix_th 0.10): none. freezedetect (0.003, 1.5 s): none.
- flicker_scan: 2 flash frames (3.6, 5.0) = designed lightning. dropout_scan: 8 suspects (108 to 111, 150 to 153) =
  the flash strobes, designed.
- ebur128: -14.0 LUFS, true peak -1.5 dBFS, LRA 17.9.
- silencedetect (-45 dB, 1 s): 7.29 to 8.43, the designed quiet before the clink; room tone is there (RMS -58.8,
  peak -47.7 dBFS), not digital silence.
- check_framing.py: ok.
- Luma: night 21 to 33 (flashes 66 / 72), morning 106 to 109, PV 78 to 105 with the push.
- Earshot (`out/hook-test-v11.6-earshot.png`): quiet open, gust, two thunder hits, the drop at 7.3, the clink alone,
  the bell as the loudest moment, the ring through the cut, the cooker, a calm morning bed to the end.

## 6. What is good (do not break)

- The J-cut: the ring opening to dry exactly on 11.30 with no level jump; the stop at 13.15 one frame from the screen
  going dark.
- The night is truly one drawing: no room wobble, the camera path is smooth, the bell punch-in lands on 9.40.
- The shadow outlines themselves (soft edge, hinges showing through, the claw crossing onto the wall) are good; only
  their density is wrong.
- The wake composites have no seams; phone, quilt and shirt hold still across YA to Y2.
- The PV screen: clean, readable, inside the safe zones.
