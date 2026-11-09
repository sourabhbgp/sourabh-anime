# C17 (Scenes 1, 2, 3, one render) (2026-11-04): `render/s1-test-C17.mp4` (83.70 s); C16 kept

Scene 3 on the director's 14 shots, 33.80 s (`build/c17-plan.json`, `_s3b()`). S3-20a/b swapped on `states/beta-5-ohho.json`; her call on `states/mummy-s3-call.json` (S3-10a/b sets, stops 0.15 s after his line starts). Tilt on the tall plate ends on the plate's plug, S3-05b cuts in as a new close.
Music file `media/music/s1s3-c17-in-this-moment.wav`: file 0:02 to 0:38, silence, 0:38 on from 74.00. Rebuild `bash build/s1test_c17.sh`.

# C16 (Scenes 1, 2, 3, one render) (2026-11-04): `render/s1-test-C16.mp4` (69.25 s); C15 kept

Scene 3 from 49.90 (`build/c16-plan.json` s3; shots in `_s3()`; clock hands are SVG per frame). Line 1 head turn S1-03t1..t6 from 1.27 on 2-frame holds, mouths forced closed either side. Moment sharpness: layers with an opacity tween were rastered
at the start zoom; fixed with 2160 px layout and will-change on those layers (Laplacian 440 to 830 at 46.0). Blink steps, no crossfade. "roz ka" lifted 2.5 dB (take 1.76 to 2.12, `ride` in the mixer).
Final stage: gain to -13.9, limiter 0.78. -15.2 LUFS, true peak -1.8 dBTP in the MP4. Beat S3-10a to 10b is a hard cut on the hard pat (a crossfade doubled her arm and head).

# C15 (Scenes 1 and 2, one render) (2026-11-04): `render/s1-test-C15.mp4` (49.90 s); C14 kept

Sourabh on C14: Scene 2 starts on the reach (S2-04aF), no floor or arm. Grade stays through shot M and drops on the hard cut at 39.50. Tilt travel halved; moment 5.20 s, last L clear about 1 s; fade through dark 12 frames each way.
Repainted windows and mouth-repaired L, M in. Rebuild `bash build/s1test_c15.sh`; times `build/c15-plan.json`.

# C14 (Scenes 1 and 2, one render) (2026-11-04): `render/s1-test-C14.mp4` (51.00 s); C13 kept

Sourabh on C13: Scene 2 shorter (11.5 s), her sad face must read. Grade fades back out 39.50 to 41.00. Moment: L, M, L, zoom 1.30 to 1.80, exported at 2160 px across for sharpness.
Line 1: hard swap at 1.30. K to K2: hard cut, creak before it. Rebuild `bash build/s1test_c14.sh`; times `build/c14-plan.json`.

# C13 (Scenes 1 and 2, one render) (2026-11-04): `render/s1-test-C13.mp4` (56.67 s); C12 kept

Sourabh on C12: line 1 opens on S1-03bL (he looks at her, own mouth set), 10-frame fade to S1-03b at 1.25 to 1.58; soft creak at 30.15 (`fx-door-creak-open.wav`, no thud), new K2 S1-11d
at 31.90, everything after +1.00 s; shot 5 F, L, M, L with one zoom 1.00 to 1.25, anchor (0.44, 0.40). Rebuild `bash build/s1test_c13.sh`; times `build/c13-plan.json`.

# C12 (Scenes 1 and 2, one render) (2026-11-04): `render/s1-test-C12.mp4` (53.90 s); C11 kept

Sourabh on C11: too many frames killed the emotion. Scene 2 is six shots, long holds: h1, arm, S2-04aF with the tilt, S2-03b, THE MOMENT (02aF, 02aI, 02aK on 20-frame
crossfades, one push to 1.05), one fade through dark at 50.33 into S2-05bF with one slow blink. Rebuild `bash build/s1test_c12.sh`; times `build/c12-plan.json`.

# C11 (Scenes 1 and 2, one render) (2026-11-04): `render/s1-test-C11.mp4` (54.10 s); C10 kept

