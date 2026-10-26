# QA: hook-test-v9.2.mp4 (2026-10-27, re-QA after Sourabh's two changes)

Independent QA (reel-qa skill). Render `out/hook-test-v9.2.mp4` (10.567 s, 317 frames), clock `cues.json` (every cue
+1.0 s vs v9.1). All 317 frames dumped. Frames 0 to 36 looked at 1x and 6x gain, every frame of K8 to P4 (f148 to f211)
at 1.5x and at 2.5x around the seam, the rush/hit full size, the rewind and the card; audio envelope at 10 ms on every
strike, the peek and the hit. Frame sheets: `reviews/qa-v9.2-frames/`. Earlier: `qa-hook-test-v9.1.md`.

## 1. Verdict: FAIL on the same held item as v9.1 (0 critical, 1 major continuity item held for Sourabh, 1 major for his call, 3 minor)

Both of Sourabh's changes are built correctly. The new layout has no seam you can see, the jamb lines up, and nothing
is doubled. The one blocker is unchanged from v9.1: the K8 -> P1 hand change. The P panels are now at 70%, so that hand is
even smaller next to K8's fist. The new 1 s opening is near black and still, and that needs his decision (item B).

## 2. Issues

| # | timecode | severity | what | fix | blocks? |
|---|---|---|---|---|---|
| A | 5.03 s (f150 -> f151) | major, continuity (held from v9.1) | K8 fist (2 thick bangles, sleeve) hard-cuts to P1's hand, now about 0.35x the fist's size at 70%, with a bare forearm and 3 to 4 thin bangles. Frame: `f150-170-seam-jamb-2.5x.png`. | Same as v9.1: match the hand and bangles, or Sourabh accepts it as a cut to a new drawing (write it into the Exceptions). | Yes, unless he accepts |
| B | 0.00 to 1.00 s (f0 to f29) | major (his request; his call) | The empty room is near black: mean luma 10.8, 99th percentile 22. blackdetect reads 0 to 1.0 s as black. Frame 0, the feed preview, is a black-looking frame (the room shows only at 6x gain). It is also **still**: phase correlation of the corners f0 vs f10, f20 and f29 finds a 0 px shift, so the "slow push" does not show. A dark, frozen first second on a phone that autoplays is the main scroll-past risk. She is correctly absent: the doorway is empty at 6x gain on every frame f0 to f29. Frames: `f0-31-opening-6x-gain.png`, `f0-33-opening-1x.png`. | Make the push real (for example 3% over 1 s, which gives about 30 px of corner travel) and lift the empty room to about luma 16 to 18, still dark but readable on a phone. Or start strike 1 at about 0.5 s. Show Sourabh frame 0 on a phone before it ships. | No for QA; his call |
| C | 5.03 to 7.03 s | minor | Safe zone: with P on the frame bottom, her bangles and wrist sit at about y 1650 to 1800, under Instagram's bottom 420 px. The fingers on the jamb (y 1000 to 1500) and the eye (y about 950) are clear. | None needed (the bangles are not story-critical), or raise P about 120 px. | No |
| D | 4.17 to 7.37 s | minor (held) | The eye halo is unchanged ("not glowing" rule). | As before. | His call |
| E | 2.83 to 3.40 s | minor (held) | The J room residue is unchanged. | As before. | No |

## 3. What was asked, checked

- **0 to 1.2 s:** f0 to f29 are the empty room, with no trace of her at 6x gain. f30 (1.000 s) is strike 1, lit, with her in the
  doorway: her first appearance. Thunder 1 rises at 1.02 s with the crack at 1.07 to 1.08 (the flash is at 1.000):
  +1 to +2 frames, within the 2-frame rule. Strike 2 at f41 (1.367), crack 1.40 to 1.43. Strike 3 at f62 (2.067), crack
  2.09 to 2.12. All match v9.1 +1.0 s.
- **K8 -> P4 (f148 to f211):** every change is a hard cut, and no frame is doubled. The jamb's left edge is continuous from the K room
  above through the 90 px seam into each P panel (x about 66 at every row), with no kink at the seam, including on the lit
  frames f159 and f161. The seam is not visible at 1x or 2.5x: no horizontal line, no brightness step, and the room above stays the
  clean K room. P's own bed edge and candle sit below the seam and read as the same room. P3 is on the flash f159, with the dip
  f160 and the aftershock f161; the peek thunder starts at 5.30 to 5.35 s (0 to +1 frame).
- **Rush and hit:** the rush runs f211 to f214 and the last frame is f215 (7.167 s). The eye is centred (x about 540, y about 920) through every
  rush frame, with no sideways drift. Hit onset 7.16 s is on f215. It is cut dead at 7.37 (f221 black).
- **Rewind** f251 to f280 (8.37 to 9.37): back through the peek, grab and strikes, clean. **Card** "3 din pehle..." f281 to f316,
  1.2 s, Latin, no em-dash.

## 4. Sound margins (`measure_hook.py`)

"Beta" -14.7, hit -6.3: **+8.4 over "Beta"** (rule 8, passes by 0.4 dB). Loudest thunder -13.1: **hit +6.8** (rule 6, passes
by 0.8). Peek thunder -21.7, laughs -11.0 / -18.1 / -24.6, gap before the hit -45.2 full band. ebur128 -15.0 LUFS, LRA
12.2, true peak -1.4 dBTP. The margins are 0.3 to 0.4 dB tighter than v9.1. Any later lift of the thunder or "Beta" breaks rule 8
first.

## 5. Scripted results

ffprobe 1080x1920, 30 fps, H.264, AAC 48 kHz, 10.567 s, 317 frames (= cues). blackdetect: 0 to 1.00 (item B), 1.67 to
2.07, 2.40 to 3.43, 7.37 to 8.37, 9.37 to 10.53 (designed). freezedetect: none (the grain hides the still opening; see B).
flicker_scan: 2.067 (strike 3, designed). dropout_scan: f30 to f32, f41 to f44, f66 (strikes), f160 (P3 flash dip), f216
(rush shake): all designed. silencedetect: none.

## 6. Good (keep)

- The 70% P layout gives her about half the frame with the room around her. It is less of a "face wall" and reads more as a person in a room.
- The jamb holds through the whole grab and peek, with hard cuts only. The lightning peek and the centred rush/hit are unchanged in quality.
