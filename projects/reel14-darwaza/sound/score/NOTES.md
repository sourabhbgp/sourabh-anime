# Reel 14 Darwaza: score v1 (music only)

`score_v1.wav`: 54.23 s (plan clock 48.23 s + 6.0 s run-on into scene 4), stereo (dual mono) 48 kHz 24-bit, reel time
0 = the hook's first frame (silent until 6.40). Built by `build_score_v1.py` (rebuilds in 1 s; numbers in
`score_v1.json`). **No speech ducking:** the contour below is the score's own shape; ducks under lines are drawn on the
final joined cut. Integrated -22.9 LUFS, true peak -10.0 dBFS; the 0 dB contour sections sit at -21 LUFS.

**Track:** "Bansuri sample E bass" (raga Bhairav alap) by Prithoo, Wikimedia Commons, public domain,
https://commons.wikimedia.org/wiki/File:Bansuri_sample_E_bass.ogg (reel six's music, Sourabh's pick for Darwaza).
Source: `src/bansuri-bhairav-alap-E.wav` (48 kHz from reel six's `media/music/candidates/bansuri-bhairav-alap-E.ogg`,
pulled from HF). Caption last line (as reel six): `Music: bansuri, raga Bhairav alap, by Prithoo (Wikimedia Commons, public domain).`

## The alap, mapped (track time; Sa = E4, Bhairav: E F G# A B C D#)

