# QA: out/s5-v3.mp4 (hook + S2 + S3/S4 v2 + S5 v3), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. Scope: S5 v3 in full (46.00 to 65.99, f1380 to f1978), the S4 to S5 join,
every fix from `qa-s5-v2.md`, and Sourabh's notes (no light pop at the reveal, an eased zoom for "Haan, Mummy" with the
face in the safe zones, no white top line, no tear-like streak, the diya-at-threshold beat). The audio
(`upto-s5-audio-v8`) is approved, so only its sync to the picture is judged here. I extracted every frame from f1365
to the end. Evidence is per-frame diffs (whole frame and by region), 2x crops, both mouth strips, 33 ms speech-band
envelopes and `render_s5v3.py` read against the frames. All evidence images are under
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/qa5v3/`
(frames are in `f/NNNN.png`, numbered by render frame).

## 1. Verdict: FAIL

**6 critical, 2 major, 4 minor.** No MISMATCH. Most of Sourabh's notes landed: the scene is one drawing on one camera,
there is no close-up cut, the white top line is gone, the lit-phone ghost and the floor haze from v2 are gone, the
handle now moves with the leaf, and both mouth strips are clean and in sync. But the new techniques add new faults.
The 320/300 px pad is a smeared stretch that slices Beta's ear and shoulder in every frame of the scene. Two
cross-dissolves give two Mummies at once (the reveal and the bend). His relief face snaps back to the frozen face in
one frame. The glow under the door switches off in one frame on the creak. At the thud, the diya and its pool on his
floor vanish in one frame and a glow strip with feet pops on in their place.

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 46.00 to 65.99 (every S5 frame) | **critical** | composite seam (the pad) | `pad()` stretches N5g's last 24 columns and rows into a 320 px right pad and a 300 px bottom pad. In frame, a **hard vertical line at about x 810 cuts through Beta's ear, shoulder and arm**. To its right are smeared horizontal streaks the colour of his skin and the blanket. A hard horizontal line at about y 1650 sits under the blanket, with stretched vertical streaks below it. It is plain at normal brightness on every door shot and worst during "Haan, Mummy", where his face is the subject. Frames: `pad.png` (f1381), `door1.png` (f1590), `his.png` (f1850). | Do not stretch the edge pixels. Extend N5g with drawn content: outpaint the right and bottom with the local model (shoulder, arm, pillow, blanket, bed edge), then rebuild N5g-r's face region on the extended plate. If that cannot be done, drop the pad and frame so the plate edge never enters the frame. That puts his face lower (the v2 #5 trade-off, Sourabh's call). Check by stepping every camera position: no straight edge anywhere on Beta. |
| 2 | 56.70 to 57.07 (f1701 to f1712, the reveal) | **critical** | double exposure | The door-region cross-dissolve N5i to N5j puts **two faces of Mummy on screen at once**: N5i's cold face sits offset from N5j's face, with two diyas, two hands on the leaf and the shut door's handle showing through her body. It is clearest on f1704 to f1708. This is the face-over-face dissolve that the skill bans (reel six). Frames: `ghost_face.png` (f1704, f1706), `rev4.png` (f1703 to f1710). | A dissolve cannot turn one pose into another. Use a dissolve only where the two drawings match pixel for pixel. Options: (a) one drawing for both states: N5j's pose graded cold at first, then the diya-only grade ramped in (the light changes, the figure does not); or (b) draw 1 or 2 in-between lean frames and cut through them on twos; or (c) keep N5i's face hidden by the leaf until a hard cut to N5j on a sound (the flame flutter). Step frame by frame: one face on every frame. |
| 3 | 62.99 to 63.61 (f1890 to f1908, she bends) | **critical** | double exposure | The bend is the same kind of dissolve, N5j (standing) to N5m (crouched). Over about 15 frames **a standing Mummy and a crouching Mummy are both visible**, each half transparent, with two diyas. It happens while the camera pans back from his face, so it reads as a ghost sliding down the gap. Frame: `bend.png` (f1896 to f1906). | Same rule as #2. Hold N5j, then cut on the clink (63.64) to N5m. Or draw 1 or 2 in-between bend poses and play them on twos, ending on the clink. Or start the pan back later so the bend happens on a held door frame with drawn in-betweens. |
| 4 | 63.54 (f1906 to f1907) | **critical** | pop / acting continuity | `frame_at` eases N5g-r's relief face **in** (0.25 s) but drops it at `BACK[1]` with no ease out. In one frame his face snaps from the warm-lit relief face (eyes half closed, warm rim light) to N5g's cold frozen face (eyes wide, brows down). Story-wise he also ends the scene scared again after his relief. Frame: `pop.png` (f1904 to f1909). | Keep the relief face (N5g-r, mouth state 0) through to the end of S5. He has calmed down, and it is the last face the viewer sees. If it must return to N5g, dissolve over at least 8 frames (same pose, so a dissolve is safe here), and grade N5g-r's warm rim light down to the room as the camera leaves. |
| 5 | 54.57 (f1637 to f1638, the creak) | **critical** | light pop / continuity | `her_glow` returns 0 the moment the creak starts. The bright under-door glow with her two feet **switches off in one frame** (strip luma 12.4 to 6.3), and a faint wedge at the latch replaces it. Sourabh asked for no light pop, and the feet that were there vanish. Frame: `glowoff.png` (f1634 to f1641). | Fade the strip glow over the opening (54.57 to 55.72, eased) while N5i's floor wedge fades up. Better still, let the feet shift toward the latch side as the gap opens, so her light moves with her rather than dying. |
| 6 | 64.37 to 64.40 (f1931 to f1932, the thud) | **critical** | continuity / light pop | The diya was set down **on Beta's side of the door** (its warm pool spreads over his floor, f1916 to f1931). As the leaf closes, its bottom edge passes over the diya: the bowl stays visible under a leaf whose bottom floats above the floor (f1926 to f1931). On the thud frame, **the diya and its pool vanish in one frame**. A bright glow strip with feet pops on under the door's centre, and the steady N5n glow sits at the centre, not at the latch where she put the diya. Frames: `close2.png`, `glowstates.png`. | Decide which side the diya is on. If it stays outside (her side), N5m must show it on the far side of the threshold line, with its pool falling beyond the door, and the leaf must close above it. The steady glow after the thud should then come from where it was set (the latch end) and fade in over 3 to 4 frames, not pop. Her moving glow starts at about 0.4 strength and fades in, not at full on the thud frame. If it stays inside (his side), the door cannot close over it: change the drawing. |
| 7 | 57.07 to 63.97 (all N5j and N5m door states) | major | composite seam | The gap column (the state's own pixels from x 735 to edge+12, y 425 to 1505 in norm px) forms a **flat dark rectangle that rises about 20 px above the door lintel**. Its bottom edge stops about 40 px above the threshold, so a band of the shut door's lower rail shows under her. Frames: `gaptop.png`, `gapbot.png` (f1720, gamma lifted). | Clip the gap column to the door opening's real lintel and threshold: measure them on N5g at the latch side (y top about 440, bottom at the floor line), feather 2 px, and check at gamma 3 on f1720 and f1910. |
| 8 | 63.97 to 64.00 (f1919 to f1920, close start) | major | door continuity | When `door_slide` starts, the leaf switches from N5m's drawn leaf (no handle visible, lit edge) to N5g's shut leaf slid open. **The handle pops in**, the panel lines jump, and for some frames two leaf edges show (N5m's lit edge and the new leaf's edge). Frame: `close2.png` (f1919, f1920). | Start the close from a leaf that matches N5m's: slide N5m's own leaf toward the latch and dissolve to N5g's leaf only over the last 3 frames (as the creak does at u > 0.85), or take the handle and panels from one drawing for the whole close. |
| 9 | 46.00 to 49.07 | minor | everything moves | 3 s of near stillness (a 1.00 to 1.03 push) before the first flicker at step 3. The steps carry it, and it is shorter than v2's 4.3 s. | Accept. |
| 10 | 50.5 to 54.6 vs 54.6 on | minor | staging | The feet under the door are centre-right, but she appears at the latch-side gap on the left. | Slide the feet toward the latch over steps 5 and 6, or accept. |
| 11 | 60.62 to 63.54 | minor | lighting | N5g-r's face and hands have a warm orange rim light that N5g (the same moment, the same room) does not have. The diya is about 3 m away behind him. It reads as a different light. | Grade the rim light down by about half in N5g-r's region. |
| 12 | 46.0 to 56.6 (door shots) | minor | under-eye mark | Checked at 3x (`eye.png`, f1590): the dark stroke from his inner eye corner down to the nose reads as the nose line, not a tear. The "drop" is fixed. | None. Look at it once more on a phone. |

## 3. Fixes from qa-s5-v2, checked

| v2 # | Status in v3 |
|---|---|
| 1 old lit phone on the floor | Fixed: no ghost phone on any frame |
| 2 reveal wipe cut her face in half | The wipe is gone, but the dissolve that replaced it is a double exposure (#2) |
| 3 the close ran backwards | Fixed (the close slides toward shut and ends on the thud), but #6 and #8 are new |
| 4 floor haze / seam at the box edge | Fixed: the glow is added light inside the strip, no lifted floor and no vertical haze line |
| 5 his face under the caption zone | Fixed in position (eyes at about y 1250 on door shots, (600, 1100) on his line), but the pad that made it possible is #1 |
| 6 handle did not move with the leaf | Fixed for the opening (f1638 to f1672) |
| 8 dead start | Better (flicker from step 3) |
| 10 flicker over the whole region | Fixed: the flicker is only near the flame |
| 11 close-up N5k2 | Fixed: no cut; an eased push onto his face on the main angle (f1820 to f1838, smooth, peak diff 7.2) |
| Sourabh: white line at the top edge | Fixed: the top rows match the rows below them on every frame checked |
| Sourabh: light pop at the reveal | No brightness pop (the grade ramps over 0.5 s), but see #2. A new light pop at the creak (#5) and at the thud (#6) |

## 4. Say-see (S5)

| Time | Words / event | On screen | Verdict |
|---|---|---|---|
| 46.00 | night, rumble, wind | N5g, Beta frozen, phone dark on his chest | MATCH (pad seam #1) |
| 46.92, 48.17, 49.07 | steps 1 to 3 | slow push; faint flicker under the door from 49.07 | MATCH |
| 50.47 to 52.57 | steps 4 to 6, the clink | the glow grows, the feet slide in and land on step 6 | MATCH |
| 52.79 to 54.57 | music hard stop, silence | the flickering glow, the creeping push | MATCH |
| 54.57 to 55.72 | the creak | the leaf eases open with its handle; the glow pops off (#5) | MATCH (with #5) |
| 55.72 to 56.62 | the flame flutter | her cold face in the gap | MATCH |
| 56.62 to 57.12 | (the lean) | double-exposure dissolve (#2) | broken frames |
| 57.22 to 59.4 | MUMMY "Phone rakho, so jao." | voice onset f1718 to f1719, flap opens f1720; pause closed f1737 to f1738 | MATCH |
| 59.4 to 60.6 | (pause) "Kal Diwali hai." | voice ends about f1782, closed f1780 to f1792; reopens f1793 on the voice (f1793) | MATCH |
| 60.62 to 61.27 | (breath) | the eased push onto his face, relief face eased in, mouth closed | MATCH |
| 61.9 to 62.9 | BETA "Haan, Mummy." | voice onset f1856 to f1857, flap opens f1859; pause closed f1870 to f1874; closes f1888 (voice ends f1887) | MATCH |
| 62.9 to 63.6 | (she bends) | double-exposure dissolve during the pan back (#3); face pop f1907 (#4) | broken frames |
| 63.63 | diya set-down clink (audio onset f1909) | she is crouched with the diya on the floor from about f1906 | MATCH (+0 to 3 frames) |
| 64.37 | the door thud (audio onset f1931) | shut on f1932 | MATCH (+1 frame), but #6 |
| 64.84, 65.44 | steps away | her glow slides off and fades, the steady glow stays | MATCH |

Mouth strips (`mum_strip.png` f1712 to f1799, `be_strip.png` f1850 to f1895): Mummy's states 0, 1 and 2 are distinct,
the closed state is truly closed, there is no box seam, and there is no movement in silence. Beta's states 0, 1 and 2
are the same: distinct, closed lips in the pause and at the end, no seam on the face region. Both are capped at medium,
as planned.

## 5. SFX (S5)

| Cue | Audio | Visual event | Offset |
|---|---|---|---|
| the diya clink (her walk) | 50.51 | the glow is growing (step 4) | ok |
| step 6 | 52.57 | the feet land in the strip | 0 |
| creak | 54.57 to 55.72 | the leaf opens f1638 to f1672 | +1 frame |
| set-down clink | f1909 (63.63) | the diya is on the floor (the end of the dissolve, about f1906 to f1908) | 0 to -3 frames |
| door thud | f1931 (64.37) | shut f1932 | +1 frame |
| steps away | 64.84, 65.44 | her glow leaving | ok |

## 6. Join and the S4 part

- S4 is unchanged: the picture f0 to f1379 matches `out/s5-v2.mp4` exactly (PSNR inf).
- The cut at f1380 (C3 to N5g, cold to cold) is clean, as in v2. From the first S5 frame, the pad seam (#1) is visible.

## 7. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 65.986 s, 1979 frames.
- blackdetect, freezedetect: none. silencedetect (-45 dB, 1 s): none.
- flicker_scan: 0 flash frames. dropout_scan: 10 suspects (f108 to 111, 150 to 153, 298 to 299), all in the passed
  hook, unchanged.
- ebur128: -14.6 LUFS integrated, true peak -1.4 dBTP, LRA 19.1.
- check_framing.py: ok. The gate does not see this render's 1.30 pushes (same as v1 and v2).
- Frame diffs over 1.0: the cut f1380; f1700 to f1725 (reveal and push); f1820 to f1838 (push to his face); f1888 to
  f1907 (pan back); f1932 (the thud pop, #6). The region diff confirms the creak pop at f1638 (#5) and the face pop at
  f1907 (#4).
- Safe zones measured: Mummy's face at about (540, 820), his face at (680, 1250) on door shots and (600, 1100) on his
  line. All are inside the zones.
- Not done: QuickTime playback end to end and listening on a phone (this agent cannot).

## 8. What is good (keep)

- One camera on one drawing: the eased push onto his face for "Haan, Mummy" (f1820 to f1838) is smooth and keeps the
  door with her in it in frame. This is what Sourabh asked for. Keep this move.
- The glow under the door as added light: the faint flicker from step 3, the feet sliding in on steps 5 and 6. No
  haze, no seam.
- The opening on the creak, with the handle moving with the leaf.
- The diya-only grade on Mummy: warm round the flame, falling off, with no brightness pop at the reveal.
- Both lip flaps: clean, in sync to within 1 to 2 frames, closed in the pauses.
- The ending: the steady glow staying under the door while her glow leaves with her steps is a good, quiet last image
  (once #6 makes it continuous).
