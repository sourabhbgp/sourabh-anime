# Reel 14 Darwaza: hook v6, independent technical QA

Render: `video/hook/hook-v6.mp4` (10.70 s video / 10.71 s audio, 321 frames). Reviewer: fresh QA agent, did not build it.
Method: `reel-qa` + `continuity-check` skills. Every one of the 321 frames dumped at full size; every cut stepped from
6 frames before to 12 after; per-frame difference and phase-correlation scans for pops; mouth crops per frame on both
talking shots; leg count on every H8 frame; stems measured against picture events. Evidence frames:
`reviews/qa-hook-v6-frames/`.

## 1. Verdict: FAIL

1 critical (left/right continuity break at the switch), 6 majors, 9 minors. The last 1.0 s (dissolve to the afternoon
lane) is the known placeholder: noted, not failed.

## 2. Issues (by time)

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 0.00 to 1.70 (frame 0) | major | safe zone | Beta's school photo on the stool (the plan's only son plant in the first 8 s) sits entirely in the bottom caption zone (y 1570 to 1920) and against the right edge: on Instagram it is under the caption and buttons. Frame: `safe-zones.png` (first tile). | H1 is at z 1.00 so there is no room to reframe. Either move the photo up on the plate (paste it on the stool top / leaning on the glass, centre about y 1350, x 800) or do the plan's own fallback: a 0.5 s insert of the photo inside H2. |
| 2 | 0.63 to 1.12 | minor | lip | Mouth fully closed during her two audible pants (the take pants 0.26 to 1.12). | Keep the plate "parted" mouth to 1.12 (states 1, not 0). |
| 3 | 1.57 to 1.60 (f47 to 48) | minor | lip | "hoon" is drawn with the wide "aa" mouth. Flap does change visibly per syllable (aa 1.17, ra 1.30, hi 1.37, parted 1.50, aa 1.57): sync passes. | Use "parted" (state 1) on "hoon" (f45 to 50); no new drawing needed. |
| 4 | 1.72 (H2, f51 to 59) | major | SFX / prop | The phone-drop sound plays but nothing drops: the phone already lies still on the seat from H2's first frame, and the phone was never seen in her lap in H1. The hand on the armrest does not push either. Frame: `H2-phone-still-f51-59.png`. | Cut the phone out of S1-H2 as a layer and slide it 60 px down-right onto the seat over f51 to 53 (lands on 1.73), 1 frame of 3 px settle; or remove the phone SFX. Optional: raise the hand 6 px over f51 to 55 (the push). |
| 5 | 1.83 to 2.00 (f55 to 59) | major | camera pop | H2's tilt runs at 1 px/frame, stops dead at f55 to 56, then jumps the other way at 8.6 px/frame for the last 3 frames before the cut (measured by phase correlation). Cause: `view()` clamps the crop at the image edge (fy0 0.56 at z 1.05 is outside the allowed range), so the clamp releases late and the eased move snaps. Frame: `cut-H1-H2-f45-62.png`. | In `build.py` H2 camera, keep the focus inside the clamp: e.g. `(1.08, 1.10, 0.50, 0.53, 0.50, 0.50)`, re-measure: one direction, no frame step over 2 px. |
| 6 | 2.00 to 3.20 (H3a, H3b) | major | say-see / SFX | One still drawing for 1.2 s under two steps (2.10, 2.70), two slipper slaps (2.20, 2.79) and the runner catch (2.93). No foot lifts, lands or catches; only a 2% push. The catch is the cause of the fall and is not seen. Frame: `H3-feet-still-f72-89.png`. | Two more whole drawings of S1-H3 (GIF approach): (a) back foot lifted and swinging forward, (b) toe hooked under the curled runner with the heel up. Swap: base to f62, (a) f63 to 68 on step 1, base f69 to 80, (a) f81 to 87 on step 2, (b) from f88 (2.93, the catch) to the cut. |
| 7 | 3.47, 3.77 (H4 f104, f113) | minor | fall drawing | Loose hair strands flare AHEAD of her face (toward the door) in the in-betweens H4ab and H4bc, against the motion; in H4 and H4b they hang back. On a phone this reads as a small flicker of the head. | Edit the two in-betweens: strands trail back toward picture right. |
| 8 | 3.77 to 4.00 (H4 f113 to 119) | minor | fall read | The fall reads as one fall on a phone (5 drawings, 8/5/4/4/3 frames, accelerating, no limb pops, slippers grey and on, door shut left). The last two drawings hold her body level at knee height with both feet high: it reads a little as a dive or flight rather than a trip. | Optional: in S1-H4c pitch the head lower than the hips and put the fingertips on the tile, so the cut into H5 lands from a falling, not flying, body. |
| 9 | 4.00 to 4.17 (H5 f120 to 125) | major | camera pop | The "decaying jolt" does not render: H5 starts at z 1.00, so `view()` clamps dy to 0 (f120 to 124 measure 0.0 px shift). The extra `z += 0.01` for k<5 then drops in one frame at f125 (4.17): a 10.6 px vertical pop with no easing, read as a second bounce. Frame: `H5-contact-f119-127.png`. | Base H5 at z 1.03 so the jolt has room, and decay the zoom with the shake: `z += 0.01 * 0.45**k`; re-measure f120 to 126 (alternating, shrinking offsets, nothing at f125 bigger than f124). |
| 10 | 4.90 to 7.40 (H6) | minor | everything moves | Only the ringer's mouth, the moth and a 5% pull move for 2.5 s; the two laughing boys are frozen under the laughter (plan: "laughing backs and shaking shoulders"). | A 2-drawing shoulder bob for the green boy and the small boy (or a cut-out offset of 3 to 4 px up, every 4 frames on the laugh peaks 4.95 to 5.3 and 6.2 to 6.4). |
| 11 | 4.90 to 7.40 (H6) | minor | safe zone | The smallest boy's face sits in the right action-button zone (x > 940, y 900 to 1500). He is the plan's plant ("smallest last"), not the point of H6. | Shift the H6 focus fx 0.45 to 0.48 at z 1.05 / 1.00 if the plate allows; else accept. |
| 12 | **7.40 to 8.30 (H7)** | **critical** | continuity, left/right | In H6 the ringer stands on the top step to the LEFT of the switch (in front of the door) and reaches it with his LEFT arm from picture left (`H6-ringer-arm-from-left-f160.png`). In H7 the arm with the red sleeve enters from picture bottom-RIGHT, a hand seen thumb side (`H7-arm-from-right-f230.png`): the boy would have to stand on the wall side of the switch. Also a blurred green shoulder sits at switch height at bottom-left, where nobody stands (the green boy is bent double at the foot of the steps). The switch side itself (door's right jamb) is right in H6, H7 and H8. | Redraw H7 (both drawings: H7 v002 press and S1-H7 lifted) from the same plate: the boy's LEFT hand and red sleeve enter from picture bottom-LEFT, crossing in front of the door jamb, index finger on the button; remove the green shoulder. Never flip the whole plate (that moves the door to the right). |
| 13 | 7.50 to 8.30 (H7) | major | say-see / SFX | The finger lift is about 20 px (hard to see on a phone), then the hand freezes beside the switch for 0.77 s while the chappals slap away from 7.63. The plan wants "a boy's arm already swinging away"; the plant ("ungli kyun hata li?") needs the lift to read. | In the redraw (#12): f225 to 226 finger clearly off (40+ px gap, the lit "pressed" look gone), then the arm swings out of frame bottom-left over f227 to 232 (eased, motion-blurred 1 frame), the empty switch holds to the cut. |
| 14 | 7.63 to 8.30, 8.30 to 10.0 | major | SFX on picture | The chappals peak at 7.6 to 7.7 over the still hand (no runner in frame) and are already 13 to 15 dB down (fx stem -42 dB at 8.0, -43 at 8.3) when the boys are actually seen running in H8 (8.30 on). The visible run has nearly no feet sound. | Re-spot in `voice/scripts/hook_final.py`: keep one slap pair at 7.65 only if the arm leaves frame (#13); place the three runners' slaps under the H8 run (8.30 to 9.7), receding (darker, -2 dB per 0.3 s), the smallest last; fade by the dissolve. |
| 15 | 8.23 to 8.33 (f247 to 250) | minor | transition | The 6-frame soft cut lays H7's red sleeve as a ghost over the running small boy. | Fade the H7 hand out 4 frames before the soft cut (after #13 the arm is gone anyway). |
| 16 | 8.30 to 8.70 | minor | safe zone | H8 opens with the boys in the caption zone (y > 1500); they climb out by about 8.8. | Accept (they run out of it), or start the pull at fy 0.46. |
| 17 | 8.30 on | minor | prop design | The bell switch in H7 is a big yellow plate with a square button; in H6 and H8 it is a small square plate with a small round light. | In the H7 redraw match the H6 switch (small plate, round button), still yellowed. |
| 18 | 9.70 to 10.71 | note | placeholder | Known placeholder dissolve: the boys fade out as ghosts mid-run (f303 to 315) and the porch lamp still reads lit in the afternoon. | Real scene 2 frame (as NOTES.md says). |

Not failed, checked: no black, frozen or flash frames; no dropout frames; the 5 fall drawings (no body-part pop, set
held); H5 contact (forehead and cheek on the tile, palm flat, four fingers counted, thumb hidden under, eyes shut, mouth
open, hair spilling, no blood); the boys' legs in H8 (two legs each, every frame 249 to 320, out of step, no fused or
extra legs); saree (dusty pink, maroon border, maroon blouse) and grey rubber slippers the same in H1 to H5; hair bun
H1 to H5; the hall door shut in every inside shot (H1 upper left, H3b centre, H4 left, H5 left edge); the outside door
shut, porch lamp on in H6 and H8; dusk light in every shot; switch on the door's right in H6, H7, H8.

## 3. Say-see

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.15 to 1.12 | (effort grunt, two pants) | H1, her face, mouth parted to 0.60, closed after | MATCH (minor #2) |
| 1.14 to 1.88 | "Aa rahi hoon..." | H1 flap: aa 1.17, ra 1.30, hi 1.37, parted 1.50, aa 1.57; cut to her hand at 1.70 on "hoon" | MATCH (minor #3) |
| 2.84 to 3.66 | "...aa rahi hoon!" | H3b feet from behind (to 3.20), then H4 falling with her mouth open | MATCH (no face per plan) |
| 4.36 to 4.80 | (her winded pant) | H5, eyes shut, mouth open on the floor | MATCH |
| 4.95 to 5.27 | (ringer's laugh) | H6, ringer open laugh f149 to 154 | MATCH |
| 5.27 to 7.41 | "Aa rahi hai! Bhaag, bhaag!" | H6, ringer flap f149 to 222 (closed in the gaps 6.23 to 6.30 and 6.90 to 7.00), finger still on the switch | MATCH |

Visual event cadence: a change at least every 2.5 s (longest: H6 2.5 s, carried by the flap and pull).

## 4. SFX on picture

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| bell (one press) | 0.00 to 7.50 | door shut in frame, finger on the switch in H6 | MATCH |
| creak | 1.32 | H1 face (she is about to push; off screen) | OK, off-screen cause |
| phone drop | 1.72 | nothing moves in H2 | **no visible cause (#4)** |
| step 1 / slap 1 | 2.10 / 2.20 | H3a still drawing | **no visible step (#6)** |
| step 2 / slap 2 | 2.70 / 2.79 | H3b still drawing | **no visible step (#6)** |
| runner catch | 2.93 | H3b toe already under the runner, no move | **no visible catch (#6)** |
| gasp | 3.66 | H4b, mouth open | MATCH |
| THUD | 4.00 (onset 4.00, measured on the render) | hard cut into H5 at f120 = 4.000 | 0 frames |
| breath | 4.36 | H5 open mouth | MATCH |
| snap / giggle | 4.90 | hard cut to H6, boys laughing | 0 frames |
| bell STOP / switch click | 7.50 (bell stem -20 to -35 dB by 7.53) | lift drawing from f225 = 7.50 | 0 frames (lift too small, #13) |
| chappals | 7.63, fading by 8.0 | still hand in H7 | **wrong shot (#14)** |
| moth | 8.56 | moth at the lamp in H8 | MATCH |
| scooter, crow | 8.31, 9.31 | off screen, far lane | OK |
| young bell | 10.16 | placeholder dissolve | note |

## 5. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264; AAC 48 kHz stereo; 321 frames = 10.70 s, audio 10.71 s = `hook-final.json`
  length_s 10.71. Audio is sample-aligned with `hook-final.wav` (cross-correlation offset 0).
- blackdetect (d 0.05, pix 0.10): none. freezedetect (n 0.003 d 0.5; and n 0.001 d 0.3): none.
- `flicker_scan.py`: 321 frames, 0 flash frames. `dropout_scan.py`: 0 suspect frames.
- ebur128: -13.9 LUFS integrated, true peak -1.8 dBTP, LRA 7.2 LU. silencedetect (-45 dB, 0.5 s): none.
- `check_framing.py`: not applicable (it reads `video/compositions/*.html`; this build is python, no compositions
  folder). Character size checked by eye: at most about half the frame in every wide and medium; H1 face about 40% width.
- Safe-zone sheet (own overlay on 12 key frames): issues #1, #11, #16.
- Per-frame motion scan: pops only at f56 to 59 (#5) and f125 (#9); drawing swaps at f104, 109, 113, 117, 225 as
  designed.
- Not done: a QuickTime end-to-end play (single render, not a join; every frame was decoded and checked instead).

## 6. Genuinely good (do not break)

- The thud is frame exact on the hard cut into H5, and the bell stop is frame exact on the lift.
- Both lip syncs: visible per-syllable change on Mummy and on the ringer, closed in the ringer's gaps.
- The fall: 5 whole drawings with accelerating holds, set held, no pops; it reads as a fall at phone size.
- H8's run cycle: two legs each, stride and passing out of step, receding in correct perspective, the smallest last.
- Continuity of costume, slippers, hair, doors and dusk light across all eight shots.
- Loudness and peaks on target; no silence holes; no flash or dropout frames.
