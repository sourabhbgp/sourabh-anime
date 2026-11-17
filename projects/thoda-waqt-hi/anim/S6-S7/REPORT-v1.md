# Scenes 6 + 7 v1: homecoming and the kitchen ending (worker vid67, 2026-11-17)

`S6S7-v1.mp4` (24 fps) and `S6S7-v1-30fps.mp4`, 1080x1920 H.264 + AAC 48 kHz stereo, file = scene t -0.35 to 20.99
(21.33 s) on the APPROVED audio `audio/S6-S7/S6S7-FINAL-music.wav` (unchanged; timing.json v2: shorter laughs).
`S5S6-join-v1.mp4` = Scene 5 v2 (30 fps, file 9.35 to 12.0) + S6S7-v1-30fps, audio Scene 5's wav to its file 12.2 and
this file under a 0.2 s equal-gain crossfade (the two signals are identical there, per timing.json). Builder
`build_s6s7.py`, faces `faces/` (crops, make_jobs, fit, composite), QA `qa_s6s7.py` (`work/qa-S6S7-v1*/`), charts
`work/charts-v1.json`, timing `timing-v1.json`, page `watch.html`. Prep notes: `PREP.md`.

## The cut on the audio clock

| t | shot | camera | inside |
|---|---|---|---|
| -0.35 to 0.35 | dissolve from Scene 5 v2's own frames | | |
| 0 to 2.5 | S6-01 a > b | S1-07t's camera, push 1.00 > 1.08 to the gate | the walk dips through Scene 1's empty lane 1.42 to 1.67 (never two of him); the kneel-spot ring 1.5 |
| 2.5 (soft 6 fr) to 4.0 | S6-02 | push 1.00 > 1.04 | one held drawing |
| 4.0 (soft 8) to 6.6 | S6-03 | push 1.00 > 1.06 | "Mummy! Kahan ho?" |
| 6.6 (soft 8) to 9.2 | S6-04 a > b > c | push 1.00 > 1.06, then follows him right and in | smile swap inside a blink 7.29; the turn b > c a hard cut inside a second blink 8.38 (no double image) |
| 9.2 (soft 8) to 12.6 | S7-01 a > b | push 1.00 > 1.06 | "Dho liye!"; a > b a hard cut on the action at 10.65 (halfway between the reach 10.4 and the ladle tap 10.9: a 3-frame cross showed two faces and two arms, rejected); "Chal hat!"; his laugh bursts 12.3 |
| 12.6 (soft 8) to 14.4 | S7-02 a > b | pull 1.04 > 1.00 | laughs on the bursts; a > b hard swap on a burst at 13.6 |
| 14.4 (soft 8) to 16.9 | S7-03a | K1, pull 1.06 > 1.00 | her head on his shoulder, her laugh's tail, both settle to closed smiles at 15.0 |
| 15.5 to 16.9 | slow dissolve inside > outside | | |
| 15.5 to 20.99 | S7-03x | 1.40 on the window > 1.02 at the cadence 19.19, crawl to 1.00 | drip from the eave 19.79; cut on the last frame (20.99), chord ringing |

## Faces (one fixed mask per face, one mouth source per shot)
31 Codex in-place edits on 12 faces (quota 45%), every fit at scale 1.000 (0.995 for her S7-01 face), shift at most
0.5 px. Lip charts per syllable from the voice stem (10 ms envelope, the mouth one frame ahead):
- him S6-03 "Mummy! Kahan ho?": closed on both m (4.33, 4.53), o 4.39, ee 4.59, closed through the pause 5.02 to 5.26,
  aa on "Ka" 5.30 and "han" 5.44, o on "ho" 5.53 to 5.84, closed 5.98, smile 6.12.
- him S7-01a "Dho liye!": o 9.40, ee 9.62, aa 9.68, ee 9.80, aa held on the "e!" 9.90, closed grin 10.20.
- her S7-01b "Chal hat!": ee (ch) 10.96, aa 11.01 / 11.12, closed in the gap 11.36, aa 11.51, closed on the t 11.72,
  smile 12.02.
- Laughs: each take's level per 24 fps frame as `mix_s67.py` placed it (take start = voice_on minus its 6% onset:
  his 12.227, hers 12.6, which matched the stem by cross-correlation at 0.97 for his): wide over 0.62, half over 0.28,
  every shape at least 2 frames, nothing opens before the sound; quiet = his caught grin (S7-01b) or closed smile.
