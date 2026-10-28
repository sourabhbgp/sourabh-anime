# QA: out/s5-v2.mp4 (hook + S2 + S3/S4 v2 + S5 v2), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. Scope: S5 v2 in full (46.00 to 64.79), the S4 to S5 join at 46.00, and a
check that the S4 v2 part is clean. The audio (`out/s5-audio-v7.wav` in `upto-s5-audio-v7.wav`) is approved, so only
its sync to the picture is judged here. I extracted every frame from f1335 to the end (scratchpad
`qa5v2/f/NNNN.jpg`, where the number is the render frame). Evidence is frame diffs, crops at 2x, mouth strips, source
composites rebuilt from `render_s5v2.py`'s own masks, and 33 ms speech-band envelopes. All scratchpad paths below sit
under `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/qa5v2/`.

## 1. Verdict: FAIL

**3 critical, 2 major, 6 minor.** No MISMATCH. The redo works as a design. The dark room and the frozen Beta come
first, then the slow horror steps, the diya glow sliding in under the door with the feet, the hard music stop and the
silence, and the door opening gradually over the creak (the main fix from v1, and it landed). The cold half-face in the
gap comes next, then sleepy Mummy at about a 1.3 push with a clean flap, and his relief with a clean flap. The false
scare builds and releases. But three render bugs in the door composites break frames at the two moments that matter
most: the reveal and the door closing. A ghost of the old lit phone also floats on the floor through every door shot.

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 50.3 to 64.8 (f1508 onward; every door shot) | **critical** | continuity / composite leak | The N5h, N5i and N5j region masks carry the **old lit phone** from those panels onto the floor. A blue-rimmed rounded corner of a phone, with a blue haze, floats on the floor just left of Beta's head. It is visible at normal brightness on f1630 and f1780 and fades with the glow after the door shuts (f1930). It means a second, lit phone in a scene where his phone is face down and dark on his chest. Evidence: `a4.png` (f1630, f1780, f1930 crops), `comp_h.png` (N5g against the N5g+N5h composite in source px), `a3.jpg` (mask_N5h shows the tail at the strip's lower right). In source norm px the leak is about x 1040 to 1146, y 1600 to 1690. | Cut the leak out of all three masks: zero the mask below the strip (in norm px, keep y < about 1600 for M_H; for M_I and M_J keep the door opening and the warm floor wedge only) and/or zero x > 1030 under y 1590. Then rebuild `comp_h.png` and check that nothing outside the strip, the gap and the wedge changes against N5g. |
| 2 | 56.77 to 57.13 (f1703 to f1712, the lean / reveal) | **critical** | broken frames / door | On f1704 the warm, ungraded N5j **pops in** over the cold N5i in one frame: the jamb lights, the figure brightens and the cold grade is lost. For f1704 to f1711 a **hard straight vertical edge cuts Mummy's face and body in half**: the left of it is N5j, the right is a flat dark block (N5i's leaf slid sideways), and no leaf edge is drawn. On f1712 the real N5j leaf, its lit edge, the handle and her hand on the edge all **snap in** on one frame. The reveal plays as a curtain wipe across her face. Evidence: `lean.jpg` (f1702 to f1717), `a5.jpg` panel 4 (f1708). | Do not run `wipe()` here: N5i's leaf and N5j's leaf are different drawings, so sliding one leaf cannot become the other. Instead: (a) cross-dissolve N5i to N5j's door region over the lean (10 to 12 frames, eased; both are registered at 0 px), and (b) ramp the cold N5I grade out over the same frames, not on one frame. If the leaf must be seen to move, draw 1 or 2 in-between leaf positions. Step through the result frame by frame: no half-face on any frame. |
| 3 | 62.99 to 63.20 (f1890 to f1896, the close) | **critical** | broken frames / door continuity | The closing wipe runs backwards. `door_plate` calls `wipe(A["N5h"], M_H, A["N5j"], M_J, GAP_XJ, GAP_X0, u)`, so the **target** is N5j, which is open. On f1890 to f1894 a flat dark block slides left across Mummy's face, with no leaf edge. On **f1895 the door is fully open again with Mummy in it**, for one frame. On f1896 it snaps shut, with the strip and feet already lit under it. Meanwhile the under-door glow strip with feet shows *while* she is still in the gap (f1890 to f1894): two light sources for one person. Evidence: `close.jpg` (f1887 to f1902; f1895 is row 2, first tile). | Swap the arguments: from N5j/M_J to N5h/M_H (the leaf settles on the shut door). Better still, close it the way #2 opens it: dissolve N5j's region to the shut N5g/N5h over 5 or 6 frames ending on the thud frame (f1896), with the glow strip fading up only as the gap disappears. Check every frame f1888 to f1898. |
| 4 | 50.3 to 54.6 and 63.2 to 64.8 (glow states) | **major** | composite seam | Inside DOOR_BOX, partial values of M_H (N5h differs from N5g by 8 to 20 levels: N5h's floor is lit by the old phone) lift the floor into a lighter haze. It stops at the box's right edge (norm x about 1128) as a soft vertical line. Measured: the composite raises the floor 10 to 16 levels across x 1000 to 1110 on row 1600, then 0 past x 1150. This is visible on f1630 (`a4.png` top, right of the feet) and plainly in `a2.jpg` (gamma lifted). | Threshold M_H harder (for example `(d - 20) / 10`) so only the glow and the feet carry over, or build the glow layer as N5h minus N5g (additive light), masked to the strip, instead of swapping pixels. The floor outside the glow must stay N5g's. |
| 5 | 46.00 to 56.77 (every N5g-based frame) | **major** | framing / safe zone | Beta's frozen face, the scene's fear, sits inside Instagram's bottom caption zone (y > 1500; his eyes are at about y 1560 to 1600) and partly under the right rail (x > 940). The glow strip and feet are at the zone's top edge (y about 1490 to 1510). `safe.jpg` (f1381, f1600 with the UI boxes drawn). The same framing was in v1 (N5a) and was not flagged then. | The plate is cropped at its bottom, so the camera cannot move down. Options: pad N5g at the bottom (extend the blanket and bed) and frame about 150 px lower; or accept it, because the door is the subject. On a phone his face will be under the caption text for about 10 s. Sourabh's call. Flag it on the safe-zone sheet. |
| 6 | 54.57 to 56.77 (N5i) | minor | door continuity | As the gap opens a hand's width, the door handle stays exactly where it is on the shut door (`creak.jpg`, `a5.jpg` panels 2 and 3). The leaf's edge moves about 55 px, but the handle on the same leaf does not. | Include the handle in the travelling leaf (shift it with the edge, eased), or take the handle from N5i's own drawing. |
| 7 | 46.00 to 46.92 | minor | acting | Beta is already frozen, wide-eyed and gripping the blanket before the first step is heard (46.92). There is nothing yet to fear. His expression also reads as stern (brows down hard, small frown) more than scared. | Accept, or open on 0.6 to 0.9 s of a neutral N5g variant (eyes open, hands loose) and swap to the frozen drawing on step 1 or 2. |
| 8 | 46.00 to 50.27 | minor | everything moves | About 4.3 s with only a 1.00 to about 1.04 push. The steps and the far dog carry it, and it is a designed dread hold, but the picture is near still until the glow arrives. | Start the glow's first faint flicker on step 3 (49.07) instead of 50.27, or accept. |
| 9 | 55.72 to 56.77 | minor | taste / false scare | The N5i face reads as "a woman with a bindi" within a few frames. The cold grade helps, but the ambiguity is short. The ART-MAP caveat holds. | Grade N5i's face 15 to 25% darker outside the flame glow, or hold the eyes and bindi in shadow until the lean. |
| 10 | 57.13 to 62.99 | minor | flicker on a hard region | `fl` (plus or minus 5% per frame, random) scales the whole M_J region: face, door frame and floor wedge. The region edge pumps against the steady room. flicker_scan found no flash frames, but a bright phone may show it. | Apply the flicker only to the flame's near falloff (as in `_near`), not to the whole region. |
| 11 | 60.92 to 62.99 (N5k2) | minor | framing / read | A close shot, head and shoulders filling the width; the background shows at the top only. Eyes closed through "Haan, Mummy" can read as pretending to sleep rather than relief. | Accept (his relief beat). Optional: a 1.05 push-out so more pillow and room show. |

Not issues (so they are not "fixed"):
- **Beta is never lit by a phone in any frame.** In N5g his phone is face down and dark on his chest, and in N5k2 it
  is face down under his right hand. Only the floor ghost (#1) breaks this. His figure is never touched by the
  composites (the DOOR_BOX feather stops before his head).
- **The door opening over the creak (f1637 to f1672)** grows from shut to a hand's width, eased, starting on the
  creak's first frame (54.57). This was v1's major #3 and it is fixed.
- **Mummy's scale against the door** (head top about 1.6 m on a 2.1 m door) is plausible.
- **The 50 ms -70 dB window at 46.00** is the designed hard cut into night quiet, the same as in v1.

## 3. Lessons from qa-s5-v1, checked

| v1 # | Status in v2 |
|---|---|
| 1 colour-mask blotch on Beta at light-off | Fixed: no colour mask touches him. The new leak is the phone ghost (#1) |
| 2 handle clicks over a still handle | Handle sound removed in the audio (v3); nothing to sync |
| 3 door pops open on the creak | Fixed: a gradual eased opening over 1.15 s |
| 4 door leaf jumps at the reveal | Not fixed, and worse: it is now a 9-frame half-face wipe (#2) |
| 5 Beta never reacts | Fixed by design: frozen in N5g, relief in N5k2 |
| 6 Mummy's flap too small | Fixed: push to about 1.30; the mouth is about 40 px, readable |
| 7 feet pop in | Fixed: the feet slide in over steps 5 and 6 with the glow |
| 9 the door shuts before the thud | The close now ends on the thud (f1896), but it is broken (#3) |

## 4. Say-see (S5)

| Time | Words / event | On screen | Verdict |
|---|---|---|---|
| 46.00 | night flat, low rumble, wind | N5g: dark room, Beta frozen, blanket at his chin, phone dark | MATCH (frozen early, #7) |
| 46.92, 48.17, 49.07 | steps 1 to 3, the far dog | N5g, slow push | MATCH (off screen, still far) |
| 50.47, 50.51 | step 4, the diya clink | the glow starting under the door (from 50.27) | MATCH |
| 51.27, 52.57 | steps 5 and 6 | the glow grows and the feet slide in, landing on step 6 | MATCH |
| 52.79 to 54.57 | the music's hard cut, silence | the glow flickering, creeping push | MATCH |
| 54.57 to 55.72 | the creak | the door eases open a hand's width | MATCH |
| 55.72 to 56.77 | the flame flutter | a cold half-face lit from below in the gap | MATCH (#9) |
| 56.77 to 57.13 | (lean) | broken wipe across her face | broken frames (#2) |
| 57.22 to 59.4 | MUMMY "Phone rakho, so jao." | N5j at about 1.3; flap opens on f1720 (voice onset f1718 to 1719), closes on the dip f1737 | MATCH |
| 59.43 to 60.80 | (pause) "Kal Diwali hai." | closed f1780 to 1792 (voice ends about f1781); opens f1793 on the voice | MATCH |
| 60.92 to 61.9 | BETA breath out | N5k2, eyes closed, mouth closed | MATCH |
| 61.9 to 62.95 | "Haan, Mummy." | N5k2 flap opens f1859 (voice f1857 to 1858), closes f1870 to 1874 on the dip, closed at f1888 | MATCH |
| 63.19 | the door thud | shut on f1896; f1895 shows it open (#3) | broken frames |
| 63.64, 64.24 | steps away | the glow slides off and fades | MATCH |

Mouth shapes at 2x: Mummy's states 0, 1 and 2 are distinct, the closed state is truly closed and there are no box
seams (`qm.png`). Beta's states 0, 1 and 2 are distinct, with real closed lips and no seams (`bm.png`). Neither mouth
moves in silence.

## 5. SFX (S5)

| Cue | Audio | Visual event | Offset |
|---|---|---|---|
| diya clink | 50.51 | glow appearing (50.27 ramp) | ok |
| step 6 (last) | 52.57 | feet land in the strip | 0 |
| music hard cut | 52.79 | no cut (designed held shot) | n/a |
| creak | 54.57 to 55.72 | door opens f1638 to f1672 | +1 frame |
| door thud | 63.19 (peak f1896 to 1897) | door shut f1896 | 0 (but #3) |
| steps away | 63.64, 64.24 | glow leaving | ok |

## 6. Join S4 to S5 (46.00) and S4 v2

- f1379 (C3, cold blue dust under the charpai) cuts hard to f1380 (N5g, cold blue room). Frame diff 45.6 on the cut
  only, with no strip or pop. The colour carries across, and it feels like one reel. OK.
- **S4 v2 is clean:** the picture from 0 to 46.00 is bit-identical to `out/s4-v2.mp4` (PSNR inf on every frame). The
  muxed audio matches `upto-s5-audio-v7.wav` at 0 sample lag; the residual is AAC only (-32.6 dB).

## 7. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 64.786 s, 1943 frames; matches the approved audio's length.
- blackdetect and freezedetect: none. silencedetect (-45 dB, 1 s): none.
- flicker_scan: 0 flash frames. dropout_scan: 10 suspects (f108 to 111, 150 to 153, 298 to 299), all in the passed
  hook, unchanged from before.
- ebur128: -14.6 LUFS integrated, true peak -1.4 dBTP, LRA 19.2 (a partial; acceptable).
- check_framing.py: ok. The N5j push to about 1.32 is above the gate's 1.1, so the gate does not see this render's
  camera (as in v1). Sourabh asked for the 1.3 in the plan.
- Frame diffs over 1.0 in S5: the cut at f1380; f1704 to 1730 (lean and push); f1828 (cut to N5k2); f1890 (cut
  back); f1895 to 1896 (#3). Nothing else jumps.
- Not done: QuickTime playback end to end and listening on a phone (this agent cannot).

## 8. What is good (keep)

- The sound-led dread: slow pitched steps, the bed rising, the hard stop on the last step, then 1.8 s of silence over
  the flickering glow. With the picture holding still on the door, this is the scene's best stretch.
- The glow and feet under the door, sliding in with steps 5 and 6: the "something is there" beat now has motion.
- The gradual door opening on the creak (frames f1637 to f1672).
- Mummy in N5j: sleepy, ordinary, the diya lighting her from below. Her flap at about 1.3 is clean and readable.
- N5k2: continuity with N5g holds (phone face down and dark under his hand, blanket in his hand). The relief face is
  clear and the flap is clean.
- The ending: the glow sliding off with her steps leaves the strip dark, a quiet end.
