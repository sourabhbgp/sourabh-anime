# QA: hook-test-v5.mp4 (2026-10-26)

Independent QA (reel-qa skill). Render `out/hook-test-v5.mp4`, spec `hook-test/HOOK-TEST.md`, sound rules
`hook-test/SOUND-PLAN.md`, clock `hook-test/cues.json` (10.967 s, 329 frames). Frame numbers are 0-based at 30 fps
(frame N = N/30 s). All 329 frames were dumped and checked by numbers; every lightning strike, dark hold, cut, the rush,
the black, the rewind and the card were looked at, with dark frames also viewed at 8x gain to see what is in them.
Deliberate choices in the spec (very dark frames, hard cuts, F3 hands under the caption, still mouth, 1.0 s black,
-16.8 LUFS horror level, no music) are judged as executed, not as bugs.

## 1. Verdict: FAIL (1 critical, 1 major, 5 minor)

The creator's key rule ("between flashes the dark frame is the same position with her still in it") holds for five of
the six strikes. It breaks on the G2 strike (her spread on the ceiling): its dark frame is an empty flat field, so she
vanishes the moment the flash dies. That is one fix in `matte.py`. Everything else (hit on the F4 frame, hit tail cut at
the black, the whisper, the laugh steps, the card) passes.

## 2. Lightning rule, strike by strike

| strike | lit frames | dark hold | what the dark hold shows (8x gain) | verdict |
|---|---|---|---|---|
| before strike 1 | | f0 to f1 | E1 dark: her in the doorway, faint | PASS |
| s1 far, E1 | f2 to f8 | f9 to f31 (0.77 s) | E1 dark, same position, her in the doorway | PASS |
| s2 mid, E2 | f32 to f40 | f41 to f67 (0.9 s) | E2 dark, same position, her halfway, bent | PASS |
| s3 close, E3 | f68 to f77 | f78 to f94 (in the push) | E3 dark, her at the bed, face and bangles faint; rides into the post image | PASS |
| (push end) | | f95 to f97 | **G1 dark, the empty ceiling**: a cut from her dark position to an empty dark frame, with no flash | see issue 2 |
| g1, empty ceiling | f98 to f104 | f105 to f120 | G1 dark: window pattern on the empty ceiling (empty by design: the false scare) | PASS |
| g2, her spread | f121 to f129 | **f130 to f140** | **a flat field, nothing in it** (blurred std 0.09 vs 1.0 to 1.7 for every other dark plate); even the ceiling window light is gone | **FAIL, issue 1** |
| g3, crawled above camera | f141 to f150 | f151 to f153 | G3 dark: her inverted, faint | PASS |

Each strike dies straight to its own dark frame; the flicker counts match FAR 2 pulses, MID 3, CLOSE 1 blinding plus 2
aftershocks. She is never seen lit between flashes. The rewind (f263 to f292) replays the same plates, so the G2 hole
shows there too for a frame or two (too fast to read; fixed by the same fix).

## 3. Issues

