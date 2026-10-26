# QA: hook-test-v8.1.mp4 (2026-10-26)

Independent QA (reel-qa skill). Render `out/hook-test-v8.1.mp4`, spec `hook-test/HOOK-TEST.md` (v8 timeline + v8.1
notes in `render_hook.py`, `matte.py`, `mix_hook.py`), sound rules `hook-test/SOUND-PLAN.md`, clock `hook-test/cues.json`
(9.50 s, 285 frames). Frame N = N/30 s, 0-based. All 285 frames dumped and measured (luma per frame and per region,
consecutive diffs, phase-correlation room shift, candle tracking, finger extents at the left edge); every dark frame
looked at 8x gain, every finger frame at full size, the peek, the rush, the black, the rewind and the card looked at.
Audio: mono mix of the AAC (note: ffmpeg's `-ac 1` sums the two identical channels, so all absolute phone-band numbers
below, and `measure_hook.py`'s, read about 3 dB high; the differences are exact), phone band 250 Hz to 8 kHz, loudest
200 ms RMS, plus 10 ms and 50 ms envelopes; the voice file measured on its own.

## 1. Verdict: PASS by the rubric (0 critical, 0 continuity breaks, 2 major, 6 minor)

Not ready for Sourabh until the 2 majors are fixed. The lightning rule holds in the room, the fingers touch column 0
on one row, the hit lands on the last rush frame and clears every level rule. What is left: the peek's "lightning"
is too dim to read as lightning (so her face just brightens with no visible cause), and the top finger changes size
and shape between J1, J2 and J3.

## 2. Issues

| # | timecode | severity | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 4.23 to 4.40 s (f127 to f132) | **major** | lightning rule / readability | The peek flicker does not read as lightning. Room (x 500 to 1080) mean luma: f126 10.7, **f127 13.0, f128 10.4, f129 12.1, f130 11.1**, then 10.4. A +2.3 luma pulse; the far strike was +19 (f0 29.5), the mid +22. Her face region (x 0 to 450, y 300 to 800) only ramps up 10.3 -> 15.0 -> 14.0 -> 18.3 -> 19.2 and STAYS at 18: no pulse, it is a fade-up. On a phone the face simply lights up with no flash, which is exactly what the creator's rule forbids. Frames: scratch `face.png` (f126 to f178). | Make the first J4 pulse a real (cold, dim, not floodlight) strike on the whole room: room mean about 20 to 25 on 1 frame (like f2 / f13), a dark frame, a second smaller pulse (about 16), then settle. Let the face follow the same pulses (bright, dip, bright) before it settles at the held level, so the eye sees the flash cause the light. Keep the peak under the f32 close strike (45.8). |
| 2 | 2.43 to 3.57 s (f73 to f107) | **major** | fingers / spec | Row holds (top finger top edge y 795, 794, 794, 795 in J1, J2, J3, J4: good) and every finger touches x 0. But the top finger's SIZE and drawing change: luma>25 extent J1 y 795 to 929 (134 px tall, reach x 136), **J2 794 to 953 (159 px, +19%, reach 145)**, **J3 794 to 921 (127 px, reach 146) with a thicker finger and the nail jumped from mid-finger to the frame edge** (J1/J2: tip pointing right, full nail visible at x 60 to 180; J3/J4: curled, nail cut by the edge). At full size (scratch `top.png`, f87 / f102 / f126) it reads as the same finger swelling, then being replaced by a different, fatter finger. HOOK-TEST says "same row and size; only the fingers change". | Use one top finger for J1 to J3: paste J1's top finger (or J3's, as long as it is the same one) into J2 and J3 at the same pixels, and add only the new fingers below it. If the curl from J2 to J3 is wanted as action, make it a separate, readable beat (and say so in the doc); otherwise match length within 3% and nail position within 10 px. |
| 3 | 1.53 to 2.40 s (f46 to f72) | minor | dissolve / room | Two dissolves in the dark between DIFFERENT room drawings: H3's room -> H4's empty room (f46 to f55: the H4 bed edge runs through her body as a horizontal line at about y 1050, scratch `seam.png`), then H4 -> the J room (f56 to f72: two lamps and two candles at 8x, scratch `room.png`). At 1x the frames are luma 10.7 (99th pct 21) and it is almost invisible on a phone; on a bright phone in a dark room the double candle may show. Also the "6% push still creeping" is not measurable here (candle at x 810 fixed f64 to f72; shifts 0 to 1 px). | Either do the H4 -> J room change as part of the leave (one dissolve, then hold the J room with a real creep of 1 to 2 px a frame), or match the H4 and J rooms so the candle and lamp sit on the same pixels. |
| 4 | 3.43 to 4.20 s (f103 to f126) | minor | spec / detail | "Bangles showing" in J3: only a faint red ring at about y 1300 to 1400, x 0 to 60, visible at 3x gain only (scratch `bangle.png`). At 1x no bangle reads. Also HOOK-TEST says the bindi reads in J4: no bindi is visible (the face is cut at the edge). | Lift the bangle (one cold highlight on the ring) or drop the claim from the doc; same for the bindi. |
| 5 | 4.68 to 4.85 s | minor | voice | "Beta" is clear (phone -15.5 vs a -50 floor, 9.1 dB under the hit), but "Be" is 10 dB weaker than "ta" (file: "Be" -25, "ta" -14 phone) and the soft peek thunder is still fading under "Be" (until 4.93 s, about 8 to 15 dB under it). On a phone speaker it may land as "...ta". Also "Be" starts 0.45 s after the peek starts (spec 0.3 s): the file has 0.15 s of lead. | Lift "Be" 4 to 6 dB inside the take (clip gain on 0.15 to 0.35 s of `ghost-beta.wav`), end the peek thunder by `line` (4.53 s); optionally move `line` 0.15 s earlier. |
| 6 | 2.43 to 4.20 s and 4.40 to 5.97 s | minor | lightning rule (decision for Sourabh) | The creator's rule says she is visible only while a flash lights the room. The fingers J1 to J3 are lit (lifted 1.25) with no flash, and J4 holds her face lit for 1.6 s after the flicker. HOOK-TEST makes this a design choice, so not a fail here, but it bends the rule as stated. | Keep it if Sourabh accepts; otherwise tie J1 to J3 to faint distant flickers too. Ask him on the phone viewing. |
| 7 | 3.43 to 3.53 s (f103 to f106) | minor | transition | The 3-frame J2 -> J3 dissolve shows two finger drawings on top of each other (two nails, ghost rims) for 3 frames (scratch `fing.png`). A consequence of issue 2. | Fixed by issue 2 (same top finger); the new fingers can then fade in alone. |
| 8 | doc | minor | stale doc | HOOK-TEST: header still points to `hook-test-v7.1.mp4`; measured values are v8's (-14.8 LUFS, LRA 11.4; v8.1 is -14.9, LRA 16.6); the Sound paragraph says "+8.2 and +6.8" while the table says +9.2 / +7.5; the Look and Exceptions sections still describe E panels, F3 and the feed post, which v8 removed. | Update to v8.1 numbers (+9.1 over "Beta", +7.4 over thunder, -14.9 LUFS, LRA 16.6, TP -1.3) and cut the dead sections. |

## 3. Lightning rule, strike by strike (8x gain on every dark frame; scratch `g8a.png`, `g8b.png`, `s2.png`)

| strike | lit | dark frames | at 8x | verdict |
|---|---|---|---|---|
| s1 far, H1 | f0 to f6 (2 pulses; frame 0 lit) | f7 to f10 | her in the doorway, same pose and place | PASS |
| s2 mid, H2 | f11 to f19 (3 pulses) | f20 to f31 | her at the foot of the bed, same pose | PASS |
| s3 close, H3 | f32 (one brighter frame, the only flicker_scan hit, designed), aftershocks f36, f39 | f42 to f45 | her close, same pose | PASS |
| leave | none | f46 to f55 dissolve to the empty room | she fades out in the dark; no lit frame after she leaves | PASS (see issue 3 for the seam) |

Every change of place lands on a lit frame (f10 -> f11, f31 -> f32). No lit frame shows an empty bed where she should
be, and no lit frame shows her moving.

## 4. Fingers at the left edge (luma > 25, components touching column 0)

| frame | top finger y | reach x | others |
|---|---|---|---|
| f76, f87 (J1) | 795 to 929 | 136 | none |
| f92, f102 (J2) | 794 to 953 | 145 | 967 to 1076 |
| f107, f126 (J3) | 794 to 921 | 146 | 949 to 1063, 1098 to 1200, small bits to 1287 |
| f127 to f178 (J4) | 795 to 923 -> 803 to 950 (the 4% push) | 149 to 157 | four fingers, same drawing as J3 |

Room behind J1 to J3: phase-correlation shift 0 px and the candle fixed at (810, 877) from f72 to f126: the room does
not move. J4 push: candle 810 -> 837 by f178, smooth.

## 5. Say-see

| time | words | on screen | verdict |
|---|---|---|---|
| 4.68 to 5.28 | "Beta..." (whisper) | J4: her eye, hair and hand at the left edge, mouth not on screen / still (spec: voice in your head) | MATCH |

## 6. SFX / sound table

| cue | time | visual event | offset |
|---|---|---|---|
| thunder1 (far) | 0.00 | strike 1, frame 0 | 0 |
| thunder3 (mid) | crack 0.40 to 0.41 | flash f11 (0.367) | +1 frame |
| thunder4 (close) | crack 1.09 to 1.12 | flash f32 (1.067) | +1 to 2 frames |
| roll dies in the dark | -20 at 1.4 s, -38 by 1.8, floor -50 from 2.3 | dark, she leaves | OK |
| soft thunder (peek) | 4.20 to 4.93 | J4 flicker f127 | 0; its window peaks -28.1 phone, 21.7 dB under the hit |
| voice "Beta" | 4.68 to 5.28 | J4 held | see issue 5 |
| silence before the rush | 5.35 to 6.09: -50 phone / -45.8 full | push creeping on her eye | OK |
| hit_rush | onset 6.100 s exactly (10 ms window -50 -> -6.3) | f183 = the last rush frame (5x eye) | 0 |
| hit cut dead | 6.30 | black f189 | 0 |
| laugh x3 | 6.27 to 9.5 | black, rewind, card | steps -11.6 / -18.9 / -25.4 phone: steps down |
| reversed laugh tail | 7.40 to 7.80 | rewind | quiet (-17 phone window); not heard by ear here: one listen to confirm it does not read as a swell |

Levels (phone band, loudest 200 ms): "Beta" -15.5, hit -6.4 (**+9.1 over "Beta"**, rule 8), loudest thunder -13.9
(**+7.4**, rule 6), first laugh -11.6 (5.2 under the hit), rewind -17.0. The hit is the loudest event in the file.
No synthesized, tonal or sweeping sound in the mixer (`mix_hook.py` uses only hook-v2 files, the voice and the laugh).

## 7. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 9.500 s, 285 frames (= cues.json).
- blackdetect: 0.67 to 1.07 and 1.40 to 2.97 (the designed dark holds and the dark empty room; J1's fingertip is under 2% of
  pixels), 6.30 to 7.30 (designed black), 8.30 to 9.47 (the card: small white text on near-black). All designed.
- freezedetect: none. flicker_scan: 1 frame, f32 (the close strike's one brighter frame, designed).
  dropout_scan suspects f1, f2, f11, f12, f13, f36, f244: all lightning pulses or the rewind's reversed strike (designed).
- ebur128: -14.9 LUFS integrated, LRA 16.6 LU, true peak -1.3 dBTP. silencedetect (-45 dB, 1 s): none; the room tone runs
  to the end.
- Safe zones: nothing that matters above y 230 (hair, forehead texture, the VHS bar); nothing under y 1500 except dark
  bed; right band clear (candle at x 810). Frame 0 is the lit room with her in the doorway: a good preview.
- Card: "3 din pehle..." Latin, white bold, centred, on screen 1.2 s (f249 to f284), no em-dash.

## 8. What is good (do not break it)

- The room strikes: lit frame 0, each dark frame holds her in place, she moves only on a flash, she leaves only in the dark.
- The fingers on the very first column at one row, the room dead still behind them: the "your phone's edge" idea reads at 1x.
- The peek face at 1x: eye, hair over the eye and the grip read clearly on a phone (scratch `phone.png`).
- The rush: 4 accelerating frames, the hit on the exact first sample of f183, a sharp 5x eye, 2 frames of shake, cut dead at
  black. The 0.7 s of -50 dB room tone before it makes the jump.
- Laughs step down cleanly; the rewind is quiet and diegetic; no music, no whoosh, no stinger.

Scratch frames: /private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/9cba8ade-d0a0-4a18-8871-a8abd408e89f/scratchpad/v81/
(face.png, top.png, fing.png, seam.png, room.png, bangle.png, g8a.png, g8b.png, s2.png, rush.png, rew.png, phone.png).