Scene 1 = C9. Dark dips (8 frames down, 8 up, 92 %, cut under them) at 44.30, 49.70 and 50.90; the 49.70 one replaces the K to 04bF crossfade, whose midpoint
showed two faces and two hands. Beat 7 is 3.60 s: F, H, I, J, K. Beat 8 is 1.20 s: 04bF, 04bG. Beat 9 to 10: 05aF, G, H, hard cut on closed eyes to 05bH, G, F.
Rebuild `bash build/s1test_c11.sh`; times `build/c11-plan.json`. -17.0 LUFS whole file (Scene 1 keeps C9's gain), true peak -2.6 dBTP.

# C10 (Scenes 1 and 2, one render) (2026-11-04): `render/s1-test-C10.mp4` (52.90 s); C9 kept

Scene 1 = C9. Scene 2 = ten beats on the same timeline, existing frames plus the arm set S2-01h. Rebuild `bash build/s1test_c10.sh`; times
`build/c10-plan.json`; cues `audio-s1-test/build_cues_s1s2C10.py` (Scene 1 cues + C6 Scene 2 foley at the picture events, long fan and street).
Final gain stays C9's +1.6 dB so Scene 1 is unchanged: -16.8 LUFS whole file, true peak -2.6 dBTP. Music lifted on the peak because the track dips at file 0:32.

# C9 (Scene 1 only, music in) (2026-11-04): `render/s1-test-C9.mp4` (38.50 s); C8 kept

Sourabh on C8: the squeezed bed in 09c/09d is wrong; after the fall his point of view, then a wide with both faces. Rebuild `bash build/s1test_c9.sh`;
times `build/c9-plan.json`. New: P 16.95 (`S1-09P`, phone screen warmed in the build, push 1.00 to 1.04); I 18.95 (W1 held, W2 from 19.65 on 4 frame holds,
W8 at 20.45, line 3 at 20.60, one push 1.00 to 1.03, left edge fixed, no travel); H 21.95; everything after +1.00 s from C8. Music stays at 16.24.
Line 3 mouth by hand per frame (`line3_map`): closed and open, open never over 4 frames, round only on "hoon". Line 1: closed mouth baked into
the plate. Pats in L -22, -23, -26 (pat3 raised to keep the decay). Pat at 7.80 audible again (it fell after its own tail fade in C8).
QA: black 0, flash 0, dropout 0, -15.0 LUFS, -2.6 dBTP; Beta 0.46 to 0.47 of the height (pass); S1-05b face 0.26 as before.

# C8 (Scene 1 only, music in) (2026-11-04): `render/s1-test-C8.mp4` (37.50 s); C7 kept

After the C7 reviews (`review/qa-C7-independent.md`, `review/taste-C7.md`). Rebuild `bash build/s1test_c8.sh`; times `build/c8-plan.json`.
- `snap()` rounds down: drawings play on exact holds (measured). Pats: holds 5 (B, C), 4/5/6 (L, the hand tires with the sound); sounds on p7 at
  6.10, 7.80, 31.77, 32.77, 33.97. Plate push: 04b 0.90 s, hard cut to p1 at 5.10. Fall holds 7,6,6,6,10,4,3, rattle 15.37.
- 3 % eased push on the B hold, H, M. Travel in I ends at 1.07. S1-09h1..h8 replace 09c and the crossfade: h1 held 16.95 to 18.45,
  turn on 4 frame holds, into 09d at 19.40; line 3 and everything after +0.60 s (Sourabh's coordinator call).
- Line 3 mouth: open only on runs of 4 frames or more, otherwise round; slight goes to closed, so the lips meet on the dips.
- Line 1 has its own S1-03b mouths. Blinks 08a at 22.55, 13a at 35.90, inside the kb layer. S1-06Rb none.
- The render lowered the audio about 0.7 dB in one build and the AAC added about 1.6 dB on the clack, so the final stage is gain to -14.3 and a -2.8 dBFS limiter.

# C7 (Scene 1 only, music in) (2026-11-04): `render/s1-test-C7.mp4` (35.30 s); C6 kept

Rebuild: `bash build/s1test_c7.sh` (cues, mix, final level, picture, `hyperframes render --quality high`, QA). Sync plan (contact
frames, look times): `build/c7-plan.json`, read by the builder and the cues. Mix -> `audio-s1-test/mix-S1TC7M8-final.wav`, which is
the render's own audio (no remux).

| Shot | In | Len | Picture | Move | Sound |
|---|---|---|---|---|---|
| A | 0.00 | 3.25 | S1-03b | line 1 travel, as C6 | line 1 at 0.15 |
| B | 3.25 | 3.45 | 04a, 04b at 4.20, hard cut to S1-04p1 at 4.70 (a crossfade showed two hands), p1..p8 on twos | still | scrape 4.20, pat 5.10 = p7 |
| C | 6.70 | 2.70 | 05 clean plate, S1-05p1..p8 from 7.20, her flap on top of them | still | pat 7.60 = p7 |
| D | 9.40 | 4.15 | S1-06Rb | line 2 travel, as C6 | line 2 at 9.40 |
| F | 13.55 | 2.05 | S1-07g1..g8: g2 14.20 to g8 15.43, holds 7,6,6,6,6,6,5 frames, 1.4 s | still | rustle 14.23, knock 15.03 = g6, rattle 15.23 = g7 |
| G | 15.60 | 1.35 | 07Fa, 07Fb at 15.94 | still | THE HIT 15.60 hard cut; music in 16.24 (bounce + 0.30), 3 s fade |
| I | 16.95 | 3.40 | S1-09c, crossfade 18.35 to 18.68 (10 frames), S1-09d with flap | 1.00 to 1.04 sine, 16.95 to 19.22, then 1.04 to 1.12 power2 to 20.30; left edge fixed, so her face never leaves | line 3 at 19.00, on him; the travel starts 0.22 s after |
| H | 20.35 | 3.00 | S1-08a | still | "Yahan toh roz ka yahi hai" |
| J | 23.35 | 4.95 | S1-10c, drawn release 26.45 to 27.85 | tilt as C6, +2.05 | button 23.67, line 4 23.86 |
| K | 28.30 | 2.00 | S1-11c | pull as C6 | door 28.55 |
| L | 30.30 | 2.00 | S1-12p1..p8, cycle looped p1 to p7, on twos | still | pats 30.80, 31.22, 31.65 = p7; music rises from 30.50 |
| M | 32.30 | 3.00 | S1-13a | still | room and music fade 34.30 to 35.30 |

Beyond the brief: L comes in 0.20 s earlier than C6 + 2.05 (K 2.00, was 2.20), so the first pat has its 0.4 s lift inside the shot;
the 04b hold is 0.50 s (was 0.90) because the lift must fit before the pat at 5.10; S1-05b's comic mark is gone from
the first frame (the clean pat plate is used for the whole shot); the final limiter is -2.2 dBFS (was -1.9: the AAC gave -1.3 dBTP).
The end fade uses drawn knots (0, -7, -18, -70 dB over the last 1 s): a plain 0 to -80 dB fade was gone in 0.4 s.
QA (final render, `hyperframes render --quality high`, audio inside the render, no remux): 35.30 s, 1080x1920, 30 fps; black 0, flash 0;
dropout scan flags frames 147 to 149 (the pat's quick drawings, hand present in each: false hit); -15.0 LUFS, true peak -2.1 dBTP; every
word of lines 1 to 4 heard dry, mix, mono, phone; nothing under 1.2 s. Mouth strip of line 3 every frame: `build/qa-s1test-C7/mouth-strip-line3.jpg`,
closed before the line and after "hoon", no seam. Moves at 5 fps: `build/qa-s1test-C7/moves/`. Size: Beta in shot I is 0.71 to 0.80 of the height
(FAIL against 0.55: full figure in the approved plate); S1-05b face 0.26, as C6.
Open: S1-12p redraws the button and cord a little per frame (a small wobble); no tablet strip in S1-07g or S1-09c/d, though it is on
the tray in 03 to 05, 08a, 12 and 13; 09c's eyes may read as on the phone. Not judged by ear or in real-time play.
Music file is `media/music/candidates/in-this-moment.mp3`, not in `music/`. Level: calibrated on the same file window as M8 (0:21 to 0:25
at A-12, `cal_src` in the mixer), since Scene 2's reach is not in this mix.

# C6 (Scenes 1 and 2) and the music variants (2026-11-04): `render/s1-test-C6.mp4` (33.25 s), `render/s1-s2-C6.mp4`
# (45.34 s), `render/s1-s2-C6-M1.mp4`, `-M2.mp4`, `-M3.mp4`; C5 kept

Sourabh on C5: S1-08b "what kind of expression is this" (a sulky side-eye); the round-20b wide look "completely off" (the bed
cut in half, the tray floating, he stands through the bed). **S1-08b, S1-09g, S1-09q and S1-09r are out everywhere.**
- After the floor hit (S1-07Fa, 07Fb on the bounce 15.30) the floor shot holds as his look: the box and the tablets at his
  sneakers, 1.65 s of room (G, 14.96 to 16.95).
- "Haan bhai, aa raha hoon!" starts on S1-09M (correct room, him beside the bed on his phone, face 0.16 of the width, no
  flap: no mouth set) with the C3 travel to her (1.20, 17.05 to 18.20; every 5 fps frame has him and, from mid-move, her:
  `build/qa-s1-s2-C6/moves/hit-look-line3.jpg`); size Beta 0.55, Mummy 0.29.
- Her shame (S1-08a) on "Yahan toh roz ka yahi hai", 18.30 to 21.30; then as C5 (the grip and the drawn release, the door
  at 26.50, the pats 28.75 to 29.60, her sad look S1-13a held to 33.25).
- Audio `cues-S1TC6.json`: C5 without the three after-hit gaps (the hit to line 3 is the base 2.0 s); from line 3 on
  -2.65 s. Scenes 1 and 2 in one mix (`cues-S1S2C6.json`), Scene 2 33.25 to 45.34 (same pictures and foley), the room fades
  over the last 1 s. Every word of lines 1 to 4 heard dry, mix, mono and phone.
- QA: black 0, flash 0, dropout 0, no digital silence; nothing under 1.2 s now (the floor shot is 1.99 s); the moves of
  C5 unchanged except the new 09M travel (checked, above). Size: only S1-05b's face 0.26 (0.01 over) fails.

## Music (picture unchanged: the C6 video stream copied, the new mix muxed). Cues `build_cues_s1s2C5_music.py C6`
Spotting for all three: silent under lines 1 and 2, the push and the fall; enters softly at 15.60 on the floor shot after the
bounce (his look), 3 s fade in; under his lines 3 and 4 a further 8 dB duck (0.5 s in, 1.5 s out, no pumping); rises over
2 s into the empty-bed pats (28.45) and again into Scene 2's reach (34.60, the level reference: A-12 there); settles 2 dB
for the ma (from 40.65); the file's 1 s room fade closes it. One continuous section per track, no loop. Each mix then +2.1
to +2.6 dB and a light limiter (-1.9 dBFS ceiling): -15.0 to -15.1 LUFS integrated, true peak -1.6 to -1.7 dBTP in the MP4.
| File | Track (licence, credit in `music/MUSIC-OPTIONS.md`) | Section used | Entry | Music under speech (b3 / b4) |
|---|---|---|---|---|
| s1-s2-C6-M1.mp4 | "sad solo flute music", PoorArtistt (Pixabay licence) | file 0:02 to 0:32: the lonely flute over the pad, before its strings at 0:48 | 15.60 | 28.3 / 30.6 dB under the line |
| s1-s2-C6-M2.mp4 | "One Last Meeting (Flute with Piano)", DKFILMS (Pixabay licence) | file 0:44 to 1:14: its quiet middle, a natural rest near 1:00 (falls on the end of Scene 1) | 15.60 | 22.0 / 25.6 dB under |
| s1-s2-C6-M3.mp4 | "Dhaka", Kevin MacLeod (CC BY 4.0) | file 0:00 to 0:30: the drone and the first sarod and dilruba phrases, before the lift at 0:50 | 15.60 | 30.7 / 31.0 dB under |
| s1-s2-C6-M4.mp4 | "Sad Violin - Indian Film Music", DKFILMS (Pixabay licence) | file 1:06 to 1:36 (the suggested 1:00 opens with a 2 s near-silence at 1:04, right after our entry) | 15.60 | 24.1 / 26.5 dB under |
| s1-s2-C6-M5.mp4 | "Indian Classical - Tanpura & Sarangi", bineleyas (Pixabay licence) | file 0:00.5 to 0:30: sarangi over the tanpura drone | 15.60 | 31.8 / 22.4 dB under |
Round 2 (M4, M5, Sourabh rejected M1 to M3 but kept the entry): same spotting, ducking, rises and level reference; final
-14.5 (M4) / -15.0 (M5) LUFS, true peak -1.6 / -1.8 dBTP.
| s1-s2-C6-M6.mp4 | Lyria "L1 sarangi over tanpura" (Gemini, made for this scene, no credit needed) | file 0:00 to 0:30: the quiet opening under lines 3 and 4, its first swell (0:16) lands on the pats | 15.60 | 44.9 / 39.6 dB under (sits 3 dB lower overall: A-15 at the reach, 10 dB duck) |
| s1-s2-C6-M7.mp4 | Lyria "L3 cello and esraj, raga Darbari" (Gemini, no credit needed) | file 0:00 to 0:30: the low opening, its swell (0:24) lands in Scene 2's once-more | 15.60 | 32.2 / 31.2 dB under (same lower setting) |
Round 3 (M6, M7): final -14.8 / -14.9 LUFS, true peak -1.7 dBTP. M6's opening is 8 to 10 dB below its own later
swell, so in Scene 1 it is very soft (about 7 dB over the room); M7 is steadier.
| s1-s2-C6-M8.mp4 | "In This Moment", Scott Buckley (CC BY 4.0; credit: Music: "In This Moment" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au) | file 0:02 to 0:32: the quiet solo-piano opening, building slowly, before its first lift at 0:53 (v2 mix-A used 0:21.5 on, louder) | 15.60 | 32.2 / 31.9 dB under (the M1 to M5 setting: A-12 at the reach, 8 dB duck); final -14.9 LUFS, true peak -1.7 dBTP |
Whisper (dry, mix, mono, phone) hears every word of lines 1 to 4 in all eight mixes (before the final +1.8 to +3.1 dB gain, which does
not change intelligibility). Honest caveats: none of these was judged by ear; the flute (M1) plays a melody without rests,
so under his lines it is melody, not chords (ducked deepest); M2 is in C major and its piano may read gentle rather than
sad; M3 reads more mysterious than sad (its own earshot score), but it is the most Indian in colour.

---

# C5 (Scenes 1 and 2) (2026-11-04): `render/s1-test-C5.mp4` (35.90 s), `render/s1-s2-C5.mp4` (47.99 s); C4 kept

Sourabh's notes on C4 (`render/SOURABH-NOTES-C.md`, newest section) plus "S1-07c looks like she has seen a ghost".
Scene 3 parked. Rebuild: `build/s1test_all.sh C5`; Scene 2: `S2ONLY=1 lab/draw-test/.venv/bin/python
projects/everyday-ai-totli-zabaan-hi/build/make_hf_s2s3c.py` (-> `video-s2-C5/`, `render/s2-C5.mp4`), then the concat
with `audio-s1-test/mix-S1S2C5.wav` (cues `build_cues_s1s2C5.py`).

## What changed from C4 (Scene 1)
| Shot | In | Len | Plate | Framing / move | Size | Why |
|---|---|---|---|---|---|---|
| A | 0.00 | 3.25 | **S1-03b** (was 03a) | the line 1 travel, as before | Beta 0.54 / 0.15; Mummy 0.31 / 0.15 | 03a's hopeful mouth reads as a smile at phone size; 03b has her worried "o" |
| G2 | 16.05 | 1.25 | **S1-08b** (was 07c) | 1.00, still | Mummy 0.36 / 0.20 | 07c "seen a ghost"; 08b reads embarrassed (worried brows, pressed mouth, glance up), not frightened |
| G3 | 17.30 | 1.80 | S1-09g | **WIDE**: 1.00 to 1.05 push, 17.40 to 19.05, anchored top-left (clamped) so her face never leaves | Beta 0.75 -> 0.79 (FAIL, the art); Mummy 0.19 -> 0.20, face in frame throughout | "wide angle here, both characters" |
| G4 | 19.10 | 1.85 | S1-09q + flap | the same 1.05 wide framing, held; no travel | as G3 | "Haan bhai, aa raha hoon!" on the wide shot |
| H | 20.95 | 3.00 | S1-08a | 1.00, still | Mummy 0.38 / 0.20 | cut to her shame ON "Yahan toh roz ka yahi hai", then the room |
| J, K | 23.95, 28.90 | | as C4 | the tilt, the drawn release; the door | | |
| L | 31.10 | 1.80 | S1-12b | still | insert | the pats come 1.85 s after the door now (were 3.65): 31.40, 31.82, 32.25 |
| M | 32.90 | 3.00 | S1-13a | still, held to the end of Scene 1 | Mummy 0.41 / 0.14 | **S1-13b (the half smile) dropped**: "looks like she is smiling"; the scene ends on her sad look after him |
Audio (`cues-S1TC5.json`): C4 with the door-to-pats gap 1.85 s; 35.90 s, -14.7 LUFS, true peak -2.4 dBTP. Every word of
lines 1 to 4 heard in dry, mix, mono and phone.

## Scene 2 (same pictures and moves as Scenes 2 and 3 C, 35.90 to 47.99)
S2a 01b 35.90, S2b 02a 37.25 (the tilt at 1.10, 37.45 to 40.10), S2c 03b 40.40, S2d 04a 41.80, S2e 04b 43.30, S2f 05b
44.55 to 47.99 (the ma). The file ends after Scene 2 with the room fading over its last 1 s.
**Sound:** one mix for Scenes 1 and 2 (`mix-S1S2C5.wav`), so Scene 2's background IS Scene 1's: the same fan and the
same window wash run on, no new bed. Measured per second across the join (stems): fan/room -42 dB on both sides of
35.90, wash -51 on both sides; the only Scene 2 sounds on top are her foley (hand, lean, breaths, rail, tablet tick,
slack, chest, lie back). Scene 1 of this mix = mix-S1TC5 sample for sample to 34.08 s (the last room second differs at
about -42 dB, the standalone end calibration).

## Every move, checked at 5 fps (`build/qa-s1-s2-C5/moves/move-*.jpg`, `moves-all.jpg`)
| Move | Time | Every frame has | Verdict |
|---|---|---|---|
| A, line 1 travel (03b, 1.25) | 0.45 to 2.75 | his face throughout, her face from the third frame | composed, pass |
| D, line 2 travel (06Rb, 1.20) | 9.55 to 12.35 | her face throughout, his head and earbud | pass |
| G3, the push (09g, 1.00 to 1.05) | 17.40 to 19.05 | both faces, his full figure | pass |
| J, the tilt (10c, 1.20) | 24.40 to 26.30 | the hands, his finger in her grip (the story object) | pass |
| K, the pull (11c, 1.04 to 1.00) | 28.90 to 31.10 | him at the door, her head and the button | pass |
| S2b, the reach tilt (02a, 1.10) | 37.45 to 40.10 | her face and her reaching arm, the tablets | pass |
The C4 travel that passed through junk framing (G4, him to her at 1.30: a glass rim, his leg, the bed edge) is gone.

## Mummy faces, smile check at phone size
03b worried (in), 05b effort (in), 06Rb pleading (in), 08b embarrassed (in), 09g/09q worried and small (in), 08a shame
(in), 13a sad (in, the ending), S2 02a/04a/04b strain and giving up (in), S2 05b sad (in). Out: 03a (reads as a smile),
07c (frightened), 13b (smiles).

## QA (`build/qa-s1test-C5/`, `build/qa-s1-s2-C5/`, `build/qa-s1test-C5-size/`)
- s1-test-C5 35.90 s both streams; s1-s2-C5 47.97 s video / 47.99 s audio; 1080x1920, 30 fps. Black 0, flash 0, dropout
  0, no digital silence (the end fade is 1 s of room). Under 1.2 s: only the hit insert (1.09).
- Cut strips clean, no crossfades. Freeze flags: 04c under "Be.. be..", her try, the wide hold (G4, flap below the
  detector), 08a's shame hold, 13a's end hold, S2d and S2f: still drawings, no blinks yet.
- Size: G3/G4 Beta 0.75 to 0.79 FAIL: the round-20b art itself draws him that tall (Sourabh asked for this wide two-shot,
  and it is the widest the drawing allows); S1-05b face 0.26 (0.01 over). Everything else passes.
- Taste, honest: **7.5/10** for Scene 1, **6.5** for Scene 2 (unchanged pictures). Weak: (1) his wide look still draws
  him 0.75 of the height and her face small (0.13 of the width) in it; (2) no blinks anywhere, and the end hold on 13a is
  a 3 s still; (3) the fall's middle frames are soft.

## For the 2:27 PM redraw list (from these notes)
- A sad, resigned (not smiling) medium face of her for the end of Scene 1 (replaces 13b).
- Her reaction after the floor hit: a small flinch, then shame (eyes dropping to the floor, lips pressed, brows raised in
  the middle, no fear) (replaces 07c; 08b stands in).
- A wider S1-09g/09q with him at most half the frame height and her face larger (the two-shot he asked for).

---

# Scene 1, version C4 (2026-11-04): `render/s1-test-C4.mp4` (37.70 s), joined `render/s1-s3-C4.mp4` (77.46 s); C3 kept

Sourabh on C3's S1-09r: "after it falls, give some time, focus and a little zoom on the boy's face, make him a little
angry, and then he looks at mom and says 'Haan bhai, aa raha hoon'." New art round 20b (`board/chatgpt/fall-fix/
beta-09r-faces.png`, 2x2) and the finger-release in-betweens (`board/chatgpt/mouths-s1/E1-finger-release.png`).
Rebuild: `build/s1test_all.sh C4`; the whole chain: `build/s1s3c_all.sh`.

## What changed from C3
| Shot | In | Len | Plate | Framing / move | Size (start / end) | Beat |
|---|---|---|---|---|---|---|
| G2 | 16.05 | 1.25 | S1-07c | 1.00, still | Mummy 0.46 / 0.23 | her startled face (as C3) |
| G3 | 17.30 | 1.80 | S1-09g (cell 1) | **push 1.00 to 1.30** toward his face, 17.40 to 18.95, power2.inOut (Sourabh's ask) | Beta 0.75 / 0.16 -> 0.84 / 0.21 **FAIL** | he glares down at the box and tablets, a little angry; room only |
| G4 | 19.10 | 3.35 | S1-09q (cell 2) + lip flap | cut at the same 1.30 framing (only his head changes, room registered: 798 inliers); held on his face, then the travel to her 21.05 to 22.20 | Beta 0.84 / 0.21 FAIL; Mummy 0.25 / 0.16 at the landing | he looks toward her: "Haan bhai, aa raha hoon!" (19.60) on his face, flapping; on "Yahan toh roz ka yahi hai" the camera travels to her |
| H | 22.45 | 1.50 | S1-08a | 1.00, still | Mummy 0.38 / 0.20 | her shame in the room after his line |
| J | 23.95 | 4.95 | S1-10c, then S1-10r2..r8 | the C3 tilt (his arm to her grip, 1.20), then still | insert | the grip through his whole line 4 (button 24.27), then the **drawn release** in the silence: 27.05, 27.32, 27.55, 27.75, 27.95, 28.18, 28.45 (holds 8 to 6 frames, 1.4 s, slow), her fingers curled on the air above the button, held 0.45 s; J2 (10e) dropped |
| K to N | 28.90 | | as C3 +2.4 s | | as C3 | the door 29.15, the pats 33.20 to 34.05, the half smile to 37.70 |
Audio (`cues-S1TC4.json`, same takes): C3 + 1.0 s before line 3 (the look) + 0.8 s more room after it + 0.6 s for the
release; line 3 at 19.60, line 4 24.46, door 29.15. -14.7 LUFS, true peak -2.4 dBTP (MP4 -1.7). Whisper: every word of
lines 1 to 4 in dry, mix, mono and phone. The joined mix `mix-S1S3C4.wav` (77.46 s) = mix-S1TC4 to 34.08 s (the last
room second differs at about -42 dB, the standalone end calibration); Scenes 2 and 3 reuse the C picture 2.85 s later
than with C2 (`qa_s1test.py s1-s3-C4`).

## Notes on the new art
- **The round-20b 2x2 is not "about half the frame":** measured on the drawn plate he is 0.75 of the frame height (head to
  sneakers), 0.84 at the 1.30 push Sourabh asked for. G3 and G4 fail the half rule; I kept them because the push and the
  face are his explicit ask for this beat. A redraw with him smaller would satisfy both.
- **Lip flap** (`build/fall/make_beta_look.py`, `video-lip/mouths/S1-09q/`): cell 2 is the plate; cells 3 ("aa") and 4
  ("oo") hold the head a little lower and turned, so each mouth is placed by a translation search that matches the face
  around the mouth (nose, cheeks, chin; mouth masked), then pasted as a feathered ellipse. States
  (`states/beta-3-haan-bhai-D1.json`): closed = cell 2, open = cell 3, round = cell 4, **slight = cell 4** (a 55 % blend
  of cell 3 over cell 2 showed a doubled lip line). So three drawn mouths, a true closed state. Strip every 2nd frame at
  full size (`build/qa-s1test-C4/mouth-strip-09q.jpg`): clean, no seam, closed between the phrases.
- **Release** (`build/fall/make_release.py`): the cells are aligned on the whole frame at half size (the lamp and rail are
  out of focus, too few features alone; 23 to 65 inliers, scale 0.99), only the hand regions pasted over S1-10c, x4
  upscale. **Order 1, 2, 3, 4, 5, 6, 7, 8, not the brief's 1, 2, 3, 5, 4:** on the aligned frames cell 4's hand is lower,
  nearer her fingers, than cell 5's, so 5 before 4 made his hand bounce. Strip (`release-strip.jpg`): one hand each,
  five fingers where they show, no doubling (no crossfades anywhere).
- Pats unchanged (pat poses refused on the free plan).

## QA (`build/qa-s1test-C4/`, `build/qa-s1-s3-C4/`, `build/qa-s1test-C4-size/`)
- 1080x1920, 30 fps; s1-test-C4 37.70 s both streams; s1-s3-C4 77.43 s video / 77.46 s audio. Black 0, flash 0, dropout
  0, no digital silence; under 1.2 s only the hit insert (1.09).
- Every cut strip clean (`cuts-new.jpg`: 17.30, 19.10, 22.45, 28.90): the 09g to 09q cut changes only his head.
- Freeze flags: 04c under "Be.. be..", her try, G4 on his face (the flap patch is below the detector), H, the half smile.
- Size: G3/G4 Beta FAIL (above), S1-05b face 0.26 (as before); everything else passes.
- Taste, honest: **7.5/10** for Scene 1. The fall is an accident of her reach, his look and the push give "Haan bhai" its
  irritation, he speaks on screen for the first time with a moving mouth, and the release is a real slow slip in the
  silence. Weak: his frame is too big for the half rule (the art), the slight mouth reuses "oo", and the middle fall
  frames are soft.

---

# Scene 1, version C3 (2026-11-04): `render/s1-test-C3.mp4`, joined `render/s1-s3-C3.mp4` (C, C2 and their joins kept)

Sourabh on C2: the plate push is "perfect now" (kept); (a) "the medicine falling by mistake while she tries to tell him to
sit is not conveyed" (S1-07a showed the box already falling far from her hand); (b) Beta should LOOK at the fall,
irritated, not angry, then say "Haan bhai, aa raha hoon! Yahan toh roz ka yahi hai." New art: board/CHANGES.md round 20
(`board/chatgpt/fall-fix/`). Rebuild: `bash projects/everyday-ai-totli-zabaan-hi/build/s1test_all.sh C3` (Scene 1),
the whole chain incl. the joined file: `build/s1s3c_all.sh`.

## The fall, as drawn in-betweens (`build/fall/assemble_fall.py` -> `board/ekonte/S1-07f1..f8.png`)
The 4x2 in-between grid's cells are cut (gutters trimmed), aligned to cell 1 on the TRAY (plate, bowl, glass, tray edge;
similarity, RANSAC on SIFT at 2x: 205 to 298 inliers, scale 1.00 to 1.03, rotation under 1.3 degrees), and only her
forearm and hand and the box and tablets are pasted over one fixed plate (cell 1), feathered. All eight frames are cut to
the same 9:16 window and upscaled x4 like the other panels. First try pasted the grid's arm onto the start key S1-07k1:
the keys are a different crop and redraw (cells cover only x 0.11 to 1.0 of the key at 1.44x), so the sleeve stepped
and a gutter line showed at the left edge; the keys k1/k2 are therefore not used as frames (the grid's frame 1 and 8 are
the same poses, in the grid's own drawing, so nothing jumps between frames). Note: the round-20 tray has no blister strip
(04a/b/c have one), small.

## Audio (`cues-S1TC3.json`, `mix-S1TC3.wav`, 35.30 s; same takes, no word cut)
C2 plus **+0.2 s between the knock and the floor hit** (base 12.30: the box tips off the edge on screen) and **+0.25 s
after the hit** (base 14.10: her startled face and his look before line 3); everything from line 3 on is +0.45 s. New
foley: `media/sfx/hook-v3/fx-pillbox-rattle.wav` (tablets rattling in the plastic box as it tips: adafdf 523697, CC0,
0.26 s, HP 400 / LP 6 kHz) at 14.57, A-27. Knock 14.48 (her hand on the box), the floor hit 14.96. -14.7 LUFS, true peak
-2.4 dBTP (MP4 -1.7). Whisper: every word of lines 1 to 4 in dry, mix, mono and phone. The joined mix
(`cues-S1S3C3.json` -> `mix-S1S3C3.wav`, 75.06 s) equals mix-S1TC3 sample for sample to 34.08 s; its last 1.2 s of
Scene 1 room differs at -42 dB RMS (the standalone file's end calibration), inaudible, and the joined file is the one used.

## The cut (C3 changes only the stretch from line 2's end to his line 3; the rest is C2 +0.45 s)
| Shot | In | Len | Plate | Framing | Move | Size start / end | Beat |
|---|---|---|---|---|---|---|---|
| D | 9.40 | 4.15 | S1-06Rb | as C2 | travel his earbud to her | Mummy 0.53 / 0.16 to 0.23 | line 2, lands on her open hand toward him (her intention) |
| F | 13.55 | 1.41 | S1-07f1..f8 | 1.00 | still; the frames change on twos: f2 14.20, f3 14.33, f4 14.46, f5 14.56, f6 14.66, f7 14.76, f8 14.86 | insert | her hand slides beside the box (rustle 14.23), hits it (knock 14.48), it tips (rattle 14.57) off the tray edge: 0.76 s of drawn motion |
| G | 14.96 | 1.09 | S1-07Fa, 07Fb at 15.30 | 1.00 | still | insert | THE HIT, hard cut on the land |
| G2 | 16.05 | 1.25 | S1-07c | 1.00 | still | Mummy 0.46 / face 0.23; his back foreground | her startled, then embarrassed face, room only |
| G3 | 17.30 | 1.30 | S1-09r | 1.00 | still | **Beta 0.77 / 0.15: FAIL**; Mummy 0.27 / 0.17 | he looks down at the box and the tablets at his sneakers, irritated; room only |
| I | 18.60 | 1.35 | S1-09M | 1.20 | travel him to her 18.75 to 19.85 | Beta 0.55 / 0.16; Mummy 0.29 / 0.16 at the end | back on his phone: "Haan bhai, aa raha hoon!" starts on him, lands on her |
| H | 19.95 | 2.20 | S1-08a | 1.00 | still | Mummy 0.38 / 0.20 | her shame: "Yahan toh roz ka yahi hai" over her bowed face, then 1 s of room |
| J to N | 22.15 | | as C2 | | | as C2 | the button, the grip, the door (26.75), the pats (30.80 to 31.65), the half smile to 35.30 |
**Deviation from the brief, and why:** the brief asked for line 3 to start on him in S1-09r and travel to her there.
S1-09r is a full-figure plate: he is 0.77 of the frame height at drawn framing (fails the half rule before any zoom, and
a travel needs 1.10 to 1.25). So S1-09r holds still for his look (1.3 s, room only, flagged FAIL), and line 3 starts on
him in S1-09M (back on his phone, 0.55) with the C2 travel to her. Reads as: he looks at the mess, then turns back to his
call. A wider S1-09r (him at most half the height) would let the look and the travel be one shot.
Shot count from line 2 to line 3: 6 (was 4 in C2); 08b (her glance) is dropped, 08a carries the shame.

## QA (`build/qa-s1test-C3/`, `build/qa-s1-s3-C3/`, `build/qa-s1test-C3-size/`)
- s1-test-C3: 1080x1920, 30 fps, 35.30 s both streams; s1-s3-C3: 75.03 s video / 75.06 s audio. Black 0, flash 0,
  dropout 0, no digital silence. Under 1.2 s: only the hit insert (1.09); F's drawn frames change every 3 to 4 frames
  by design (a played sequence inside one 1.41 s shot).
- Cut strips: every change a clean hard cut, no crossfade, so no double hands; `fall-strip.jpg` (every frame 14.10 to
  15.10): the hand slides, meets the box, the box tips over the edge, tablets spill, then the floor.
- Freeze flags: 04c under "Be.. be.." (5.10 to 6.70), her try (flap below the detector), the shame hold (19.97 to 22.17),
  the half smile. S1-09r and S1-07c are 1.3 / 1.25 s, below the 1.5 s detector, but they are still drawings too.
- Lip flap: unchanged from C2 (same take and timing, 5.55).
- Size: S1-09r FAIL (0.77, above); S1-05b face 0.26 (0.01 over, drawn framing) as before; all else pass.
- Continuity: the box is on the tray in D (06Rb) and F, gone from the tray in 07c, 09r, 09M, 08a; the tablets and box at
  his sneakers in 09r match the floor shot.
- Taste, honest: **7/10** for Scene 1 now: the fall reads as an accident of her reach (the hand meets the box, it tips),
  and his look before "Haan bhai" gives his line its meaning. Weak: the look is a full-figure plate (too big, still), the
  fall frames are softer than the panels around them (the grid's 300 px cells), and 09r to 09M is a jump in his pose
  (phone at his chest in both, but his head goes from down at the floor to down at the phone, a hard cut).

## Needs new drawings (add to the earlier lists)
- S1-09r redrawn wider (him at most half the frame height, the floor mess and her face in frame) so his look and line 3's
  travel can be one shot.
- The fall cells at full panel resolution (or the keys and in-betweens drawn on one plate) if the soft middle frames show.

---

# Scenes 2 and 3, version C (2026-11-04): `render/s2-s3-C.mp4`, joined `render/s1-s3-C.mp4`

Sourabh on Scene 1 C: "looks better than before, around 70 %... transition is better now". Scenes 2 and 3 are built in the
same pattern with existing drawings only: drawn framing (no zoom-in crops), his two lines start on him and the camera
travels to her inside the line (zoom 1.25, the least that gives travel room), then holds her; camera otherwise still;
straight cuts; one dissolve (the time cut). S3-06 (him rushing out) is cut. The joined file = `s1-test-C2.mp4` (Scene 1
with the plate-push fix below) + `s2-s3-C.mp4`, on ONE mix, so the room runs across both joins.
Rebuild everything: `bash projects/everyday-ai-totli-zabaan-hi/build/s1s3c_all.sh` (Scene 1 C2, the joined mix, the
Scenes 2 and 3 picture `build/make_hf_s2s3c.py` -> `video-s2s3-C/`, the join, QA, size tables).

## Audio (one mix, `audio-s1-test/cues-S1S3C.json` from `build_cues_s1s3C.py`, `mix-S1S3C.wav`, 74.61 s)
Same takes, no word cut, no music. 0 to 34.85 is sample for sample `mix-S1TC2.wav` (null test max diff 0.0). Beds: longer
cuts of the same street and fan recordings (`media/sfx/s2-s3/amb-street-base-80.wav`, `fan-air-s1s3-long.wav`: first
samples identical to the old 58 s / 59.4 s files, fan forward then the same recording reversed, nothing looped; recipe
appended to `media/sfx/s2-s3/make_stems.sh`). Scene 2 keeps its own timing. Scene 3 gaps (cues-A base time, inserted):
| Base | Gap | Why |
|---|---|---|
| 38.95 | +0.25 | the spill shot holds 1.3 s before the door |
| 40.65 | +2.00 | inside "Ohho, Mummy! Phir gira diya?" only the towel dabs move: the line plays whole on the travel, her face holds about 0.9 s after it, then he dabs |
| 43.00 | +1.00 | after the second low-battery chirp: room for the cord tilt to land on the plug pull |
| 43.70 | +0.65 | the pulled plug holds 1.2 s before his charger |
| 44.35 | +1.20 | her face after he took the bell's plug, before he goes |
| 54.40 | +1.40 | after "Haan haan, bye!", before the switch: her face as she stops |
Plus one harder pat under her call (on "ba", 66.52, `fx-pat-1`). The dark room after the switch runs 3.6 s (front door
71.71, his bike 72.26), no end fade: Scene 4 follows. Levels: Scene 2 -25.8 LUFS, Scene 3 -17.8, whole -16.0 LUFS,
true peak -2.4 dBTP (final level is set on the joined reel). Whisper hears "Ohho, Mummy! Phir gira diya?" in dry, mix,
mono and phone; "Haan haan, bye!" in mix, mono and phone ("bAI" = bye); the dry pass catches the tail of her cut-off
"bai" in its window and hears "haan bhai". Phone sim: b5 +29.8 dB, m2 +26.1, b7 +30.2 over the rest.
**Music** (Sourabh picks): Scene 2 is the natural entry, soft from her reach (34.85) or on the giving up (42.25); keep
it under Scene 3's spill and lines very low or out; a hard stop on the light switch (71.01), the dark room in room
sound only.

## The cut (joined seconds; s2-s3-C.mp4 time = joined - 34.85)
Size: height / face width as for Scene 1 (`build/qa-s2-s3-C-size/size.json`); first and last frame of each shot.
| Shot | In | Len | Plate | Start framing | End framing | Move | Size start | Size end | Beat / line |
|---|---|---|---|---|---|---|---|---|---|
| S2a | 34.85 | 1.35 | S2-01b | 1.00 | same | still | insert (her hand, floor) | insert | her hand over the edge (34.95) |
| S2b | 36.20 | 3.15 | S2-02a | 1.10, her face and shoulder | 1.10, down her arm to the tablets | tilt 36.40 to 39.05 (extra move 1) | Mummy 0.54 / 0.13 | 0.54 / 0.13 | the reach, strain, the rail (37.70) |
| S2c | 39.35 | 1.40 | S2-03b | 1.00 | same | still | insert (fingertips, tablet) | insert | a few cm short (breath 39.50, nail tick 40.05) |
| S2d | 40.75 | 1.50 | S2-04a | 1.00 | same | still | Mummy 0.49 / 0.12 | same | once more: breath held (40.80) |
| S2e | 42.25 | 1.25 | S2-04b | 1.00 | same | still | 0.51 / 0.12 | same | the effort gives out (cut on the exhale) |
| S2f | 43.50 | 3.44 | S2-05b | 1.00 | same | still | 0.29 / 0.16 | same | lies back, hand on her chest: the ma, room only |
| S3a | 46.94 | 1.21 | S3-01b | 1.00 | same | still | 0.43 / 0.20 | same | she tries to drink (lift 47.20) |
| S3b | 48.15 | 1.30 | S3-02a | 1.00 | same | still | insert (the spill) | insert | tip 48.20, the glass on the rim 48.68 |
| S3c | 49.45 | 3.35 | S3-03a | 1.25, on him in the doorway, phone in hand (her out of frame) | 1.25, down-left: her in bed left, him top right | pan+tilt 49.80 to 51.90 | Beta 0.50 / 0.12 | Beta 0.50 / 0.12, Mummy 0.34 / 0.15 | door 49.45; "Ohho, Mummy! Phir gira diya?" 49.67 to 51.90; holds her 0.9 s |
| S3d | 52.80 | 1.30 | S3-03b | 1.00 | same | still | Beta 0.38 / 0.10, Mummy 0.27 / 0.12 | same | dabs 52.85, 53.95, the glass back empty 54.10 |
| S3e | 54.10 | 1.25 | S3-04a | 1.00 | same | still | insert (his phone, 2 %) | insert | chirps 54.30, 54.77 |
| S3f | 55.35 | 3.55 | S3-05 tall plate, 05b at 56.45, 05c at 57.68 | 05a framing (rail, bell cord) | 05c (charger in, plug on the tile) | the cord tilt 55.40 to 56.45 (extra move 2, the reasoned move), cuts on the plug and the charger | insert | insert | the plug pull 56.45, his charger 57.68 |
| S3g | 58.90 | 3.60 | S3-07a, dissolve to 07b 60.20 to 61.60 | 1.00 | same | still, light-only dissolve | Mummy 0.27 / 0.12 | same | her face after the plug; he goes (59.60, off screen); dusk to night, the far dog |
| S3h | 62.50 | 1.25 | S3-08a | 1.00 | same | still | Beta 0.40 / 0.10, Mummy 0.27 / 0.12 | same | he is back, dressed (62.55) |
| S3i | 63.75 | 1.55 | S3-09a | 1.00 | same | still | insert (socket) | insert | his phone off the cable (63.75): the bell's plug stays on the floor |
| S3j | 65.30 | 3.13 | S3-10a, 10b at 66.52 | 1.00 | same | still, cut on the hard pat | Mummy 0.44 / 0.25 | same | her call held: pat, "Be.. ba..", hard pat, "bai.. bai.." |
| S3k | 68.43 | 2.58 | S3-08b | 1.25, on him at the door, phone | 1.25, down-left: her in bed, him top right | pan+tilt 68.50 to 70.55 | Beta 0.47 / 0.11 | Beta 0.48 / 0.11, Mummy 0.34 / 0.15 | "Haan haan, bye!" 68.46 over her cut-off "bai"; 1.7 s on her |
| S3l | 71.01 | 3.60 | S3-11c | 1.00 | same | still | Mummy back of head foreground 0.62 | same | the light off (hard cut on the switch): dark room, empty doorway, the dead bell; front door, bike |
Moves: Scene 2 one (the reach tilt); Scene 3 his two lines + the cord tilt. Grade: Scene 1's after-the-door dim/cool
grade is held at full through Scene 2 (seamless join) and lifts on the hard cut into Scene 3 (a new beat, the evening).
**Size verdict:** all pass (S2b was 0.59 at 1.20, so its tilt is at 1.10 now, 0.54). S3j's face 0.25 is at the limit.
Scene 1 C2's 05b face 0.26 still misses by 0.01 (drawn framing).

## QA (`build/qa-s2-s3-C/`, `build/qa-s1-s3-C/`)
- s2-s3-C: 1080x1920, 30 fps, 39.77 s; s1-s3-C: 74.60 s video / 74.61 s audio. Black 0, flash 0, dropout 0, no digital
  silence; nothing under 1.2 s except the hit insert (1.09). The join is 0.017 s late (Scene 1 C2 is 1046 frames for
  34.85 s): under a frame.
- Cut strips (`cut-*.jpg`, `cuts-all.jpg`): every change a clean hard cut; the one dissolve (07a to 07b) changes only
  the light; no pose crossfade anywhere, so no double hands.
- Freeze flags (joined): Scene 2 once more (40.77 to 42.27) and the ma (43.53 to 46.97), 07a and the time cut (58.93 to
  62.53, the light dissolve is below the detector), the socket insert (63.77 to 65.33), 10b under her "bai.. bai.."
  (66.57 to 68.47), the dark room (71.03 to the end). Still holds with no blink or breath drawn.
- Also checked at full size: the tilt's hand-over to S1-05b's panel at 56.45 (`qa-s1-s3-C/cut-56.45-tilt.jpg`: plate and 05b match, the hand eases to rest, no jump); the 07a to 07b dissolve midpoint (`qa-s1-s3-C/diss-07-mid.png`: only the window goes dark, no doubled edges on her, the lamp or the fan); her C2 lip flap (`qa-s1test-C2/mouth-strip-C2.jpg`, 6.65 to 9.15: same four mouths, true closed between and after).
- Scene 2 length: kept at 12.1 s (Codex suggested 8 to 9 s): its breaths and foley are approved takes with fixed spacing, and the giving-up and the ma need the time; trimming would mean cutting room between her breaths.
- Continuity checked on the sheets: glass upright before the spill, on its side in 03a, back upright and empty from 03b;
  wet patch on the blanket from 07a; bell plug on the tile from 05c, still there in 09a; home clothes before the time
  cut, party shirt after; night windows from 07b.
- Taste, honest: **6.5/10** for Scenes 2 and 3. Scene 2 reads as one slow failure (reach, short, once more, gives up,
  lies back) with a long ma; the two lines now open on him and land on her. Weak below.

## Beats that need new drawings (after the cap resets)
1. Two-shots wide enough for travel (about 1.4x wider than 9:16) for "Ohho, Mummy!" (S3-03a) and "bye" (S3-08b), so the
   camera can go from him centred to her centred; today she lands at the left edge at 0.15 of the width.
2. Mouths: no Beta mouth set for S3-03a or S3-08b (his drawn face sits still under both lines); her call (S3-10a/10b)
   has no mouth set either (her mouth is drawn open, still under "Be.. ba.. bai.. bai..").
3. Her face close enough to read after "Phir gira diya?" and after the plug (today the master S3-03a and S3-07a, face
   0.12 to 0.15), and her stopping mid-word on "bye" (S3-08b's drawn face is closed and neutral).
4. Blinks for every hold (S2f, S3g, S3j, S3l), and the reach as moving drawings (in-betweens of her arm and fingers).

## The 3 biggest weaknesses (Scenes 2 and 3)
1. **Her reactions land small:** both line travels end on a master where her face is 0.15 of the width; the "after the
   plug" hold is the 07a master. The emotion is carried by timing and room sound, not by a readable face.
2. **Nothing moves inside the holds:** no blink, breath or mouth (his two lines, her call); Scene 2 is still pictures
   with one 1.10 tilt.
3. **The bye beat is thin:** "Haan haan, bye!" is 0.9 s over a 2 s travel, her "stopping" is not drawn, and the light-off
   cut jumps from the room master (him at the door) to her back in the dark; it reads, but the moment he leaves is a cut,
   not seen.

## Scene 1 C2 (2026-11-04): `render/s1-test-C2.mp4` (C kept)
Sourabh: the plate push under "Khana kyun nahi kha rahi ho aap?" was not conveyed. C2 changes only shot B: **S1-04a**
(her hand on the plate rim) 3.25 to 4.20 (0.95 s), a **hard cut to S1-04b** (the plate moved, wiggle marks painted out)
exactly on a new steel-plate slide (`media/sfx/hook-v3/fx-plate-scrape-c2.wav`: MeanRaccoon 844755 "steel plate
dragging", CC0, 6.12 to 6.48 s, 0.36 s, its attack and first steady scrape, HP 200 / LP 6.5 kHz; A-18, phone A-24.6),
held 0.9 s, then **S1-04c** (her hand pats the bed) on the pat (5.10), held under "Be.. be..". Audio `cues-S1TC2.json` =
C + 0.5 s before the scrape + 0.45 s after it (same takes); everything after moves +0.95 s (her try 5.55, line 2 9.40,
the hit 14.76, line 3 18.15, line 4 22.21, door 26.30, pats 30.35 to 31.20), 34.85 s. Cut strips (`build/qa-s1test-C2/
cut-03.25`, `cut-04.20`, `cut-05.10`) show the room and his legs registered across 04a/04b/04c, only the plate and her
hand change. QA as C (black/flash/dropout 0; -14.7 LUFS; true peak -1.7 dBTP in the MP4). Rebuild:
`bash projects/everyday-ai-totli-zabaan-hi/build/s1test_all.sh C2`.

---

# Scene 1, version C (2026-11-04): `render/s1-test-C.mp4`

Sourabh on A2/B2: (1) "we completely removed the focus from the son when he is speaking... start from the son speaking,
then slowly turn the camera towards the mom"; (2) "the frame is too big". C: every plate at its DRAWN framing (crop 1.00;
the leg/hand inserts 04 and 07a 1.06 as before, 12b 1.04). Each of Beta's four lines starts on him and the camera travels
to her in ONE eased move (power2.inOut, no cut) inside the least zoom that gives room (1.20 to 1.25: the ekonte panels are
already 9:16, so zoom is the only travel room). All earlier files kept.
Rebuild: `bash projects/everyday-ai-totli-zabaan-hi/build/s1test_all.sh C`; size table:
`lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/size_s1test.py C` (writes
`build/qa-s1test-C-size/`: size.json, size-sheet.jpg with the boxes drawn on the rendered first/last frames).

## Audio (same takes, no word cut, no music): pass 2 plus two gaps for the landings
`audio-s1-test/cues-S1TC.json` = pass-2 gaps plus **+0.6 s after line 1** (base 2.6: the travel lands, she holds) and
**+0.8 s after line 2** (base 11.84: her face after "Kuch samajh nahi aa raha!", then her reach). Everything after moves
1.4 s: hit 13.81, room 1.4 s, line 3 17.20 to 19.72, 1.0 s room, button 21.07, line 4 21.26 to 23.76, 1.5 s, door 25.35,
pats 29.40 / 29.82 / 30.25, room runs on to 33.90 (30 ms end). -14.7 LUFS, true peak -2.3 dBTP (MP4 -14.8 / -2.3).
Silence after the hit -45.8 LUFS (fan and wash). Whisper hears every word of lines 1 to 4 in dry, mix, mono and phone;
phone sim voice over the rest +28.7 to +34.5 dB. **Music** (later): the two options stand, quiet entry at the door (25.35,
Codex) or on the half smile (30.90, Opus); his lines, the spill and the shame stay unscored.

## The cut
Sizes: height = head to lowest visible body / frame height; face = face width / frame width; first / last frame of the
shot, from hand-marked boxes pushed through the real framing (`size.json`). Pass: height <= 0.55, face <= 0.25.
| Shot | In | Len | Plate | Start framing | End framing | Move | Size start | Size end | Beat / line |
|---|---|---|---|---|---|---|---|---|---|
| A | 0.00 | 3.25 | S1-03a | 1.25, on him (her face out of frame bottom-left) | 1.25, down-left: her in bed left, him top right (both in) | pan+tilt 0.45 to 2.75 | Beta 0.51 / 0.14 | Beta 0.51 / 0.14, Mummy 0.31 / 0.15 | line 1 "Khana kyun... Dawai bhi khaani hai!", lands as it ends, 0.5 s hold |
| B | 3.25 | 2.50 | S1-04b, 04c cut at 4.15 | 1.06 | same | still | insert (her hand, his legs) | insert | her push (3.70), the pat held under "Be.. be.." |
| C | 5.75 | 2.70 | S1-05b + lip flap | 1.00 | same | still | Mummy 0.43 / **0.26** | 0.43 / **0.26** | her try, cut on the first "bai" (5.78) |
| D | 8.45 | 4.15 | S1-06Rb | 1.20, on his head, earbud and lit phone (her face at the left edge) | 1.20, left: her face and open hand, his shoulder right | pan+tilt 8.60 to 11.40 | Mummy 0.53 / 0.16; Beta back-of-head foreground 1.0 | Mummy 0.53 / 0.23 | line 2, lands on "kya bol rahi ho?", holds her through "Kuch samajh nahi aa raha!" + 0.2 s |
| F | 12.60 | 1.21 | S1-07a | 1.06 | same | still | insert | insert | her reach (13.28), the knock (13.53) |
| G | 13.81 | 1.09 | S1-07Fa, 07Fb cut at 14.15 | 1.00 | same | still | insert (floor, his shoes) | insert | THE HIT |
| H | 14.90 | 2.30 | S1-08a | 1.00 | same | still | Mummy 0.38 / 0.20 | 0.38 / 0.20 | her shame, room only |
| I | 17.20 | 2.35 | S1-09M | 1.20, on him (phone, earbud, button held out; her face just in at the left edge) | 1.20, down-left: her left, him top right | pan+tilt 17.35 to 19.40 | Beta 0.55 / 0.16 | Beta 0.55 / 0.16, Mummy 0.29 / 0.16 | line 3 "Haan bhai, aa raha hoon! Yahan toh roz ka yahi hai" |
| I2 | 19.55 | 1.20 | S1-08b | 1.00 | same | still (cut, same side) | Mummy 0.36 / 0.20 | 0.36 / 0.20 | cut to her on "yahi hai", 1 s room |
| J | 20.75 | 3.15 | S1-10c | 1.20, his arm top right | 1.20, down-left to her fingers round his finger | tilt 21.20 to 23.10 | insert (hands) | insert | line 4 (button 21.07), grip held through the line |
| J2 | 23.90 | 1.20 | S1-10e | 1.00 | same | still | insert | insert | released in silence |
| K | 25.10 | 2.20 | S1-11c | 1.04 | 1.00 | pull (extra move 1) | Beta 0.40; Mummy back of head foreground 0.62 | Beta 0.38 | door 25.35, he goes |
| M | 27.30 | 1.80 | S1-13a | 1.00 | same | still | Mummy 0.41 / 0.14 | 0.41 / 0.14 | her look after him |
| L | 29.10 | 1.80 | S1-12b | 1.04 | same | still | insert | insert | the three pats |
| N | 30.90 | 3.00 | S1-13b | 1.00 | same | still | Mummy 0.41 / 0.14 | 0.41 / 0.14 | the half smile; room runs on |
Moves: 4 line travels (A, D, I, J) + 1 other (K pull). Grade: dim/cool/desaturate from the door (25.35) to 31.9.
**Size verdict:** every character shot passes the half-frame rule except **C (S1-05b) face 0.26**, a 0.01 miss at the
plate's own drawn framing (no crop to undo; it is the drawing). I (09M) Beta is at the limit (0.55). D's Beta and K's
Mummy are over-the-shoulder backs in the foreground (no face), not close-ups. No shot is cropped in (largest zoom 1.25,
only for travel room).

## Beats that need a new two-person drawing (after the cap resets)
1. **Line 2** (D): his FACE speaking and hers in one plate. Today it starts over his shoulder (back of head, earbud,
   phone): his mouth is never seen. S1-06a/06b have his face and the new mouth set, but no Mummy, and he is 0.62 of the
   frame height at drawn framing (fails the rule), so they are not used.
2. **Line 4** (J): him bending over her, finger in her grip, his face in frame. Today it is a hands-only tilt.
3. **Line 1 and line 3 mouths** (A, I): S1-03a and S1-09M have no mouth set (M6 not sent), so his drawn OPEN mouth sits
   still under 2.3 s of speech while his face is on screen (0.14 to 0.16 of the width). Flap them when M6 lands
   (builder: add the panel to `MOUTH_LINES`).
4. **Wider plates for every travel** (A, D, I, J): a two-shot drawn about 1.4x wider than 9:16 would let the camera go
   from him centred to her centred at 1.00 zoom. With 9:16 plates the travel is only 20 to 25 % of the frame and ends
   with her at the left edge, not centred.
5. **The half smile** (N): at drawn framing in the top shot her face is 0.14 of the width; a medium drawing (her face,
   hand with the button and the patted place, figure under half the frame) would give the peak back its weight.
Also still waiting (earlier list): finger-release in-betweens, pat up/down poses, blinks.

## QA (build/qa-s1test-C/)
- 1080x1920, 30 fps, H.264 + AAC 48 kHz stereo, 33.90 s both streams. Black 0, flash 0 (flicker scan), dropout 0,
  `silencedetect` nothing. Nothing under 1.2 s except the hit insert (1.09).
- Freeze flags: B 4.17 to 5.77 (the held pat insert), C 5.77 to 8.47 (flap patch below the 0.003 threshold; the strip
  shows it moves), H 14.9 to 17.2 (the still shame hold), N 31.67 to the end. Still holds with no blink or breath drawn.
- Cuts: all 16 strips (`cut-*.jpg`, `cuts-all.jpg`) clean hard cuts; no crossfades in C, so no midpoints to check.
- Mouth strip (`mouth-strip-C.jpg`, every 2nd frame 5.70 to 8.20 at full size): her visemes (now with the placed ee):
  closed, slight, open, ee distinct; true closed between the two "bai" and after; no seam or colour step.
  Beta: no flap anywhere in C (see beats 1 to 3).
- Continuity: the pill box is on the tray in A, B, C, D (before the hit) and gone in H, I, I2 (S1-09M checked: plate,
  glass, strip only); he holds the button out in I, it is in her palm from J.
- Taste, honest: **6.5/10.** Better than A2/B2 on his note: every line now opens on him and the room is never cropped;
  the grammar (him, then the slow turn to her) reads four times. Weaker: the landings are small.

## The 3 biggest weaknesses
1. **The travels are short and land small:** 9:16 plates leave only 20 to 25 % of travel, and in the masters (A, I) her
   face lands at the left edge at 0.15 of the width, so her hurt is not readable at the landing; the cut to 08b (I2) and
   the inserts carry it instead.
2. **He never speaks on screen with a moving mouth:** A and I hold a drawn open mouth still; D and J never show his face.
3. **Still holds without life, and the peak is small:** B, C, H, N have no blink or breath, and the half smile is a top
   shot at drawn framing (face 0.14 of the width).

---

# Scene 1 emotion test, pass 2 (2026-11-04): `render/s1-test-A2.mp4`, `render/s1-test-B2.mp4`

Pass 2 applies the Opus (A 5, B 6.5) and Codex (A 6, B 7) notes (`review/s1-test/`) to BOTH versions. A2 keeps a gentle
push on every shot; B2 keeps the still camera, plus A's 1.00 to 1.04 push on frame 0 (B's frozen opening was its weakest
moment). Same audio in both (`audio-s1-test/mix-S1TA2.wav` = `mix-S1TB2.wav`), 32.50 s, -14.8 LUFS, true peak -2.2 dBTP.
No music. Pass 1 files are kept (`s1-test-A.mp4`, `s1-test-B.mp4`, `video-s1test-A/`, `video-s1test-B/`).
Rebuild: `bash projects/everyday-ai-totli-zabaan-hi/build/s1test_all.sh A2 B2`.

**Not in this pass (image cap hit, no new drawings today):** finger-release in-betweens, pat up/down poses, blink eyes,
and Beta's S1-06a mouths (folder has the face crop, no mouth states yet). Breath skipped: a torso-only scale needs a
matte, and a whole-frame scale moves the room. When they land: Beta flap needs only the four PNGs in
`video-lip/mouths/S1-06a/` (the builder picks them up and flaps D0 on `states/beta-2-ab-kya-D1.json`); in-betweens and
blinks need a new layer per shot in `_p2()`.

## Audio, pass 2 (same takes, no word cut)
| Change | Mix s | Note |
|---|---|---|
| his first word at 0.15 (was 0.50) | 0.15 | the question is the first sound; line 1 ends 2.44 |
| 1.4 s of room after the hit (was 2.4) | 13.85 to 15.80 | "Haan bhai" at 15.80 |
| NEW 1.0 s of room after "Yahan toh roz ka yahi hai" | 18.32 to 19.35 | she absorbs being called a daily chore (Codex) |
| button 19.67, line 4 19.86 to 22.36 | | unchanged spacing |
| 1.5 s after "Nurse didi aa jayengi" (was 1.0) | 22.36 to 23.95 | the release lands in silence, then he walks |
| door creak 23.95 | | |
| 4.05 s from the door to the first pat (was 1.5) | 23.95 to 28.00 | he is let to leave, then her look, then the pats 28.00, 28.42, 28.85 |
| no end fade (30 ms only) | 32.50 | room runs on into Scene 2 |
Silence after the hit -46 LUFS (fan and wash, never digital). Whisper hears every word of lines 1 to 4 in dry, mix, mono
and phone; her try reads "ba ba" as always. **Music** (Sourabh picks it later): Codex wants a sparse, quiet entry at the
door (now 23.95), leaving the pats audible; Opus wants the piano to enter on the half smile (now 29.50). Both keep the
spill, the shame and his lines unscored.

## The cut, pass 2 (same shots in A2 and B2; the Move column differs)
| Shot | In | Length | Panel | Crop | A2 move | B2 move | Beat | Research rule (B2) | vs pass 1 |
|---|---|---|---|---|---|---|---|---|---|
| A | 0.00 | 2.60 | S1-06Ra | 1.45 | 1.00 to 1.04 | 1.00 to 1.04 | frame 0: her searching eyes on him, his phone lit bottom right, his hair at the edge | 11 hook; 5 | closer (1.30 to 1.45); his earbud is out of frame (it and her full face cannot both fit) |
| B | 2.60 | 2.55 | S1-04b, 04c at 3.55 (cut) | 1.06 | 1.00 to 1.03 | still | push 3.10, then the pat held while she says "Be.. be.." (4.00 to 4.61) | 2; 3; 10 | held to 5.15 so "sit with me" reads (was 1.25 s) |
| C | 5.15 | 2.60 | S1-05b + **lip flap** | 1.35 | 1.00 to 1.03 | still | cut on her first "bai" (5.19); pat 2 at 6.05 | 3; cut on her word | closer: eyes, mouth, reaching arm, less ceiling; mouths 5.20 to 5.67 and 6.47 to 6.93, closed between and after |
| D0 | 7.75 | 1.25 | S1-06a | 1.35 | 1.00 to 1.03 | still | him: "Ab kya chahiye aapko?" (no flap yet) | 5; 6 | NEW in A2 (B had it) |
| D | 9.00 | 2.20 | S1-05c | 1.60 | 1.00 to 1.03 | still | back to her before "Kya be-be" | 5 L-cut | A2 drops 06Rb (one setup fewer) |
| F | 11.20 | 1.21 | S1-07a | 1.06 | 1.00 to 1.04 | still | reach, knock 12.13 | 4 | |
| G | 12.41 | 1.09 | S1-07Fa, 07Fb at 12.75 | 1.00 | 1.00 to 1.04 | still | THE HIT | 4; 10 | |
| H | 13.50 | 5.85 | S1-08a | 1.70 | 1.00 to 1.04 (whole shot) | **1.00 to 1.025 from 18.23 to 19.35** | ONE hold: 1.95 s room, his whole call on her face, 1 s room | 3; 9; 5; 8 | A2 drops 08b (unbroken); B2's push begins on "Yahan toh" and settles in the silence |
| J | 19.35 | 3.15 | S1-10c | 1.04 | 1.00 to 1.04 | still | her fingers stay round his finger through his whole line 4 | 2; 3 | was 2.05 s; release no longer under his line |
| J2 | 22.50 | 1.20 | S1-10e | 1.30 | 1.00 to 1.02 | still | released, in silence | 2; 10 | a cut until the in-betweens exist |
| K | 23.70 | 2.20 | S1-11c | 1.00 | pull 1.04 to 1.00 | still | he opens the door (23.95) and goes | 6; 3 | 2.2 s (was 1.25) |
| M | 25.90 | 1.80 | S1-13a | 2.20 | 1.00 to 1.03 | still | her look after him (room only) | 9 second ma; 6 | moved before the pats; closer |
| L | 27.70 | 1.80 | S1-12b | 1.04 | 1.00 to 1.03 | still | she pats the empty place | 6; 8 | now after her look |
| N | 29.50 | 3.00 | S1-13b | 1.55 | 1.00 to 1.02 | still | the half smile: her face, her hand with the button, the patted place | 3; 7 (peak at a medium) | 3 s (was 4.65), wider so the hand and place show (Codex) |

Grade (both): dims, cools and desaturates from the door (23.95) to 30.50, opacity overlays.

## QA, pass 2
- Specs (both): 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 32.50 s; black 0, flash 0, dropout 0; `silencedetect`
  nothing; every cut strip (`build/qa-s1test-A2/`, `-B2/`) a clean hard cut; nothing under 1.2 s but the hit (1.09).
- Freeze: A2 none. B2 flags its still shots (3.57 to 5.17, 5.17 to 7.77, 9.0 to 11.2, 13.5 to 18.33, 19.37 to 22.5,
  30.27 to the end): still holds with no blink or breath drawn, so under the reel-qa rule they are frozen frames under
  speech. C (5.17 to 7.77) is flagged although her mouth flaps: the mouth patch is too small a change for the 0.003
  threshold; the strip check below confirms it moves.
- Lip flap (C, both): checked every 2nd frame at full size, 5.12 to 7.12: four distinct mouths (closed, slight, round,
  open), a true closed state between the two bai and after, no seam, edge or colour step around the patch, registered on
  the drawn face through A2's push. Her mouth stays closed under his line from 7.0.
- No crossfades in either cut (every pose change is a cut on an action or sound), so no double hands or faces.
- **Scores (honest): A2 6.5/10, B2 7/10.** Better: "sit with me" now reads (the pat held under her "Be.. be.."), her try
  is close enough to see the effort, the unbroken shame hold with 1 s of silence after his worst line, the grip held
  under his whole line and released in silence, his exit given time. Still weak: (1) no blinks or breath, so B2's still
  holds feel dead and A2's pushes do the "alive" work instead; (2) the release is a cut from grip to empty hand (no
  in-betweens) and the pats play over one still hand; (3) his D0 line has no flap yet, and the close crops stay soft
  (1.6 to 2.2x from the x3 upscales).

---

# Scene 1 emotion test, A and B (2026-11-03/04)

Sourabh on v2 (`render/s1-s3-v2.mp4`): "too fast, no emotion... not focusing on the face... like in a train". Both
versions plan the picture by HER reactions, not by who speaks: he gets short shots, she gets long ones. Scene 1 only.

- **A** `render/s1-test-A.mp4` (30.25 s): the coordinator's brief (gentle push on every shot, her face under all his
  lines).
- **B** `render/s1-test-B.mp4` (33.00 s): the same audio re-timing and story beats, cut by
  `docs/research/camera-and-cutting.md` "Rules for our reels" (camera still, two slow pushes, an L-cut, long holds).

Both: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo. **No music** (room sound only; the hook track is chosen later).
**No lip flap yet** (the mouth sets are coming: every panel is its own layer with an empty mouth layer, see Rebuild).

## Rebuild (one command)
`bash projects/everyday-ai-totli-zabaan-hi/build/s1test_all.sh [A] [B]` (NOWHISPER=1 skips the Whisper pass):
audio cues and mix, picture export, HyperFrames lint and render, technical QA.
- Audio: `audio-s1-test/build_cues_s1test.py A|B` writes `cues-S1TA/B.json` from `audio-s1-s3/cues-A.json` (v3f);
  `audio-s1-test/mix_s1test.py` is `mix_s1s3.py` with one change (the street calibration window when the glass sweep
  sits before frame 0). Outputs `mix-S1TA/B.wav`, `events-*`, `qa-*`, `stems-*`, `run-S1TA/B.log`.
- Picture: `build/make_hf_s1test.py A|B` (`SHOTS_A`, `SHOTS_B`, `RULES_B`, `WIGGLE`) writes `video-s1test-A/` and
  `video-s1test-B/` (separate HyperFrames projects; v2's `video/` untouched). QA: `build/qa_s1test.py A|B` writes
  `build/qa-s1test-A/B/` (qa.json, 2 fps sheets, an 18-frame strip at every cut). Shot logs `build/s1-test-A/B-shots.json`.
- Lip flap hook: `mouth_layers()` in `make_hf_s1test.py` returns '' now; it fills the `<panel id>-m` layer when
  `video-lip/mouths/<panel>/` lands. Faces that would flap: A none of his (he is never front-on), her try (C, S1-05b) in
  both; B also D0 (S1-06a, his "Ab kya chahiye aapko?"). Her listening faces keep the drawn closed lips.

## The audio (same in A and B, same takes, no word cut, no re-voicing)
| Change | Where (mix s) | Why |
|---|---|---|
| no dive: line 1 close from its first word (through-glass chain removed), street only as the window wash from frame 0, far road / crows / scooter removed, fan up from frame 0 | 0.00 | her face is on screen from frame 0; his first word stays at 0.50 |
| G1 +2.4 s gap | after 14.00 (hit tails out by 13.85) | 3.0 s of room only after the tablets settle (13.85 to 16.80), the room still dipped 5 dB; "Haan bhai" now 16.80 |
| no pause before "Yahan toh roz ka yahi hai" | 18.23 | his rush against her stillness |
| G2 +1.0 s gap | after "Nurse didi aa jayengi" (ends 22.36) | her empty hand, then he walks; door creak 23.45 (was 20.05) |
| G3 +1.1 s gap | between the door and her first pat | pats 24.95, 25.37, 25.80 |
| end hold | to 30.25 (A) / 33.00 (B) | about 6.8 s (A) / 9.5 s (B) of room after the door; end fade 0.6 s |
| fan rattle fades out 20.6 to 22.8 | | its 19.6 s source ends at 23.0 (no loop) |

Measures (both): -14.8 LUFS integrated, true peak -2.3 dBTP in the MP4. The silence after the hit sits at -46 LUFS
(fan and wash, never digital silence; `silencedetect -45 dB, 1 s` finds nothing). Whisper (dry, mix, mono, phone)
hears every word of lines 1 to 4; her "Be.. be.. bai.. bai.." loops "ba ba" as it always has (Whisper's failure on
her non-words, not a dropout). Phone sim: every line 32 to 35 dB over the rest.

## Version A (the brief)
| Shot | In | Length | Panel | Crop | Move | Join | Beat | vs v2 |
|---|---|---|---|---|---|---|---|---|
| A | 0.00 | 2.80 | S1-06Ra | 1.30 | push 1.00 to 1.04 | (frame 0) | her face, his earbud and phone: line 1 | dive S1-01/02 and S1-03a dropped; opens on her face |
| B | 2.80 | 1.25 | S1-04b, 04c at 3.55 (cut) | 1.06 | 1.00 to 1.03 | cut | her push (3.10), her pat (3.55) | 04a dropped; wiggle marks painted out; cut on the pat (a dissolve showed two hands) |
| C | 4.05 | 3.70 | S1-05b | 1.18 | 1.00 to 1.04 | cut | her try: Be.. be.. bai.. bai.. | as v2 |
| D | 7.75 | 2.20 | S1-05c | 1.60 | 1.00 to 1.03 | cut | her face, close: Ab kya chahiye aapko? Kya be-be | replaces S1-06a (him) |
| E | 9.95 | 1.25 | S1-06Rb | 1.22 | 1.00 to 1.04 | cut | her face, her open hand to him: kya bol rahi ho? Kuch samajh nahi aa raha! | 06Rb restored (v2 had 06Ra) |
| F | 11.20 | 1.21 | S1-07a | 1.06 | 1.00 to 1.04 | cut | her reach, the knock 12.13 | wiggle marks painted out |
| G | 12.41 | 1.09 | S1-07Fa, 07Fb at 12.75 (cut) | 1.00 | 1.00 to 1.04 | hard cut | THE HIT | 07Fa marks painted out; bounce is a cut (crossfade showed two boxes) |
| H | 13.50 | 4.65 | S1-08a | **1.70** | 1.00 to 1.04 | cut | her shame: 3.3 s room only, then "Haan bhai, aa raha hoon" | 1.20 s in v2; head and shoulders now |
| I | 18.15 | 1.20 | S1-08b | 1.30 (clearly wider than H, so the cut is a new size, not a hop) | 1.00 to 1.02 | cut | she looks up: "Yahan toh roz ka yahi hai" | replaces S1-09b and S1-09M (him) |
| J | 19.35 | 2.05 | S1-10c | 1.04 | 1.00 to 1.05 | cut | her fingers hold his finger; button 19.67 | 5 poses in 1.85 s became 1 pose held 2.05 s |
| J2 | 21.40 | 1.80 | S1-10e | 1.30 | 1.00 to 1.03 | cut in | released: her empty hand, "Nurse didi aa jayengi" | every dissolve 10c/10d/10e showed two hands, so a cut in |
| K | 23.20 | 1.25 | S1-11c | 1.00 | pull 1.05 to 1.00 | cut | he goes, door 23.45 | 11b dropped |
| L | 24.45 | 1.90 | S1-12b | 1.04 | 1.00 to 1.04 | cut | the three pats on the empty bed | marks painted out; 12a dropped (a/b moved the button) |
| M | 26.35 | 1.75 | S1-13a | 1.75 | 1.00 to 1.04 | cut | her waiting look | restored |
| N | 28.10 | 2.15 | S1-13b | **2.50** | 1.00 to 1.02, settles 29.30 | cut in | the half smile, close on her face, tray out of frame | top shot reframed |

Grade (both versions): from the door (23.45) to the half smile the room dims (black 14 %), cools (blue multiply) and
loses about 22 % colour, opacity-only overlays (a CSS filter tween first rendered fully grey frames; replaced).
Joins in A: straight cuts. The brief allowed 0.15 to 0.2 s dissolves; I built them first and their midpoints laid a
plate or a hand over her face, so A uses straight cuts too.

**A, QA:** specs pass (30.27 s video / 30.25 s audio); black 0, flash 0, dropout 0, freeze 0; every cut strip clean
(no double exposure); no shot under 1.2 s except the hit insert (1.09). After the hit (13.50 to 30.25) every shot is hers: her face 9.75 s, her hands
5.75 s, her back 1.25 s; he is never on screen.
**A, taste: 6/10.** The shame hold and the closer faces work; the constant small pushes still read slightly
"slideshow", and the 1.2 s cut to 08b breaks the shame hold just before his worst line.

## Version B (research rules)
| Shot | In | Length | Panel | Crop | Move | Join | Beat | Research rule |
|---|---|---|---|---|---|---|---|---|
| A | 0.00 | 2.80 | S1-06Ra | 1.30 | still | (frame 0) | her face, his earbud and phone: line 1 | 11 hook conflict in 3 s; 5 his line over her face; 8 still |
| B | 2.80 | 1.25 | S1-04b, 04c at 3.55 (cut) | 1.06 | still | cut | her push, her pat | 3 hook beat; 2 new thought; 10 straight cut |
| C | 4.05 | 3.70 | S1-05b | 1.18 | still | cut | her try | 3 emotional dialogue 3 to 5 s; 8 still |
| D0 | 7.75 | 1.25 | S1-06a | 1.35 | still | cut | him, first words only: "Ab kya chahiye aapko?" | 5 show him for the first words; 6 his single |
| D | 9.00 | 2.20 | S1-05c | 1.60 | still | cut | her face as his line goes on: "Kya be-be, kya bol rahi ho? Kuch samajh nahi aa raha!" | 5 L-cut, the mimicry lands on her; 3 plain talk |
| F | 11.20 | 1.21 | S1-07a | 1.06 | still | cut | her reach, knock | 4 quick before the hurt; 6 insert |
| G | 12.41 | 1.09 | S1-07Fa, 07Fb at 12.75 (cut) | 1.00 | still | hard cut | THE HIT | 4 quick before the hurt; 10 hard cut |
| H | 13.50 | **5.85** | S1-08a | 1.70 | **push 1 of 2**: 1.00 to 1.03 over 5.85 s, eased | cut | LONG HOLD: shame, 3.3 s ma, then his whole phone line on her face | 3 long hold; 9 ma; 5; 8 move on a realisation |
| J | 19.35 | 2.05 | S1-10c | 1.04 | still | cut | her fingers hold his | 2 new thought; 6 insert |
| J2 | 21.40 | 1.80 | S1-10e | 1.30 | still | cut in | released | 2 new thought; 10 straight cut |
| K | 23.20 | 1.25 | S1-11c | 1.00 | still | cut | he goes, door 23.45 | 6 the unseen angle (her back) saved for his exit |
| L | 24.45 | 1.90 | S1-12b | 1.04 | still | cut | the pats | 6 insert reused; 8 still |
| M | 26.35 | 2.00 | S1-13a | 1.90 | still | cut | her waiting look | 3 plain beat; 6 top shot (small wide) |
| N | 28.35 | **4.65** | S1-13b | 2.50 | **push 2 of 2**: 1.00 to 1.03 over 3.5 s, then still | cut in | the half smile | 3 emotional hold; 7 the one close-up at the peak; 8 move on a realisation |

Setups (rule 6): her single over his shoulder (A, used once: E dropped), the foot-of-bed side view of her (C, D, H
at three sizes), his single (D0), inserts (B, F, G, J, J2, L), her back (K), the top shot (M, N). 2 of 14 shots move
(rule 12 limit: a third). 13a to 13b was first a 10-frame pose crossfade inside one hold (rule 10); its midpoint
showed two faces, so it is a cut in, and the second long hold is 4.65 s, not 6.

**B, QA:** specs pass (33.00 s); black 0, flash 0, dropout 0; every cut strip clean. `freezedetect` flags the still
shots by design (0 to 2.8, 4.07 to 7.77, 9.0 to 11.2, 19.37 to 23.2): under the research rule the picture should stay
alive with blinks and breath, and we have none drawn, so these are true frozen frames under speech until the lip flap
(C, D0) and any blink layers arrive. After the hit (13.50 to 33.00) every shot is hers: her face 12.5 s,
her hands 5.75 s, her back 1.25 s.
**B, taste: 6.5/10.** The 5.85 s shame hold with his whole call over her bowed face is the strongest moment in either
version; the cut to him for "Ab kya chahiye" makes the mimicry land harder on her. Still pictures under speech feel
dead without blinks or flap.

Cut-ins (both): 13a to 13b (and A's 08a to 08b) were first a 13 to 15 % size step that read as a jump cut at full
size; 13b is now 2.5x (from 1.75/1.9x) and 08b 1.3x (from 1.7x), so each cut is a decisive new size. The cost: at 2.5x
the empty mattress beside her is mostly out of frame (13a still shows it).

## A vs B: what differs
- Camera: A pushes on every shot (2 to 5 %); B is still except two eased 3 % pushes (shame, half smile).
- Line 2: A stays on her (05c, then 06Rb with her open hand); B shows him for "Ab kya chahiye aapko?" (06a), then
  cuts to her (05c) for the mimicry and drops 06Rb.
- Shame: A holds 4.65 s then cuts to her look-up (08b) on "Yahan toh roz ka yahi hai"; B holds one 5.85 s shot.
- Ending: A 13a 1.75 s, half smile 2.15 s, ends 30.25; B 13a 2.0 s, half smile 4.65 s, ends 33.00.
- Same in both: audio timing (gaps, no music), the frame-0 face, the hit, the finger beat, the door, the pats, the
  grade, straight cuts, the paint-outs.

## Still weak (both)
1. **No life inside the shots:** no lip flap, blinks or breath; B's still holds are frozen frames under speech.
2. **Softness in the close crops:** 05c (1.6x), 08a (1.7x), 13b (2.1x) are enlarged from the x3 upscales (about 0.8
   source px per output px); fine on a phone, soft at full size. Real close panels would fix it (Opus: 4 to 6 new
   close drawings).
3. **The hand beat is two poses and a cut:** the button handover (10a) and his finger sliding out (10d) are dropped
   because every dissolve between the drawn poses shows two hands; a smooth release needs drawn in-betweens. The push
   and pat (04b to 04c) and the box bounce are also cuts on action for the same reason.
4. Small: a tiny mark tick stays beside her fingertip in S1-06Rb (used in A only); the S1-05b pat mark is outside the
   crop; S1-12b's 1.9 s still hand under three pat sounds reads as sound without motion.
