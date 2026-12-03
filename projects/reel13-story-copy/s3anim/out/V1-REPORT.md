# Scene 3 step 2, v1: lead builder's phase-2 report (2026-12-02)

## Renders
- `s3anim/out/s3-step2-v1.mp4`: Scene 3 retimed, 24.5 s, 735 frames, 1080x1920, 30 fps, audio
  `media/half1/S3-mix.wav`. All seven shots drawn (02, 03 Agent A; 04, 05, 07 Agent B; 01, 06 Agent C).
- `media/half1/HALF1-v1.mp4`: Scene 1 v5 (28.0) + day-two transition re-rendered into Scene 2 v2's first frame (1.0)
  + Scene 2 v2 (26.5) + Scene 3 v1 (24.5) = 80.0 s, picture only, ONE audio track `media/half1/HALF1-mix.wav`.
  Built by `media/half1/join_half1.py s3-step2-v1 HALF1-v1`.

## What I changed
- **Re-timed to the 24.5 s cut** (originals kept as `shots/0N/seq-ref.json`). Lines moved as blocks by the measured
  phrase onsets on the new voice stem (-38 dB; old to new: L1 -1.89, L2 -1.69, L3 -1.52, L4 -3.65, L5 -4.35, Maa
  "Thank you, beta" -14.39). Note: `timing-s3.json` lists "ab theek se dikhta nahi" at 11.90; the stem starts it at
  11.72 (same length as the old phrase), so the mouths follow the stem.
  - 01: unchanged, cut at 3.7 (her head turn 3.37 / 3.6 lands just before the dissolve).
  - 02: turn compressed into 3.7-4.7 (same 7-frame holds), line from 4.94; the blink is dropped (no gap left).
  - 03: shame eye-close 9.85-10.35 with the face change to 03b inside the closed eyes (10.08); the pallu fingers
    tighten inside that close and release on "Meri" (10.55). The first pallu fidget and the blink between L4 and L5
    are dropped (gaps of 0.37 and 0.30 s).
  - 05 (Agent B had re-timed it): the mouth block moved 0.1 s earlier so "Tha-" leads the word onset (17.90).
  - 06: the reach compressed: mid1 19.05, mid2 19.20 (bangles 19.30), touch 19.33, cheek 19.47, so the palm is on
    his cheek before "Thank you" (19.54); thumb stroke 20.65, his eyes close 20.85 to 21.08, closed to the cut.
  - 04 and 07: Agent B's re-timed seq as delivered.
- **Motion design:** `motionfx` on every shot (rain, far rain and sliding drops on the night glass, a faint shimmer
  on the glass, dust motes in the bulb light in 04 and 06, handheld micro drift on 03, 04 (3 px) and 05, 06 (2 px)).
  Our own layers: the stove flame's light breathing on her and the wall in 01 (drops to 90% on the turn-down 2.0-2.6),
  the small flame in 07, steam rising off the pan in 01 and 07, and the bulb's warm pool breathing slowly (about 2%,
  0.2-0.4 Hz) in every shot. No bulb flicker: I measured the reference and its bulb is steady (frame-to-frame steps
  under 0.3 of 255); a fast flicker would read as a fault. No flame is visible in 02-06, so no flame flicker on faces
  there.
- The day-two transition script imports Scene 1's old `build.rain()`, which the v5 motion pass removed; the join
  script supplies the old rain code (unchanged) so the approved transition renders as before. `s1anim/` untouched.

## How I checked
Every frame dumped; frame-to-frame change profile (spikes only at the cuts and the 02 turn drawings); per-frame mouth
sheets for every line with the voice marked per frame (`refsheets/lip-0N.jpg`); action sheets for 01 (knob, flame,
door), 05 (hands on the bundle), 06 (hand to cheek), 07 (silhouette, door); the overview `refsheets/v1-all.jpg`.

## Passed
- Every mouth on its own line and closed in the silences (02, 03a, 03b, 04a, 04b, 05, 06); no mouth moves on another
  speaker's line; no ghost lines or boxes seen.
- Tears only in 04: they fill 13.2-14.5 on the sad 04a face under "Koi baat nahi, Mummy", 04b wet; 05 and 06 dry;
  no red under his eyes (NOTE-NORED). Maa's eyes cloudy, never on his.
- Face changes inside closed eyes: 03a to 03b (10.08), 04a to 04b (15.2).
- Hands: knob (01), his grip and her palms dropping away (05), the reach and the palm on his cheek with bangles and
  the burn mark (06). No boil: rooms and bodies hold outside the moving parts.

## Open issues
| # | Shot | Time | Issue | Note |
|---|---|---|---|---|
| 1 | 06 | 19.05-19.47 | The reach is fast (0.42 s; the reference takes about 1.5 s) because the retimed line starts 0.5 s after the cut. | Fix by starting the reach inside 05's tail (overlap) or giving 06 0.4 s more in the mix. |
| 2 | 07 | 21.57-22.3 | The boy's silhouette is a solid black shape over half the frame; the reference's boy is dim but readable. | Agent B: lift it to show shirt and backpack in rim light, or make it smaller. |
| 3 | 02 | 4.94-6.64 | Maa's mouth reads small at phone size (two clear opens on "beta" and "tiffin"; "slight" and "ee" are thin). No blink left after the retime. | Agent A: a slightly bigger "slight". |
| 4 | 05 | 18.13-18.99 | "Mummy" is mostly thin and closed shapes (correct for the m's, but small at phone size). The bundle's weight dip is not drawn. | Optional. |
| 5 | 03 | 6.75-13.1 | Only one pallu fidget and one eye-close left; the 6.3 s close is mostly lip sync. | Fine for the faster cut; optional. |
| 6 | 01 | 2.23-2.83 | The door's latch bar becomes a handle when it opens (dark, small). | Agent C's note. |
| 7 | 04 | 15.2 | The cheeks and brows jump from 04a to 04b inside the closed eyes; the brow lift is small. | Agent B's note; reads as the eyes settling. |
| 8 | 07 | 22.73 | The door leaf's wood texture changes once as it swings. | Agent B's note. |

## First half join (HALF1-v1)
2400 frames, 80.000 s video and 80.000 s audio (the mix). Joins checked frame by frame: Scene 1's fade to black, the
empty classroom rising and dissolving into Scene 2 v2's lid shot with no step (the transition is re-rendered into v2's
real first frame), Scene 2's white held to 55.5, then the hard cut to Scene 3's kitchen. The first join attempt with
ffmpeg's concat demuxer added one frame (2401), so `join_half1.py` now uses the concat filter, which gives exactly 2400.
