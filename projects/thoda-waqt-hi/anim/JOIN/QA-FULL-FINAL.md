# FINAL QA: Thoda Waqt full film (worker "qafinal", 2026-11-18). Report only; nothing in the film was changed

Files: `thoda-waqt-FULL.mp4` (24 fps, YouTube master) and `thoda-waqt-FULL-30fps.mp4` (Edits / Instagram). Build as
`JOINS.md`: S1 v12, S2 v14, S3 v5f, S4 v5, S5 v6, S6+7 v5. Scenes 1-2 have no music on purpose (ignored).
Proof images: `work/qafinal/` (contact sheets `sheets/s00..s18.jpg` at 2 fps with timecodes, strips `st/*.jpg`,
per-frame picture change `d24.json`, scan logs `*-ff.txt`, `*-flicker.txt`, `*-dropout.txt`).

## Verdict: PASS, no blockers. 2 should-fix items need Sourabh's eye before posting

1. **1:35.4 to 1:38.4, friend B's mouth (his 23:53 note) is NOT changed.** The v5f worker measured v5d = v5e = v5f
   there and so changed nothing. The problem he saw is still on screen: B's closed mouth is a thin 1-2 px stroke that
   starts inside the cheek, not at the profile edge, with no lip notch. At phone size it reads as "no mouth". His open
   talking mouths (1:34.0 to 1:35.3) are drawn at the profile edge and read fine.
2. **1:10.5 to 1:10.7: Mother's hands fade out in place over 5 frames.** v5f fades them; it does not slide them.
   The brief asked for v5d's version exactly (the hands gone in one frame). The v5f builder cites "Sourabh's
   clarification", but no file records it. For about 4 frames you see see-through hands over the table. It does not
   read as a cutout, but he should confirm the fade is what he wanted.

Everything else passes: technical checks, joins, earlier fixes, lip sync, sound.