| Phrase | Track s | Notes | Peak (0.25 s RMS) | Rest after |
|---|---|---|---|---|
| P1 | 0.18-6.85 | Sa held, leans on komal re, dips to Ni, home | -16.0 | 6.85-8.00 (-39.8) |
| P2 | 8.05-11.6 | ga with a meend down to re | -13.9 | 11.6-13.0 (-38) |
| P3 | 13.0-16.85 | Sa > climbs to ma (A4, held 14.5-16.0) > back down | -16.4 | 16.85-19.2 (-39) |
| P4 | 19.25-26.35 | long Sa swelling (peak 22.25), then up to ma 24.0-25.75 | -14.1 | 26.35-28.15 (-39.4) |
| P5 | 28.2-37.1 | lands hard on ma (track's loudest, -12.9 at 29.0), held ma to Pa, down to ga | -12.9 | 37.1-38.7 (-37.2) |
| P6 | 38.7-40.5 | Sa > ga > ma, short, then a slow decay to 43 | -16.3 | 42.95-43.75 (-37.4) |
| P7 | 43.8-49.45 | komal dha (C5) > ma > Ni (D#5, 46.25) > komal re' > Pa held 48.0-49.25: the climb into the upper register | -15.4 | 47.65-47.95 short; 49.45-50.35 (-36.8) |
| P8 | 50.35-55.5 | ma > **upper Sa (E5) 51.25-52.0**, the alap's first top note > Ni, komal re' > Pa | -16.0 | small dip 55-56 (-27..-30) |
| P9 | 55.75-61 | Pa ma > Ni > upper Sa again 58.5-59.5 | -17.2 | (continues; descent 63-70, rests 70.25, 79.8, 82.5) |

P1 to P4 sit low and warm (around Sa); P7 to P9 open upward (the feeling opens, no drums, no percussion anywhere).

## Cue table (reel clock = EMOTION-PACING.md section 4)

Two segments, one splice. Seg 1: reel = track + 6.25. Seg 2: reel = track - 5.00. Splice 32.60-33.40 (equal power),
inside a rest on both sides (seg 1 track 26.35-27.15, seg 2 track 37.6-38.4, both at the -37 dB floor) and under a held
ma: P5 is skipped so the later phrases land on scene 3's peak.

| Reel s | Picture | Music (track s) | Contour dB |
|---|---|---|---|
| 6.40-9.20 | bloom > empty young hall, bell | P1's first Sa (attack 6.43), from nothing | -40 > -6, 2.8 s ramp |
| 9.20-13.10 | her to the door, "Ghanti tod doge kya!" | P1 Sa, warm, low (memory, not fun) | -6 |
| 13.03-14.33 | switch: the bell dies, silence | **held Sa** bridging the rest (one soft note through the silence) | -6 |
| 14.30-17.85 | jump into her arms, her laugh | P2 enters on the jump (14.30), ga with meend | -6 |
| 16.30-19.25 | **rise 1:** his school shoes | P2's tail, held ga over the rest | -6 > -2 |
| 19.25-23.10 | **rise 2:** the hall ages, theme alone | P3: Sa climbs to ma (20.75-22.25 held) | -2 > 0 |
| 23.00-25.50 | scene 3 opens, trolley, "gale toh" | held ma over the rest | 0 > -6 |
| 25.50-30.40 | his "flight chhoot jayegi", her feet | P4: long Sa, swelling 28.25 (under his line: duck there) | -6 |
| 30.40-32.60 | her arms open on the empty step | P4 rises to ma 30.25-32.0 | -6 > 0 (ramp to 33.2) |
| 32.15-34.20 | **SLAM** (33.23) | held ma through the slam and the splice; nothing new under the slam | 0 |
| 33.70-35.40 | **rise 3:** her face breaks | P6 answers the slam 0.47 s after: Sa > ga > ma (34.25-35.25) | 0 |
| 35.40-38.80 | the tease "Aaoge toh ghanti aaram se bajana!" | P6's decay + held ma | 0 > -6 |
| 38.80-41.70 | cab window, his laugh and lines | P7 climbs: komal dha 39.5, Ni 41.25 | -6 |
| 41.50-44.30 | **switch** > wet smile (05a, 05b) | Ni > komal re' > Pa held 43.0-44.25 (held re' over a 0.3 s rest at 42.65) | -6 > +2 |
| 44.25-48.23 | **05c, the smile fails (peak)** | held Pa over the rest, P8 at 45.35 > **upper Sa 46.25-47.0** > descent from 47.75 | +2 |
| 48.23-54.23 | dissolve > scene 4 sky (run-on) | P8's descent over the dissolve, P9 rises to upper Sa again at 53.5 | +2 > 0 by 51.2; 52.7-54.23 fade (listening end only) |

## Bridges (held copy of the note before, 3 dB under it; qsin in/out)

| Rest bridged | Note | Source reel s | In | Full | Out | Gone |
|---|---|---|---|---|---|---|
| bell dead | Sa | 12.00-12.85 | 12.60 | 13.10 | 14.30 | 14.80 |
| shoes | ga | 16.85-17.65 | 17.45 | 17.90 | 19.25 | 19.75 |
| scene 3 opens | ma | 21.25-22.25 | 22.85 | 23.30 | 25.50 | 26.00 |
| slam + splice | ma | 30.75-31.75 | 32.15 | 32.60 | 33.70 | 34.20 |
| tease | ma | 34.30-35.20 | 35.40 | 35.95 | 38.80 | 39.30 |
| switch line end | komal re' | 41.95-42.55 | 42.40 | 42.65 | 42.95 | 43.25 |
| 05c start | Pa | 43.05-44.00 | 44.25 | 44.60 | 45.35 | 45.85 |

Then a gentle leveler (0.4 s level pulled 60 % toward the phrase median -21.2 dB, max +/-6 dB, 1.2 s smoothing) and
the contour.

## Dip table (music stem, 1 s windows vs centred 10 s median, 9.2 to 52.7 s)

Worst dip **4.4 dB** (26-28 s: the planned low under "gale toh" / "flight chhoot jayegi", contour -6). No window over
6 dB; rule is never 8-10 dB under the running level. Shortest holes (0.25 s vs the 10 s median): 7.2 dB at 31.1 (a
breath inside P4), 6.7 at 52.6 (the listening fade), 6.3 at 26.1 and 15.9: in-phrase breaths, left as the player's.

| Second | Music RMS dB | 10 s median | Dip dB | Contour dB |
|---|---|---|---|---|
| 9-10 | -27.2 | -28.6 | -1.4 | -6.0 |
| 10-11 | -27.9 | -29.3 | -1.4 | -6.0 |
| 11-12 | -30.9 | -29.4 | 1.5 | -6.0 |
| 12-13 | -29.3 | -29.5 | -0.2 | -6.0 |
| 13-14 | -30.8 | -29.4 | 1.4 | -6.0 |
| 14-15 | -27.2 | -29.3 | -2.1 | -6.0 |
| 15-16 | -30.9 | -29.3 | 1.6 | -6.0 |
| 16-17 | -29.5 | -29.3 | 0.2 | -5.9 |
| 17-18 | -30.7 | -28.8 | 2.0 | -4.3 |
| 18-19 | -28.8 | -27.2 | 1.6 | -2.3 |
| 19-20 | -23.8 | -26.3 | -2.5 | -1.8 |
| 20-21 | -24.5 | -26.3 | -1.8 | -0.7 |
| 21-22 | -23.3 | -26.3 | -3.0 | 0.0 |
| 22-23 | -22.6 | -26.3 | -3.7 | 0.0 |
| 23-24 | -24.5 | -26.3 | -1.7 | -0.5 |
| 24-25 | -26.3 | -26.3 | 0.0 | -3.3 |
| 25-26 | -29.2 | -27.3 | 1.9 | -5.8 |
| 26-27 | -31.7 | -27.3 | 4.4 | -6.0 |
| 27-28 | -31.6 | -27.3 | 4.3 | -6.0 |
| 28-29 | -27.3 | -27.3 | 0.0 | -6.0 |
| 29-30 | -28.6 | -27.3 | 1.3 | -6.0 |
| 30-31 | -27.5 | -27.3 | 0.2 | -6.0 |
| 31-32 | -26.2 | -26.2 | 0.0 | -4.0 |
| 32-33 | -25.8 | -26.2 | -0.4 | -0.9 |
| 33-34 | -23.6 | -26.2 | -2.6 | 0.0 |
| 34-35 | -22.5 | -26.2 | -3.7 | 0.0 |
| 35-36 | -23.4 | -26.2 | -2.8 | -0.2 |
| 36-37 | -25.3 | -26.2 | -0.9 | -3.0 |
| 37-38 | -28.6 | -28.0 | 0.7 | -5.8 |
| 38-39 | -29.9 | -28.0 | 2.0 | -6.0 |
| 39-40 | -31.3 | -28.0 | 3.4 | -6.0 |
| 40-41 | -28.0 | -28.0 | 0.0 | -6.0 |
| 41-42 | -30.2 | -28.0 | 2.2 | -6.0 |
| 42-43 | -29.3 | -28.0 | 1.3 | -3.7 |
| 43-44 | -22.6 | -23.8 | -1.2 | 0.5 |
| 44-45 | -23.8 | -22.8 | 1.1 | 2.0 |
| 45-46 | -21.5 | -22.8 | -1.3 | 2.0 |
| 46-47 | -20.3 | -22.8 | -2.5 | 2.0 |
| 47-48 | -20.3 | -22.8 | -2.5 | 2.0 |
| 48-49 | -22.2 | -22.7 | -0.5 | 2.0 |
| 49-50 | -22.8 | -22.8 | 0.0 | 1.4 |
| 50-51 | -26.3 | -22.5 | 3.8 | 0.3 |
| 51-52 | -23.4 | -22.8 | 0.6 | 0.0 |
| 52-53 | -23.2 | -23.0 | 0.2 | 0.0 |

## When the picture clock changes (retime in `build_score_v1.py`, as `build_score_v2.py`, never in place)

1. Edit `CLOCK` to the new cut times. Everything below is hand-placed from it, so check each against the new clock.
2. **Seg 1 shift** `S1 = bloom - 0.15`. It also decides where P2 (jump), P3 (time jump) and P4's ma (empty step) land:
   track 8.05 must stay within ~0.3 s of the jump, 13.0 at the time jump, 24.0-25.75 on the empty step. If scene 2 or
   the time jump changes length, these drift together: add a second splice in a seg 1 rest (6.85-8.0, 11.6-13.0 or
   16.85-19.2) and move the later part, rather than stretching any note.
3. **Seg 2 shift** `S2` puts upper Sa (track 51.25) about 1.5 s into 05c (`smile_fails_05c + 1.52 - 51.25`). This wins
   over the slam: if the slam-to-05c gap changes from 11.5 s, P6 (track 38.7) no longer lands 0.47 s after the slam.
   Then split seg 2 at its rest 42.95-43.75 (bridged) so P6 keeps the slam and P7 keeps 05c.
4. **Splice** must sit where both segments are in a rest: seg 1 track 26.35-28.15 and seg 2 track 37.1-38.7 (reel =
   track + shift). Recompute; if they no longer overlap by 0.8 s, hold the gap with the slam bridge (lengthen it).
5. **Bridges** are reel times: move each with the rest it covers (rest track time + shift); source window = the 0.8-1 s
   of steady note just before.
6. **Contour** points follow their picture beats; keep every ramp 2.5-3 s qsin.
7. Run, read the printed dip table (no 1 s window over 6 dB unless planned, never 8-10), commit the new NOTES rows.
8. Scene 4 (14.55 s) will need the run-on extended: seg 2 continues through P9's descent (63-70) and the rests at 70.25,
   79.8 and 82.5 (bridge them); the end fade at 52.7-54.23 is for listening only and moves to the real end.

Still to do on the final joined cut (not here): ducks 15-18 dB under every line (20 under the hook/key lines), about
8 dB under dialogue level in gaps of 2 s or more; music vs the room bed checked in the 300 Hz-4 kHz band (reel eight
issue); the bell, the slam and the cab stay on top.

## v3 (r6, FIX-R6-SOUND-BRIEF.md, 2026-12-05): `build_score_v3.py`, built by `../r6/mix_r6.py` from the scene offsets

Same track, retimed to the r6 clock (`../r6/CLOCK.md`) and continued through scene 4. Fixes from
`reviews/qa-r5b-audio.md`: #3 the contour reaches -6 before "flight chhoot jayegi" (timejump + 0.87 > + 2.07); #5 the
shoes rise (shoes + 0.37, -6) > (+ 2.17, -3) and P3's first 0.8 s swells -5 > 0; **#7 accepted: the first note stays
under the bell; the score emerges as the bell dies (scene 2 + 5.0) and lands on the silence and the jump.**
Scene 4: seg 2 runs on (P8's descent over the S3 > S4 dissolve; P9 enters on the plane about 2.5 s in; upper Sa in the
flight shot; the phrase lands on Sa as her shot opens); one splice under "daanto mat" (seg 2 track 64.80 > track 89.35,
Sa to Sa, bridged with a held Sa) into the track's closing low-Sa swell under her relief hold; contour +2 there, faded
to -40 over the 1.0 s dissolve to black on Sa (resolved). Nominal run: worst 1 s dip 3.1 dB, worst 0.25 s hole 5.7 dB
(in-phrase breaths). As heard in the reel mix: music 17.4 dB under speech (median), 8.6 dB under in gaps, worst 1 s dip
4.3 dB (36-37, ducked under the tease, planned).