| # | timecode | severity | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 4.33 to 4.67 s (f130 to f140) | **critical** | continuity / creator rule | After the G2 flash the dark frame is empty: `media/art/hook/cut/G2-dark.png` is a flat RGB 13 field (blurred std 0.08, max 15). Cause: `matte.py` line 270 builds it as `dark_of(flash_grade(load_hd("G4")))`; G4 is already drawn dark, and `dark_of` takes it down again to about 3%, which crushes her and the ceiling to nothing. So she is visible only on the flash and then "the room is empty", which is exactly what Sourabh ruled out. Proof: f121 (lit) vs f135 (dark), boosted strip in the QA scratch. | In `matte.py` build G2's dark frame the same way as the others: `save(dark_of(lit), "G2-dark.png")` (drop the G4 branch), or if the drawn G4 is wanted, use it with no `dark_of` (only `flash_grade` plus a level match to mean luma about 13 and her saree +4 to +5 over the wall). Check: blurred std of the image region in f130 to f140 near 1.0, and at 8x gain her spread pose sits where the lit G2 put her. Re-run matte, render, mux. |
| 2 | 3.17 to 3.27 s (f95 to f97) | major | creator rule / cut | At push_end the dark image swaps from E3 dark (her at the bed) to G1 dark (empty ceiling) with no flash: for 3 frames the viewer gets a dark "she is gone" frame, a cut to an empty place in the dark. Very faint at normal gain, but it is the one thing the rule forbids, and at 8x it reads as a cut. Cause: `strike_at()` forces `G1, 0.0` from `push_end` to `g1`. | In `render_hook.py` `strike_at()`, keep the E3 plate until `g1` (delete the `push_end <= t < g1` override, or change it to `t < push_end` only), so the change of place happens ON the G1 flash frame f98, hidden by the light. |
| 3 | 2.07 to 2.13 s (f62 to f64) | minor | sound sync | A sharp bump (phone band -31 dB, 15 dB over the floor) 5 frames before strike 3 with no flash on screen: the second crack of thunder3 (placed at s2, "two-part crack"). It reads as a thunder without lightning just before the big strike and slightly pre-empts it. | In `mix_hook.py` fade thunder3's tail out by about 0.95 s after its start (before 2.05 s), or move strike 3's flash onto that crack. Low priority. |
| 4 | f32 to f34, f68 to f69, f121, f141 | minor | picture | The shake on s2, s3, g2, g3 uses `np.roll`, which wraps a 2 to 3 px strip of the opposite edge onto the frame for that frame (f32: columns 0 to 1 at luma 108 vs 54 next to them; top rows 0 to 2 at 72 vs 21). Only on flash frames and at the very edge: barely visible. | Shake by cropping a 1.01x overscan (or `np.pad` edge mode then crop) instead of `np.roll`. |
| 5 | doc | minor | doc | HOOK-TEST.md says F3 is "held 1.4 s"; it is f169 to f222 = 1.8 s. Its levels ("Beta" -16.8, hit -6.7) do not match this file as measured (200 ms RMS max, 250 Hz to 8 kHz, mono mix of the MP4): "Beta" -19.9, hit -10.2. The margins agree. | Update the timeline row to 1.8 s and the level line to the measured values with the method next to them. |
| 6 | f0 | minor | preview | Frame 0 is the E1 dark plate (mean luma 12): a near-black preview in the grid/feed. Spec choice, and the cover is separate. | No change for the test; the real reel's cover carries the preview. |
| 7 | 7.57 to 7.73 s (f227 to f232) | minor | taste | F4's nose: where the nostril hoops were painted out, the nostrils now have notched, rim-lit cut-out shapes and bright eye catchlights; at full size it leans "sculpted cartoon" more than dread. Only 6 frames, so it barely registers. | Optional, only if F4 is touched again: soften the nostril rims and drop the catchlights. |

## 4. Cuts and holds (frame by frame)

- No unplanned black frames. Only planned dark/black: the lightning dark holds (luma 12, she is in them except issue 1),
  the 1.0 s black f233 to f262 (RGB 3 to 4 with grain, not dead 0, good), and the card's dark ground.
- No frozen frames over 0.5 s apart from planned holds: dark holds (at most 0.9 s, near-black, the 4% push is in them),
  the F2 hold f156 to f168 (0.43 s, slow creep), the F3 hold f171 to f222 (push to 1.04, measurable motion every
  frame), F4 hold f230 to f232 (3 frames).
- F2 (f154) and F3 (f169) cuts hide under the 2-frame dark flicker: clean, no old-pose ghost.
- The rush f223 to f226 accelerates on F3; F4 cuts in at f227 with all four panel edges outside the frame (no box), shake
  f228 to f229, held to f232, black at f233. Clean.
- Rewind f263 to f292: starts on F3, runs back through the post and the room with VHS tracking bars, one bright reversed
  strike frame f283 (designed). Ends on E1 dark, then the card at f293.
- flicker_scan: 5 flash frames (0.067, 0.10, 1.10, 1.133, 4.70 s): all designed lightning pulses.
  dropout_scan: 17 suspects, all lightning flicker frames or the rewind strike (checked).

## 5. Hands, mattes, safe zones

