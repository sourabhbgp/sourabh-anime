# QA: render/s1s2s4-polish-J1.mp4 (Scenes 1+2 0 to 42.1, Scene 4 42.1 to 82.6)

Reviewer: independent QA (reel-qa skill), 2026-11-09. Build read: `build/s4redo/make_s4p.py`, `build/s1redo/make_s1p.py`.
Frames: scratchpad `qa-j1/` (all 2478 frames at 540 px in `all/`, sheets in `sheets/`, strips `join.jpg`, `x45.jpg`,
`b.jpg`, `press.jpg`, `c.jpg`, `pick.jpg`, `end.jpg`, `s2a.jpg`, `s2b.jpg`, `door.jpg`, `mouths.jpg`, `zoom1.jpg`).
Camera crop clamping was computed frame by frame from the S4 keys (scratchpad `cam.py`).

## 1. Verdict: FAIL

1 blocker (the join), 7 majors (ghost doubles in 3 dissolves, 2 clamped-crop bumps, the tablet never reaches her
mouth, peak too tight). Technical side clean. Sync of voice and SFX is good.

Counts: blocker 1, major 7, minor 7.

## 2. Issues

S4 local time = film - 42.1. Key format (t, zoom, cx, cy).

| # | Film time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 41.30-42.10 | BLOCKER | join, transition | The P5 fade to black is still in: Scenes 1+2 dip to black (mean luma 154 to 4.7 by f1262), then f1263 pops back to the full-bright DAY wide, and only then does the night dissolve start. Not "the wide dissolves to the same frame at night". Also a ~21 px sideways jump: S2 ends at z1.04 cx .45 (clamped to .481), S4 opens at cx .50. Frames f1256-f1271 (`join.jpg`). | In `make_s1p.py` drop `if t > END-0.8: img = img*...` for the joined render. S4 shot 0 keys: `(0, 1.04, .481, .50), (3.0, 1.10, .46, .48)` (both inside the crop bounds), so the camera carries on with no jump. |
| 2 | 45.10-45.50 | major | ghost double | XF[1]=12: the night wide dissolves into B-travel1's big high-angle face. Two heads of her at two sizes for 12 frames (f1355-f1362, `x45.jpg`). | XF[1]=0 (hard cut, B opens on her face) or 3 at most. |
| 3 | 46.90-46.97 | major | clamped-crop bump | Shot 1 key (5.0, 1.9, .70, .76): at z1.9 cy max is .737, so the downward glide hits the crop edge and stops from ~31 px/frame to 0 in 2 frames while x keeps moving. | Key `(5.0, 1.9, .70, .735)`. |
| 4 | 55.10-58.10 | major | clamped-crop bump | Shot 4 (cord to plug) asks cy .22 to .79 at z1.7; allowed range is .294 to .706. The camera sits still vertically until 56.03, then jumps to ~35 px/frame, then stops dead at 57.07 and holds 1 s. The cord travel jerks on and off. | Keys `(13.0, 1.7, .32, .30), (13.5, 1.7, .32, .30), (15.4, 1.7, .52, .70), (16.0, 1.75, .53, .71)`. Same landing on the plug, eased both ends. |
| 5 | 65.90-66.03 | major | say-see, continuity | A-pick (tablet pinched over the bowl) blends in 4 frames to A-swallow (hand back on the blanket, eyes shut). The tablet never goes to her mouth; it vanishes in a ghost hand (f1978-f1980, `pick.jpg`). The story beat "she swallows it dry" has no picture. | New drawing `A-mouth`: "edit A-pick in place: left hand raised to her lips, tablet between thumb and index touching her lower lip, eyes half closed, bowl empty, right arm still curled at her chest". States: A-pick 0, `(23.15, "A-mouth", 4)`, `(23.95, "A-swallow", 4)`. The dry swallow at 24.0 then sits on the hand coming down. |
| 6 | 79.60-80.13 | major | ghost double | XF[9]=16 dissolves the E-stop close-up into the F-end wide: a large face over a small face, and the tray floating through her chest (f2393-f2400, `end.jpg`). | Dip instead of a cross: E-stop to 35 % brightness over frames 0-10, then F-end rises from 35 % over frames 10-24 (no frame holds both images). Reads as "much later". |
| 7 | 68.10-79.60 | major | framing | Peak push ends at z1.75: her face is about 65-70 % of the frame width by 77-79.6 (face-filling, the half-frame rule). Target 40-50 %. | Shot 8 keys `(26.0, 1.20, .40, .45), (37.5, 1.45, .40, .44)` (about 45 % to 52 %). |
| 8 | 19.77-19.83, 20.40-20.47 | major | ghost double (S2 re-check) | Earbud beat: the 4-frame blends into 09W8nb and the 3-frame blends 09Wnb-turn / 09Wnb-friend lay two faces and a ghost arm over each other (f593-f594, f612-f613, `zoom1.jpg`). The P4 issue 3 fix still shows doubles. | nf 1 for `09Wnb-mid`, `09W8nb`, `09Wnb-turn`, `09Wnb-friend` (clean swaps on twos; these are motion drawings). |
| 9 | 49.10, 55.10, 22.00, 31.30 | minor | ghost frame | 2-3 frame dissolves leave 1-2 ghost frames (her hand over her face f1475; button over bed f1655; her face over the son f660; son fading out at the door f940-f941). | XF[2]=0, XF[4]=0; S2 XF_SHOT[8]=0; `11c2` nf=1. |
| 10 | 49.10-51.10, 58.10-60.10 | minor | framing | A-hurt and A-understands: face about 30 % of the width. | Both shots `(t0, 1.60, .34, .38) -> (t1, 1.70, .33, .37)`. |
| 11 | 64.10-64.50 | minor | SFX, say-see | Hand foley 64.05 and tablet tick 64.5 play over a static pinch that is already done at the cut. | Open shot 7 on `A-look-tray` (hand reaching), then `(0.3, "A-pick", 3)` so the pinch lands just before the tick. |
| 12 | 54.45 | minor | SFX | Release 2 click with no visible release (A-press2 held to the cut). | Add state `(12.35, "A", 3)` in shot 3. |
| 13 | 69.25-72.95 | minor | life | E-cry, one open-mouth drawing held 3.7 s over four separate sobs; open in the gaps. | Alternate `E-break` in the sob gaps: `(27.9,"E-break",3),(28.05,"E-cry",2),(28.65,"E-break",3),(28.8,"E-cry",2),(29.45,"E-break",3),(29.6,"E-cry",2)`. |
| 14 | 42.1-44.3 | minor | continuity (accepted) | The steel bowl with the tablet fades in during the day-to-night dissolve (absent in day K-05bF). Reads as time passing; fine if intended. | None, or note it for Sourabh. |
| 15 | whole | minor | loudness | Integrated -16.6 LUFS (S1+S2 alone was -14.3); TP -2.4 dBTP. Scene 4 is quieter as designed but the full reel lands under -14. | Normalise at the final master, not now. |

