# Scenes 6 + 7 sound sheet (homecoming after the rain, the kitchen ending; no narrator; 20.99 s)

**v3 final (Sourabh 2026-11-17, Option A on `chalpick/`):** "Chal hat" is now FUNNY, not soft: take chalfun-3
("[sarcastic but fond, smiling] चल हट!", `takes/s67_takes.py` set `chalfun`), 0.00 to 1.02 as one quick phrase with no gap,
-1.5 vs speech (clearly heard), close, kitchen slap, pan +0.28, at 11.00. Whisper reads "chal hat" in the full mix.
Set in `CHAL-FINAL.json` (the mix reads it by default; env `CHAL` overrides). Rejected: stern/mock-stern takes (sound
angry), the soft v2 take below (too soft), the giggle/laugh-first takes (B, C). Everything else is v2.

**v2 (Sourabh's notes, 2026-11-17):** (1) less laughter: his open laugh once (12.3 to 14.2), hers once (12.75 to
15.0); the window bursts and end chuckles removed; S7-02 now 12.6 to 14.4, S7-03 from 14.4. The length stays 20.99:
the cadence is fixed at 19.19 by the only clean music edit (other splices for an earlier cadence scored about 3x worse
on similarity and sit off the beat), so the slow pull-back is 14.4 to 19.19 (4.8 s, was 3.8). (2) "Chal hat" SOFT: new
take chalsoft2-1 ("softly, smiling"), its pause tightened 0.30 to 0.15 s, -3.5 vs speech (the quietest line), the
music dips to -24 and cuts its 1 to 4 kHz band 6 dB under it; the voice alone reads "chal haat" exactly (Whisper), in
the mix always "ch". (3) The house fades with the pull-back: from 14.4 voices and kitchen fall 0 > -3 (15.4) > -7
(16.4) > -12 (17.4) > -19 (18.4) > -28 (the wide), the top end closing to 3 kHz by 18.0; the kitchen is lifted to -27
at the pull's start so its fade is heard; the lane comes up 15.0 to 18.0 (drips, wet leaves, a few birds settling,
the far city); the music rises -19 > -16 > -13 > -12 into the cadence. The v1 lines below about the bursts, the
chuckle and the through-window step are replaced by this paragraph.

Built by `mix_s67.py` (plan: `../../board/S6-S7-PLAN.md` "Sound", "The last 3 s"; clock: `timing.json`). File = t -0.35
to 20.99. Checks: `check_s67.py`. Listening page: `listen.html` (served at 127.0.0.1:8772/S6-S7/listen.html).

- **Place and mode:** Scene 1's lane and house just after the rain stopped (blue wet night, the porch lamp, per the
  2026-11-17 override), then the entrance, the hall, the kitchen behind the front window; out through the window to
  the lane at the end. LIGHT mode: real sounds only, no pops or stings; nothing new on a line.
- **Layers** (dB vs speech): eave and gate drips -27 outside (-30 from the door; through the door low-passed -5 more;
  -6 in the kitchen; back up through the window, +1.5 at the wide) | drips on wet leaves by the gate -31, outside only |
  birds settling -33, thinning to nothing by 3.6 | far city at night -38 to -48 (low-passed 1.8 kHz), up to -41 at the
  end | the kitchen (aloo frying, the room in it): a room away -38 to -42 (low-passed 2.4 kHz, picture right) from 3.9;
  close -27 in gaps, -29 under lines, -31 under the laugh; through the window -38 to -43.
- **Spotting:** two flip-flop taps on the wet road 0.55, 1.05 (no other footsteps on the lane) | his step on the
  kneel-spot puddle 1.50 | the gate latch 1.95, hinge squeal 2.00 to 2.45 | the kicked-off flip-flop lands 2.40 (3
  frames before the S6-02 cut) | bare foot on the threshold 2.68 | the other flip-flop slips off 3.15 | bare step in
  3.55 and into the hall 4.05 | the far ladle tap 6.88 (the gap between "Yahan hoon," and "pehle") | his two bare steps
  out 8.62, 8.98 (the second panned right: he passes the lens) | the ladle on the kadhai at the S7-01 cut 9.24 | the
  ladle's pat on his hand 10.90 with a steel tick and her bangles | her bangles at 13.9 (her hand to his) | cloth and a
  bangle as her head goes onto his shoulder 15.55 | one drip off the porch eave 19.79 (0.6 s after the wide).
  Silent by choice: the reach for the bite (10.4, his laugh carries it), the smile swap (7.3), steam, the flame.