- Hands at full size (f160 F2, f195 F3): five digits each, palms out, thumbs toward the centre, which is right for a
  body face-down on the ceiling reaching down at the lens (same as the drawn G3). Bangles solid. No ghosting, no hard
  matte edge at the attached sleeves; hair strands show the dark behind them, not a sheet.
- Safe zones: post header y 300 to 380, caption ends about y 1430, bookmark x 870 to 924: all clear of Instagram's UI.
  F3 hands and hair below y 1500: accepted exception in the spec.
- Card "3 din pehle..." f293 to f328 (1.2 s): white bold sans, text box x 291 to 789, y 920 to 1000, centred, slow 3%
  push; readable, Latin only, no em-dash. 1.2 s is at the minimum; fine for three words.

## 6. Sound

SFX on picture (phone band onset):

| cue | flash / picture frame | audio onset | verdict |
|---|---|---|---|
| thunder (s1) | f2, 0.067 s | rises f2 to f3, crack peak f4 | within 2 frames, PASS |
| thunder (s2) | f32, 1.067 s | f32 to f33, peak f34 | PASS |
| thunder (s3) | f68, 2.267 s | f68, peak f69 to f70 | PASS |
| post thunder g1 | f98 | f98 to f99 | PASS |
| post thunder g2 | f121 | f121 to f122 | PASS |
| post thunder g3 | f141 | f141 to f142 | PASS |
| rain + bed hard cut | f202, 6.73 s | -60.6 phone band from f202 | PASS |
| hit_rush | **f227, 7.567 s (first F4 frame)** | -59.8 at f226, -9.1 at f227 | **on the frame, PASS** |
| hit tail | black f233 | cut at `black` with a 4 ms fade (`mix_hook.py` line 102); the level at f233 is the laugh | PASS |
| laughs 1 / 2 / 3 | from f232 | | step down, PASS |

Levels (200 ms RMS max, phone band 250 Hz to 8 kHz):

| event | level | under the hit |
|---|---|---|
| hit | -10.2 | |
| laugh 1 (black) | -15.8 | 5.6 dB |
| loudest thunder (s3) | -19.8 | 9.6 dB |
| "Beta" | -19.9 | **9.7 dB** (target 8 or more) |
| laugh 2 (rewind) | -21.6 | 11.4 dB |
| laugh 3 (card) | -32.5 | 22.3 dB |
| post thunders g1/g2/g3 | -34.4 / -32.6 / -30.3 | |
| gap before the hit (6.73 to 7.53 s) | -60.5 (full band -55) | about 50 dB jump into the hit |

- Whisper clear: "Be" at 6.07 s, "ta..." peaks at 6.40 s, about 18 dB over the bed under it; dry, no echo; still face
  (spec). Ends 6.70 s, rain and bed cut at 6.73 s, nothing clipped.
- Laughs step down 6 dB then 11 dB; the third fades to the room floor (-59 phone band) by the end. Never digital silence.
- No sweeps, no tones, no whoosh; nothing in the pitch-moving family. One hit only.
- ebur128: -16.8 LUFS integrated, LRA 12.6 LU, true peak -1.3 dBTP (spec horror level). silencedetect (-45 dB, 1 s): nothing
  flagged (the 0.8 s gap and the card's tail are room tone, under 1 s below -45, never digital silence).

## 7. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 10.967 s = cues.json total (329 frames). PASS.
- blackdetect (pix_th 0.10): flags the designed lightning dark holds, the 1.0 s black (7.77 to 8.77) and the card
  ground (text area too small to lift the mean). All designed.
- freezedetect: none (grain); manual blurred-diff check per hold in section 4.
- flicker_scan 5, dropout_scan 17: all designed lightning (section 4).

## 8. Good, keep it

- Five of six dark frames are exactly right: same pose, same place, faint saree and face at 8x, invisible-ish at 1x.
  This is the creepy part working.
- The hit lands on the very first F4 frame, 50 dB out of a dead gap, and is the loudest thing on a phone by 5.6 dB or
  more; its tail cuts clean at the black.
- The black now carries grain (v4.1 minor 5 fixed), so it does not read as the end.
- F2/F3 hidden pose cuts, F4 with no visible panel box, solid bangles, palms-out hands: all clean.