## 3. Say-see (Scene 4; Scenes 1+2 lines unchanged from P4 and still MATCH)

| Film time | Sound | On screen | Verdict |
|---|---|---|---|
| 49.55 | her breath (empty glass) | A-hurt from 49.1 | MATCH |
| 58.40 | dry breath, understands | A-understands from 58.1 | MATCH |
| 60.60-61.13 | "Be.." | D lip flap open 60.63-61.13, closed 61.17 | MATCH |
| 61.90-62.40 | "be.." | open 61.97-62.33, closed 62.43 to the cut | MATCH (slight mouth 61.23-61.40 on a -40 dB breath, fine) |
| 66.10-67.02 | dry swallow, click | A-swallow eyes shut from 65.9 | MATCH, but no hand-to-mouth (issue 5) |
| 69.25-72.6 | cries 1-4 | E-cry | MATCH (static, issue 13) |
| 72.95-74.45 | stutter starts | E-strain, lips tight | MATCH |
| 74.83 | "Be" | E-word-be | MATCH |
| 77.80 | "...ta" | E-word-ta | MATCH |
| 78.42 | take ends | E-stop, mouth closed, no smile | MATCH |
| 80.10 | last breath out | F-end (inside the dissolve) | MATCH |

## SFX table

| Cue | Audio | Visual | Offset |
|---|---|---|---|
| press 1 | 51.90 | finger on button full at 51.82 | +0.08 ok |
| release 1 | 52.30 | A at 52.30 | 0 |
| press 2 | 53.70 | finger on button full at 53.62 | +0.08 ok |
| release 2 | 54.45 | none | issue 12 |
| tablet tick | 64.50 | static pinch | issue 11 |
| swallow | 66.10 / 66.78 / 67.02 | A-swallow | ok |

## Scripted results

- ffprobe: h264 1080x1920 30 fps, AAC 48 kHz stereo, 82.60 s. PASS.
- blackdetect d=0.2: none reported, but a designed-looking 0.8 s fade to black sits at the join (issue 1). freezedetect 1.5 s: none.
- flicker_scan 0 flash frames; dropout_scan 0 suspects (2478 frames). PASS.
- ebur128: -16.6 LUFS, TP -2.4 dBTP. silencedetect -45 dB/1 s: none.
- No text or overlays, no em-dashes, nothing private on screen.

## 4. What is good (keep it)

- Continuity holds: glass empty in every S4 shot, no pill box on the tray (it stays on the floor), bowl with one tablet
  until A-pick, empty bowl in A-swallow and F-end, unplugged plug matches, right arm curled at her chest throughout, only
  the left hand acts, same room and night light.
- Tears only in the peak (E-cry onward); E-stop and F-end show no smile (checked at full size, gamma lifted).
- Call lip flap is tightly synced and closes in the pause; presses read clearly; the plug on the floor by the empty
  socket lands the reveal.
- S2 re-checks: the button is gone from shot 7 (P4 blocker fixed); son and mother mouths closed in pauses (2.43-3.27,
  8.53-9.40); the door exit now passes through a backpack-edge in-between.