- **Cleared beats:** his call, her line, "Dho liye", "Chal hat": nothing new on a word. The wide (19.19) to the end:
  only the chord, the drips, the one eave drip and the faint chuckle. No birds or scooter at the end.
- **Music cue (one):** Simple Duet continuing Scene 5's lift (source = t + 152.82, sample-exact with Scene 5's stem
  under the dissolve: -109.6 dB residual). ONE forward edit at t 1.58 (source 154.40 > 168.80, 0.40 s equal-power;
  the lift's sub-phrase dip repeats 14.40 s later, beat-aligned, chroma match 0.72), so the ending's last cadence
  (source 186.41) lands at **19.19** = the wide; the end = cadence + 1.8 = **20.99** (plan 19.0 / 20.8, +0.19 s).
  Levels: -17 at the join, -15 in the walk, a dip to -23/-24 starting on "Mummy!" under the call and her line, -17 in
  his turn, -20 under the kitchen lines (-17 in their gaps), -19 under the laugh, -17 as the camera leaves, -19 under
  the last burst, then the cadence on top (-10, the chord -7), a 6-frame fade ending on the last sample. The 1 to 4 kHz
  band is cut 3 dB under every line and the face-size laugh.
- **Perspective:** his call close, hall IR wet -14, pan -0.12 | her answer off screen through the kitchen arch behind
  the camera: -5, low-passed 5.2 kHz, kitchen wet -7, pan +0.45 | "Dho liye" him picture left -0.28, "Chal hat" her
  picture right +0.28 (-1), kitchen slap -16 | the laughs: him -0.25 at -3, her +0.25 at -4 a beat later; her giggle
  15.75 at -8 | from 16.1 to 17.6 the whole voice stem goes out through the window: -9, low-passed 3.4 kHz, narrower,
  the lane's slap added | the last burst (17.70 him, 17.85 her on top) and the chuckle (20.39 / 20.51) are heard
  through the window.
- **Joins:** in: this file's first 0.7 s carry Scene 5's stems (voice, bed, fx, s4tail, music) sample-exact; the stall
  hands over between -0.15 and 0.35; the lane's layers enter from -0.15 (after the joiner's 0.2 s crossfade). Out: the
  film ends; nothing after.

## QA (`check_s67.py`, v1)

- Master -15.2 LUFS integrated (Scene 5 -15.5; speech on Scene 1's master gain, level across the joins), true peak
  -1.9 dBTP, max short-term -11.7; after AAC -15.2 / -1.6.
- Join with Scene 5: pre-master identical (residual -209 dB); on the masters -18.4 dB re Scene 5 under the 0.2 s
  crossfade, only Scene 5's limiter still releasing for the first 80 ms (0.8 dB, gone by 0.12 s); levels -19.9 / -19.7.
- Phone band (300 Hz to 4 kHz), voice over music + bed: his call 15.6, her off-screen line 11.2, "Dho liye" 12.2,
  the soft "Chal hat" 8.2 (v2), his laugh 8.6, her laugh 7.8. v0 had her line 3.7 and the kitchen lines 5 to 6: the
  music was re-ridden. v2 master: -15.7 LUFS, true peak -1.9 (AAC -15.8 / -1.3), clicks 0, dropouts 0, mono 0.76 dB.
- Whisper on the master: the call 0.92, her line 0.96 (phone band 0.74), "Dho liye" 0.91. "Chal hat" reads "jal hat"
  in the mix (the take alone reads "chal"; the same take after an 85 Hz high-pass alone also reads "jal": Whisper on a
  borderline consonant). For Sourabh's ear; takes 1 and 2 on the page.
- AST on the laugh region (12.2 to 20.9): Laughter, Giggle, Chuckle, Snicker throughout; crying labels at most 0.03.
- Music vs bed (300 Hz to 4 kHz): +10 at the join (fading in), +14 to +25 after.
- Clicks 0, dropouts 0, mono fold-down loss 0.63 dB. Last frame: the fade ends at -51 dBFS on the last sample.
