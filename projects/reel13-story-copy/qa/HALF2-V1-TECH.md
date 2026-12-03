# Second half v1: audio and technical QA (AUDIO+TECH reviewer, 2026-12-02)

Render: `s456anim/out/s456-step2-v1.mp4` (48.5 s, 1455 frames: Scene 4 0 to 21.43, Scene 5 21.43 to 30.5, Scene 6
30.5 to 48.5) and its join inside `media/full/FULL-v1.mp4` (128.5 s) at 80.0. Skills: `reel-qa`, `sound-mix`. Times are
half time; reel time in FULL-v1 = half + 80.0. Frames are 0-based at 30 fps (half frames). Evidence (temporary,
rebuildable from the frame numbers):
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel13/95e2efe6-2c29-4a68-9848-7f31c9249516/scratchpad/`
(`m/41.png`, `m/44.png`, `m/61a.png`, `m/61b.png`, `m/61c.png`: the mouth every frame with a green bar where the voice
stem is on and its dB; `diss63.png` and `d1350.png`: the 44.7 dissolve; `f62.png`: the two-shot; `knob.png`: S5-01 with
gamma lifted; `s44blink.png`; `sheet1.jpg`, `sheet2.jpg`: 2 fps sheets).

I cannot listen. Every sound finding is measured (stems, LUFS, band levels), so Sourabh's ear is the final check.

**Verdict: FAIL** (1 critical, 3 major, 10 minor, no MISMATCH). The file itself is clean (no black, frozen, flash or
dropout frames, audio sample-aligned, speech level equal to the first half, every SFX on its picture, every mouth
closed in the silences). It fails on: the boy's tiffin closing between Scene 6's close and the two-shot (a continuity
break, the visual reviewer's call on the drawing), a double exposure of both faces in the dissolve to the deep wide,
the placeholder music resting under the boy's crying line (the same fault the first half just had bridged), and
FULL-v1 being already out of date (it joins the old 80 s first half; the first half is now v3, 81.0 s).

## Issues (ranked)

| # | Time half (frames) | Sev | Category | What is wrong | Exact fix | Who |
|---|---|---|---|---|---|---|
| 1 | 42.57 (1277) to the end | **critical** (continuity, by the rubric) | continuity across a cut | In S6-01 the boy's dabba is OPEN, he is mid-meal with a bite in his hand and the lid lies flat left of it (to 42.53). One cut later, in the two-shot (62) and the whole deep wide (63), the same dabba is CLOSED with its lid on and no lid on the cloth (`f62.png`). Nothing on screen closes it. | Redraw S6-02a and S6-02b with the dabba open (golden parathas and aloo, a piece missing), lid flat on the cloth to its left, as in 61. If the reference beat needs his hands either side of the box, keep that with the box open. | drawing (visual reviewer owns the call) |
| 2 | FULL-v1 80.0 to 128.5 | **major** | build / pipeline | FULL-v1 (16:19) is built from `HALF1-v2.mp4` (80.0 s) and `FULL-mix.wav` (14:06, made from the OLD first-half mix). The first half is now `HALF1-v3.mp4`, **81.0 s**, with a rebuilt `HALF1-mix.wav` (15:57): the music bridges at 67.2 to 68.85 and 75.15 to 76.35 and the +1.0 s hold. Measured: FULL-mix vs today's HALF1-mix differ from 66 s on (-37 to -26 dB rms). `sound/half2/build_half2.py` hard-codes `H1DUR = 80.0` (line 34): its music read continues from the old 80.0 position and its Scene 3 kitchen tail (rain, burner, sizzle) is the v2 one. `join_full.py` defaults to HALF1-v2 and puts its white fade at 80.0. A plain re-join with v3 would put a 1 s jump in the music at the join. | `build_half2.py`: `H1DUR = 81.0`, rebuild the music continuation and the kitchen tail from the v3 `build_half1.py` state (its own "music rebuild error vs half1 music last 1 s" check must read below -60 dB again), rebuild `FULL-mix.wav` (129.5 s). `join_full.py`: pass `HALF1-v3`, fade at `81.0 - 4/30`. Then FULL-v2. Every half-2 time in this report stays the same; reel times become half + 81.0. | sound + build |
| 3 | 44.63 to 45.13 (1339 to 1353) | **major** | transition | The 24-frame dissolve from S6-02a into the zoomed S6-02b is a double exposure: two boys and two bullies for about half a second, four eyes and two heads on each (`diss63.png`, frames 1342 to 1350). The two plates do not register: different head sizes and places, a window in 02a where 02b has a green wall, different kids behind. | Do not dissolve two different drawings of the same faces. Either (a) start the pull back on 02a and hard cut to 02b inside the move at matched framing (the cut hides in the motion, as the reference's single move), or (b) scale and offset 02b so both heads sit on 02a's heads and keep the dissolve to 4 frames. (a) is safer. | build |
| 4 | 40.2 to 40.9 (also 31.4 to 32.1, 22.4 to 23.0) | **major** (his named rule) | music continuity | The placeholder track rests under the key crying line: at 40.2 to 40.9 ("phir bhi aap") the music stem falls from -33 to -49 dB (16 dB, 14.6 dB under its running level), 4 dB under the room bed in 300 Hz to 4 kHz, then re-enters +23 dB at 41.0. The mix envelope is flat there: it is the track's own rest, exactly what `HALF1-FIX2` bridged in Scene 3 (68.0, 75.5). Two more: 31.4 to 32.1 (10 dB down, at the bed, right before line 1) and 22.4 to 23.0 at the cut to the kitchen (5 to 8 dB under the burner for 1 s), followed by a +19 dB entry in 0.2 s at 23.2 (-38.5 to -19.8 dB) on the arms sliding out. On a listen the first two may read as "the music stops" at the two saddest moments. | The same pad bridge as `build_half1.py` (a held copy of the chord sounding before the rest, about 3 dB under it, crossfaded in under the decay and out under the next chord) at 39.9 to 41.1 and 31.2 to 32.3. For 22.4 to 23.2: bridge it too and let the new phrase's gain rise over 0.5 s or land on the 23.77 cut. Then re-measure: no dip over 6 dB under the running level, music over the bed wherever no SFX hits. For the real score: no rest under 31 to 32.5 or 39.8 to 41.2. | sound |
| 5 | 44.7 to 46.3 (1341 to 1390) | minor | resolution | The start of the dolly back runs 02b at zoom 2.6: the frame is visibly soft and blocky (faces smeared, `d1350.png`) right after the crisp 62. It sharpens as it pulls back. | Upscale S6-02b 2x (the HD plate route used for the other shots) before the zoom, or start the pull back at a zoom of 1.8 or less (fix #3 option (a) makes this easy). | build |
| 6 | 30.5 to 42.57 | minor | everything moves / continuity | The ceiling fan is fully in frame at the top of S6-01 for 12 s and does not turn, while the same room's fan turns in 41, 43 and 62 just before and after. Confirms builder weak spot 3. | The S2-04 fix-2 treatment (a soft blur disc in the fan's own plane over the clean ceiling), or reframe so the fan is out. | build |
| 7 | 40.97 to 41.23 (1229 to 1237) | minor | lip sync | Line 3 "itni": the mouth opens in the 3-frame voice dip (40.97 to 41.03, -38 to -46 dB) and is closed for 5 frames under the loudest part (41.07 to 41.23, -7 to -10 dB). About a 3-frame slip, visible as a closed mouth on "it-". | Move the open (frames 1229 to 1231) 3 frames later (1232 to 1235) and close 1229 to 1231. | drawing (seq timing) |
| 8 | 40.03 to 40.17 (1201 to 1205) | minor | mouth in silence | The planned shaky in-breath parts his lips for 5 frames, but the voice stem is silent there (-79 to -84 dB). A mouth moving with no sound. | Add a soft in-breath from the take's own breaths at 40.0 (about -30 dB, close, dry), or close the mouth. | sound (preferred) |
| 9 | 36.17 to 36.37 (1085 to 1091) | minor | lip sync (phone size) | Line 2 "Mummy": one small open on "Mu" (36.10 to 36.13), then closed 7 frames under -11 dB voice (likely the hummed "mm"), then a small open on "-my". At phone size the word reads as almost closed. | Optional: hold the "Mu" open 2 frames longer (to 36.20). | drawing |
| 10 | 8.47, 8.63, 8.80 (254, 259, 264) | minor | motion | Confirms builder weak spot 2: the lid lift is three steps on 5s (frame steps 16, 17, 12 grey levels). The lid sound (peak 8.50) lands on the first step, so sync is fine; the move itself is stepped. The lid crack in 41 is one step at 7.50 on the seal sound (weak spot 1): acceptable. | One in-between at 8.55 (lid a half up) if a drawing is cheap. | drawing |
| 11 | 21.43 to 22.0 (643 to 660) | minor | SFX on picture | In S5-01 a small blue flame is already burning before her hand turns the knob (`knob.png`); at 22.0 it jumps up. The sound plays a valve opening from 21.15 and an ignition at 22.0, which says "lit from nothing". | Cheapest: replace the ignition with a gas turn-up whoosh (no igniter tick) on 22.0. Or start the shot with no flame (drawing). | sound |
| 12 | FULL-v1 0 to 80.0 | minor | encode | The join re-encodes `HALF1-v2.mp4` (already H.264) at crf 18: PSNR Y 36.2 dB against the half file over the first 80 s. A second generation on the dark kitchen and the rain. | Join from the halves' frame sources, or at crf 12 to 14 with `-tune animation`; or render the full reel in one pass from the step builds. | build |
| 13 | whole | minor | loudness | HALF2 -15.2 LUFS (quiet hesitation and end tail), FULL-v1 -14.8 LUFS, true peak -1.7 dBTP, LRA 10.8. In spec for a check join. Pre-limiter peak +0.93 dBFS at 39.06 (2.8 dB over, rule at most 3). | On the final master (after the ending is planned): two-pass loudnorm to -14, linear. | sound (final) |
| 14 | 6.2 to 7.2 | minor | music in the hesitation | The planned lowering (the reference's biggest drop) plus a quiet spot in the track: at 6.4 to 6.6 and 7.2 the music is 3 to 5 dB under the room bed (300 Hz to 4 kHz). It is the brief's "lower, not silence", but on a phone it may vanish for a moment. | Listen; if it vanishes, lift the floor 2 dB there. | sound (his ear) |

## Builder's weak spots (`V1-REPORT.md` "Open"), confirmed and ranked

| Builder # | Confirmed | Rank here |
|---|---|---|
| 3. 61 fan still | yes, fully in frame for 12 s | #6, minor (the most visible of the six) |
| 2. 42 lid lift 3 drawings, big step 8.63 | yes, steps at 8.47, 8.63, 8.80 | #10, minor |
| 4. 44 smile does not grow; hand swap; subtle chew | the smile stays the same small closed smile after 21.35 (`m/44.png`); the face change 04a to 04b happens inside closed eyes (`s44blink.png`), head angle changes there, which the rule allows | minor, visual reviewer |
| 5. 51 fingers do not roll with the knob | the knob turn is tiny (whole-frame change 0.27 at 22.0); the flame jump carries it | #11 is the bigger issue in that shot |
| 1. 41 lid crack one step | yes, at 7.50 on the seal sound | acceptable |
| 6. 43 bully head larger in ib1 | inside the fast turn (13.0 to 13.33, three steps on 5s); not measurable at my resolution | visual reviewer |

Not on the builder's list: #1 (closed tiffin), #3 (double exposure), #4 (music rests), #2 (stale full join).

## Scripted results

| Check | Result |
|---|---|
| ffprobe | Half: 1080x1920, H.264, 30 fps, 1455 frames, AAC 48 kHz stereo, 48.500 s both. Full: 3855 frames, 128.500 s both. PASS |
| Audio vs mix | Half audio vs `HALF2-mix.wav`: lag 0, difference -49.6 dB (AAC). Full vs `FULL-mix.wav`: lag 0, -54.3 dB. `FULL-mix[80:]` = `HALF2-mix` (-99 dB). PASS (but see #2: FULL-mix is the old first half) |
| Full picture vs halves | 80 to 128.5 = the half 2 file (PSNR min 41.7, avg 44.7, re-encode only). 0 to 80 = HALF1-v2 (avg 37.9; only the last 3 frames differ = the planned white fade). |
| ebur128 | Half -15.2 LUFS, LRA 11.7, TP -1.7. Full -14.8 LUFS, LRA 10.8, TP -1.7. PASS (#13) |
| Speech per scene (voice stem) | S4 -11.2, S6 -11.2 LUFS (first half -11.2 / -11.23 / -11.3). PASS |
| blackdetect (d 0.2, pix_th 0.10) | none in half or full. PASS |
| freezedetect (n 0.003, d 1.5) | none in half or full (the 5.4 to 7.3 hesitation still has the fan and dust). PASS |
| silencedetect (-45 dB, 1 s) | none; the beds stay under the end tail. PASS |
| flicker_scan | 0 flash frames (half 1455, full 3855). PASS |
| dropout_scan | half 0 suspects; full 2 (2158, 2159 = the boy's designed blink in Scene 3, known). PASS |
| check_framing | "ok (all camera scales <= 1.1)" (python-built shots; it does not see 63's 2.6 zoom, checked by eye: #5). No text or overlay in the half. |
| Click scan (8 kHz+ transients vs local median, every stem) | every hit traces to a consonant (voice), a cue (lid, knob, chimta, chew) or a sparrow chirp (amb). No unexplained click; none at 21.43, 30.5 or the 80.0 join. PASS |

## Music continuity (his rule: never drops, only lowers)

- One read of "At Rest" (placeholder) continues from the first half; no restart, no second track, no fade to
  silence until the planned end tail (45.6 to 48.5, equal power; the ending is not planned yet).
- The drawn envelope only lowers and rises slowly. The drops are the track's own rests (#4): 40.2 to 40.9 (16 dB,
  under the bed), 31.4 to 32.1 (10 dB), 22.4 to 23.0 (under the burner), plus the hesitation floor (#14).
- Music over the room bed (300 Hz to 4 kHz, 0.5 s): over it everywhere else, +4 to +16 dB, including under every line.

## Cuts and joins (detected)

| Join or cut | Detected | Note |
|---|---|---|
| 80.0 join (full) | half 1 last 4 frames 28 to 246 luma (79.90 to 80.00), half 2 246 down to 99 by 0.33 | matches the reference flash (ref 95.97 to 96.30: 18 to 244 in 5 frames, back to 99 in 0.3 s). Audio across: no click, momentary -23.5, -26.0, -26.9, -22.6 (the kitchen beds fade, the class comes in). PASS on FULL-v1; must be rebuilt at 81.0 (#2) |
| 41 > 42 | 4-frame dissolve 8.17 to 8.27 | clean |
| 42 > 43 | 4-frame dissolve 10.27 to 10.37 | clean |
| 43 > 44 | 4-frame dissolve 15.33 to 15.43 | clean |
| 44 > 51 | 6-frame dissolve 21.37 to 21.53 to the dark | clean; sound crossfade 21.33 to 21.53 |
| 51 > 52, 52 > 53 | soft dissolves at 23.73 to 23.87 and 26.43 to 26.53 (dark, small steps) | clean |
| 53 > 61 | 6-frame dissolve 30.43 to 30.60 back to the sun | clean; the clock tick at 30.49 inside the sound crossfade is a tick, not a click (scan clean) |
| 61 > 62 | 4-frame dissolve 42.53 to 42.63 | clean as a transition; continuity break (#1) |
| 62 > 63 | 24-frame dissolve from 44.63 | double exposure (#3), then the dolly back to 47.9 (frame steps up to 15 from the zoom: camera motion, smooth) |
| End | last frame the deep wide, luma 97, no card, music tail to silence by 48.5 | as decided (no ending yet) |

## Say-see sync

Mouths closed in every silence (the only exception is #8). Bully and boy mouths come from one set per shot.

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 0.83 to 3.94 | BULLY: Chal, dekhte hain aaj ka... | 41, his smirk face: big open on "Chal" 0.87 to 1.10, closed in the 1.37 to 1.53 gap, teeth "e" on "dekhte", open "hain" from 2.00 (1 frame early), closed 2.43 to 2.80, open "aaj" 2.83 to 3.27, "ka" 3.43 to 3.53, closing by 3.70 under the breathy trail | MATCH |
| 17.71 to 21.38 | BOY: Lagta hai aaj Mummy ne kuch alag tarah se banaya hai. | 44, 04b face (changed inside closed eyes 17.47 to 17.57): opens 17.70 with the voice, closed in the 17.93 to 18.07 dip and the 18.63 to 18.90 gap, closed in the 20.00 to 20.10 and 20.37 to 20.40 dips, closed from 21.37 | MATCH |
| 32.44 to 34.37 | BOY: Ab jala hua nahi lagta... | 61, eyes filling: opens 32.43, closed in the 32.83 dip, opens 2 frames early after the 33.90 to 34.00 dip, closed from 34.37 | MATCH |
| 35.42 to 36.60 (breath tail to 37.26) | BOY: Thank you, Mummy. | 61, wet eyes: opens 35.43; "Mummy" mostly closed (#9); lips press and tremble 36.63 to 36.80, eyes shut 36.8 to 37.6, a tear | MATCH (#9) |
| 38.20 to 42.20 | BOY: Aapko dikhta bhi nahi... phir bhi aap itni koshish karti ho. | 61, 01d crying face: opens 38.20, closed in the 38.50 dip, closed 39.57 to 40.27 (except #8), "phir" closed on the p, "aap" big open 40.67, "itni" slip (#7), closed in the 41.67 and 41.83 dips, closed from 42.20; he lifts the next bite 40.4 to 41.2 | MATCH (#7, #8) |

Phone-size note: in 44 and 61 the mouths are small (the open is about 30 to 40 px wide at 1080, 11 to 15 px on a
phone) but each syllable visibly changes shape (open, small, "o", closed), unlike the first half's v1 dots.

## SFX on picture

| Cue | Sound (peak) | Visual event | Offset |
|---|---|---|---|
| far crow (two caws) | 0.19, 0.34 | the room fading in from white | OK (atmosphere) |
| lid seal letting go | 7.50 (onset 7.41) | fingers tighten 7.3 to 7.4, lid crack step at 7.50 | 0 |
| third lid lift | 8.50 (onset 8.41) | first lift step 8.47 | +1 frame |
| bully's shirt | onset 13.01, peak 13.44 | sit-back steps 13.00, 13.17, 13.33 | OK |
| his chew (S4) | 16.52 to 17.5 | chew drawings 16.5 to 17.4 | OK |
| knob click | 21.88 | knob turn 21.8 to 22.0 (tiny) | OK |
| gas ignition | 22.0 | flame jumps up 22.0 | OK in time; wrong kind (#11) |
| arms slide out | no sound (written reason) | 22.3 to 23.0 | OK |
| chimta pinch | 28.50 | chimta at the edge 28.43 | OK |
| paratha lands | 29.65 (onset 29.65) | landing step 29.70, sizzle swell after | +1 frame |
| his chew (S6) | 30.82 to 31.76 | closed-mouth chew 30.5 to 32.2 | OK |
| eyes fill, shut, next bite | no sound (written reasons in REPORT) | 32.6 to 41.2 | OK |

## What is genuinely good (keep it)

- The file: no black, frozen, flash or dropout frames; audio exact to the mix; speech -11.2 LUFS in both scenes, the
  same as the first half; no clicks at any join.
- The 80.0 white flash copies the reference's shape almost frame for frame.
- Every mouth line on its words with closed silences; the bully's line is the cleanest sync in the reel so far.
- Every SFX within 1 frame of its picture; the hesitation stays empty and the lid seal lands in it.
- The music crosses the join as one read and the mix only lowers it.

## Top fixes in order

1. Redraw the two-shot and deep wide with the dabba open, lid flat left (#1, drawing).
2. Rebuild half 2 sound on the 81.0 s first half, then FULL-v2 (#2, sound + build).
3. Replace the 44.7 dissolve with a cut inside the pull back, and fix the 2.6 zoom softness with it (#3, #5, build).
4. Bridge the music rests at 40.2 to 40.9, 31.4 to 32.1 and 22.4 to 23.2 as in the first half (#4, sound).
5. The 61 fan blur disc; the "itni" open 3 frames later; a breath under the 40.0 lip part (#6, #7, #8).

**Score: 6.5/10.** The sync, the SFX and the file are at the first half's standard, and the cry lands on time. A
first-time viewer would still stay, but would see two boys melt into each other in the last shot, a dabba that closes
by itself, and on a listen the music falls away under "phir bhi aap", the line the reel is built for. Sourabh would
send it back for those three; with them fixed this half is an 8.