**To re-check on v6 (orchestrator, 2026-11-18):** the kitchen reach/bite (Scenes 6+7 t'' 7.4 to 11.6 = film 2:16.66 to
2:20.87) is being replaced by the steadier-shoulder version (`anim/S6-S7/kitchen/shoulder2/`). The kitchen findings
here were checked on v5 only and must be checked again on v6: kitchen hands and ladle (in "Hands at full size"),
"Dho liye" / "Chal hat" lip sync and levels, her P4 laugh pulses (#6), the soft cut into the kitchen (2:16.3 to 2:16.75),
and the P4 > P5 hard cut at 2:20.917 (item 5), which sits right after the swapped window.

## PASS / FAIL

| Check | Result |
|---|---|
| Format 24: 1080x1920, 24/1, H.264 High yuv420p, AAC LC 48 kHz stereo, 3524 frames = 2:26.833 (audio 146.833) | PASS |
| Format 30: same at 30/1, 4404 frames = 2:26.800 | PASS |
| blackdetect 0.2 s / silencedetect -45 dB 1 s (both files) | PASS (none) |
| freezedetect 1.5 s | PASS: only 2:24.67 to 2:26.58 (24) / 2:24.6 to 2:26.6 (30), the designed still hold on the house (approved, `S6-S7/REPORT-v5.md`) |
| flicker_scan / dropout_scan, every frame (both files) | PASS: 0 / 0 at both rates |
| Loudness, whole film | -15.2 LUFS, LRA 22.2, true peak -1.5 dBTP (both files). Set the delivery level at the Edits export (A1, as decided) |
| Loudness per scene | S1 -15.4, S2 -19.4, S3 -17.1, S4 -22.4 (music only), S5 -12.2, S6 -12.5, S7 -15.4 LUFS (S1/S2 have no music yet) |
| Dialogue levels | Girl line 1 -14.9 (was -16.9: A2 fixed; her line 2 is -13.1), Mummy S2 -11.8, "Haan maa" -13.9, Friend A -12.5, him S5 -11.5, hall call -9.5 (a call, louder by design), "Dho liye" -10.2, "Chal hat" -11.2. PASS |
| Clicks / dropouts | PASS: the top HF transients are consonants (friend A 1:27.6, 1:30.2), rain drops (S1) and S5 speech; none at any join (0:36.458, 1:04.42, 1:50.02, 1:57.27, 2:09.27); longest digital zero 0.08 ms |
| Every cut and dissolve (frame-change scan `d24.json` + strips) | PASS: every hard cut is a clean 1-frame change; every dissolve has one drawing each side, no face over a face (exceptions are listed as nice-to-have below) |
| Earlier QA items | PASS except the two above (list below) |
| Eyes open when laughing | PASS: S3-08 friend A (1:35.9 on), S5-04 all three (2:07.3 to 2:09.3), S7 P4/P5 |
| Blinks only at changes | PASS: the S6 turn blink is the swap (2:15.75 to 2:15.92) |
| Hands at full size | PASS: S1 top view hands flat (0:26), grip with the clear tear (0:31), S3 grille hand, S3-11 fist tightening (1:44.08 to 1:44.25), S5-01 B empty hand, gate touch (2:10.58), kitchen hands, P5 hands |
| Continuity | PASS: clothes, props, quilt (B9 fixed: grey-white quilt, blue flowered PILLOW in S3-10), B's glass (B10 fixed), gate shut at the touch and in the last wide, barefoot from the door on |
| Safe zones (`st/safezone.jpg`) | PASS except the known partial items: S3 thali rim (1:10), phone on the floor (1:20.5) and the scooter (1:23.8, 1:47) in the bottom caption band. QAFIX-qa23 recorded these as "partly" fixed; they are kept as is. Title clear of the right rail (N6 fixed) |
| Text | "kuch mahine baad" (Devanagari) over "A FEW MONTHS LATER"; spelled right, no em-dash, not over a face, fully readable about 1.4 s (S19 fixed). Note: the reel-qa skill says Latin only; this title is his approved design |
| Private data / em-dash | PASS (the phone shows a grey avatar and a waveform only) |
| QuickTime end-to-end play | NOT RUN (no screen here). Every frame of both files decodes (3524 / 4404) with 0 dropouts, and the joins are re-encoded, not stream-copied |
| 30 fps picture | Scripted checks on both files; frame-by-frame review on the 24 fps master (the 30 fps file is built from the same scene files by the same join; S5 to S7 sit 17 ms early vs sound, known minor) |

## Issues by film time (24 fps)

| # | Time | Severity | What is wrong | Proof | Exact fix |
|---|---|---|---|---|---|
| 1 | 1:10.50 to 1:10.67 (f1692-1696) | should fix (his call) | Mother's lifted hands fade out in place over 5 frames (see-through hands over the table for about 4 frames), not the exact v5d revert the brief asked for | `st/s3-arm-fade.jpg` | If he wants v5d exactly: in `S3/build_slideshow_v5f.py` set the fade to 0 frames (02ab's last frame, then 02b clean at S3 6.0), re-render, re-join. If he likes the fade: nothing |
| 2 | 1:35.40 to 1:38.40 (f2290-2362) | should fix (his note, still open) | Friend B's closed mouth is a faint 1-2 px stroke set back from the profile edge: reads as no mouth at phone size. This is the same in v5d, v5e and v5f, so "bring back v5d" could not fix it | `st/b-mouth-a.jpg` (every 3rd frame), `st/b-mouth-2x.jpg` | Features-only edit of B's closed-mouth state in S3-08a/b: a closed mouth line that starts AT the profile edge with a small lip notch and a lower-lip shadow, the same line weight as his open mouths; paste on the locked head for the closed frames only |
| 3 | 0:28.6 to 0:29.4 | nice | The 0.9 s dissolve from the top view to the hands insert lays a giant hand and knee over the small kneeling figure (body over body, no face). Unchanged since approval | `st/s1-2829.jpg` | Shorten to 4-6 frames or hard cut on the hands |
| 4 | 2:11.42 to 2:11.54 | nice | The feet to hall soft cut lays the big legs over the small figure in the hall for 3 frames | `st/s67-walkcut.jpg` | 4-frame soft cut or hard cut |
| 5 | 2:20.917 | nice | The hard cut P4 > P5 is clean (lean fix done), but the staging jumps: in P4 she stands at the stove with the kadhai between them; in P5 she sits pressed against him with no stove between. These are his approved frames; flagged only so it is a known choice | `st/s67-lean.jpg` | None unless he wants it; a P5 with the stove at her far side would match |
| 6 | 2:12.46 to 2:12.54 | nice | Hall call: his mouth closes 2-3 frames after "Mummy!" ends (voice drops at 2:12.41) | `st/s6-hall-mouth.jpg` + envelope in this report's run | Close the mouth chart 2 frames earlier |
| 7 | whole film | should fix at delivery (A1, decided) | -15.2 LUFS integrated | `work/qafinal/*-ff.txt` | Set at the Edits export after the S1/S2 music: -14.5 to -15, TP at most -1 dBTP |
| 8 | 1:10, 1:20.5, 1:23.8, 1:47 | should fix (known, kept) | Thali rim, phone, scooter partly in the bottom caption band | `st/safezone.jpg` | As `QAFIX-qa23.md` (S13, S16, N5): repaint the phone higher; leave the scooter |