- Blinks only at the two picture changes in S6-04 (lid states for a, b and c; the lid masks are a fixed band over both
  eyes: the first diff mask missed his far eye under the hair and made a wink).

## QA (reel-qa) verdict: PASS, 0 critical, 0 major, 6 minor

Scripted (24 and 30 fps): 1080x1920, 24/30 fps, H.264, AAC 48 kHz stereo, 21.33 s = the audio; blackdetect and
freezedetect (1.5 s) none; flicker 0; dropout 0 suspect frames; loudness -15.8 LUFS integrated, true peak -1.3 dBTP
(the approved mix as delivered; Scene 5 is -15.5, so the join is level; the reel's -14 is the final join's job);
silence over 1 s under -45 dB none. Safe-zone sheet (`work/qa-S6S7-v1-30fps/safe-zone.png`): every face, every mouth,
the window and the gate in the clear area.

| # | t | sev | what | fix (later) |
|---|---|---|---|---|
| 1 | 1.42 to 1.67 | minor | the walk is a dip through the empty lane: he vanishes for about 4 frames; the gate latch and hinge (1.95 to 2.45) play over a gate already drawn open | the walk in-betweens (or AniSora small figure) with the gate swing |
| 2 | 2.5 to 4.0 | minor | the feet are one held drawing under the flip-flop sounds (2.4, 3.15, 3.55) | the feet in-betweens |
| 3 | 10.4 / 10.9 / 11.7 | minor | one drawing carries the reach and the tap: the reach sound leads the cut by 0.25 s, the tap lands 0.25 s after it; the bite to his mouth (11.7) is not drawn | the palms > reach > tap > bite in-betweens |
| 4 | 14.4 to 15.05 | minor | in S7-03a his mouth laughs with her laugh's envelope (his own laugh ended 14.23): reads as laughing on silently | a separate his-mouth state set for S7-03a if Sourabh wants him quiet |
| 5 | 14.4 / 14.75 | minor | her head is already on his shoulder at the cut (the lean beat 14.75 has no move) | the lean in-betweens |
| 6 | 15.5 to 16.9 | minor (designed) | the inside > outside dissolve shows both pictures for 1.4 s, as the override asked (Scene 1's window shows a room, so no window-hole pull) | keep, or a soft cut if he finds it heavy |

Say-see (every line):

| t | words | on screen | verdict |
|---|---|---|---|
| 4.38 to 6.0 | "Mummy! Kahan ho?" | him in the hall, mouth per syllable, closed in the pause | MATCH |
| 6.24 to 8.14 | "Yahan hoon, pehle haath dho le." (off screen) | his face listening, the smile blooming at 7.3 | MATCH (the listener; mouth closed) |
| 9.39 to 10.15 | "Dho liye!" | his palms up, mouth per syllable | MATCH |
| 11.0 to 11.78 | "Chal hat!" | her mock-stern face, ladle on his hand, mouth per syllable | MATCH |
| 12.23 to 14.23 | his laugh | S7-01b burst (12.3, 9 frames before the cut), S7-02 open on every burst | MATCH |
| 12.75 to 15.05 | her laugh | smile until her onset, then open on her bursts, S7-03a her laugh's tail | MATCH |

SFX: flip-flop taps 0.55 / 1.05 on his walking (S6-01a) MATCH; puddle 1.5 the ring at the kneel spot MATCH; gate 1.95
to 2.45 see #1; flip-flop off and bare steps 2.4 to 3.55 see #2; kitchen far 3.9 / ladle far 6.88 off screen (the
camera is in the arch) MATCH; turn 8.4 / bare steps out 8.62, 8.98 on his turn and the camera following MATCH; ladle
close 9.24 on the cut to the stove MATCH; palms 9.3 MATCH; reach / tap / bite see #3; laughs MATCH; the eave drip 19.79
a drip falls from the eave at 19.79 MATCH; the cadence 19.19 on the wide MATCH; end 20.99 last frame, no fade, no black.

Continuity: barefoot from S6-03; the stolen piece in his right hand in S7-02a/b; the kadhai on the stove with steam in
every kitchen shot; the gate closed and the porch lamp on in the last wide; Scene 1's blue wet night outside in every
outside view and through the door. Sides never flip (him left, her right). Hands at full size (S6-03, S7-01b, S7-02a/b)
correct.

What is good (keep): the Scene 5 dissolve (his laugh at the stall into the wet lane), the ring at the kneel spot, the
two blinks hiding the smile and the turn, the kitchen lines landing per syllable, the laugh shot, her head on his
shoulder settling into smiles, the slow pull back to the window on the cadence.