## Earlier items verified

S1 (QA-S1-S5): B1 hard cut 0:12.875 ✓; B2 06a > 06b lids-down change 0:22.79, no double face ✓ (`st/s1-b2.jpg`);
B3 the fall as hard steps 0:24.00 / 24.417 / 24.542, no ghost ✓ (`st/s1-b3.jpg`); B7 top view hands flat on the thighs ✓
(`st/full-26.0.jpg`); A2 girl line 1 +2 LU ✓; S1 hard cut 0:03.875 ✓; S2 brow swap 0:14.667 ✓; S3 umbrella inside the safe
area ✓; S4 his feet in the puddle plate ✓; S5 fist swap 0:21.333 ✓; S6 fist release before 06b ✓; S7 hard cut 0:23.583 ✓;
S8 the tear is clear water ✓ (`st/full-31.0.jpg`); N1 half-curl before the grip 0:30.75 ✓; N2 Scene 2 pulls out from its
first frame ✓; A5 rain shelf ✓.
S2: S9 eyes clear of the rails ✓; S10 hard cut 0:53.333 ✓; B4 hard cut 0:55.542 ✓; S11 in-between before the lean
(0:58.17 to 0:58.75 drawn steps, no hand jump) ✓ (`st/s2-lean.jpg`); A3 "nahi?" -2 dB ✓; N3 wet lids ✓; N4 no hitch ✓.
S3: S12 hand flat on the grille ✓; S13 thali higher (partly) ✓; S14 no slide (now a fade, item 1); S15 thali settles on
the clink ✓; B5 hard cut 1:14.417 ✓; S16 phone higher (partly) ✓; B6 hard cut 1:27.000 ✓; S17 friend A eyes open ✓;
B9 quilt grey-white ✓ (`st/full-101.5.jpg`); S18 the fist tightens 1:44.08 to 1:44.25 ✓ (`st/s3-fist.jpg`); N5 dissolve
0.5 s ✓; **his 1:37 note: B's mouth not fixed (item 2)**. B's open mouths 1:34.0 to 1:35.3 sit on his murmured story
in the fx stem (1:33.9 to 1:35.3), closed when it ends ✓.
S4: S19 title readable about 1.4 s ✓; N6 title out of the right rail ✓.
S5: B10 B's hand empty in S5-01 ✓ (`st/s5-01.jpg`); N7 head turn before the cut ✓; N8 shorter soft cuts ✓; B8 eyes
open on all three laughs ✓ (`st/s5-04-faces.jpg`); S20 / S21 mouths shut in the pauses ✓.
S6+7 (QA-v4 and his notes): the walk is v3's, cut on walk-13 with his hand on the SHUT gate, arm in front of the bars
2:10.58 ✓ (`st/s67-walkcut.jpg`); #1 the turn is a hard swap inside the blink 2:15.75 to 2:15.92, same head size and
framing, warm open smile, no scale jump ✓ (`st/s67-turn.jpg`); #2 the lean is a hard cut on her laugh, no two-Mummies
dissolve ✓ (`st/s67-lean.jpg`); #3 no gate through the arm ✓; #4 no step sound over the still foot ✓; #6 her P4 laugh
pulses ✓. Hall line lip sync: closed on the M, open on the syllables, shut in the gap, opens on "Kahan" within a frame ✓.

## What is good (keep)

Every hard cut is clean and every earlier double-exposure is gone; eyes open on every laugh; lip sync closes in every
pause; the rain, room and lane beds carry across every join with no click; Simple Duet runs as one track from Scene 3
to the final chord; the walk now ends on the touch with the latch on the touch; the film ends on the picture.
