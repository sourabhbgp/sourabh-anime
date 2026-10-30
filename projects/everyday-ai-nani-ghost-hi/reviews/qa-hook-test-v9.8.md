# QA: hook-test-v9.8.mp4, FINAL (2026-10-27)

Independent QA (reel-qa skill, the full method). Render `out/hook-test-v9.8.mp4` (10.933 s, 328 frames). Judged against
HOOK-TEST.md "FINAL: v9.8" and `cues.json`. All 328 frames dumped and looked at (contact sheets 3x gain for 0 to 5.4 s, 1.5x
after). Dark frames at 6x. Every cut at full size. Room registration by phase correlation at every strike and every K/P
cut (top wall, right side, bed). Door-region luma per frame. Audio envelope at 5 to 10 ms on every flash, the voice, the
hit and the black. Frame sheets: `reviews/qa-v9.8-frames/`. Previous: `qa-hook-test-v9.4.md`.

## 1. Verdict: PASS (0 critical, 0 major, 5 minor)

There are no blockers. The v9.4 window break is fixed: the right side of the room holds to within 2 px across all K
cuts and K8 -> P1. Every thunder lands within 2 frames of its flash, and there is no thunder without a flash. The hand
keeps its size and bangles into the peek. Every drawing change is a clean hard cut. All sound margins hold. The minors
are known open items or polish.

## 2. Issues (all minor)

| # | timecode | category | what | fix (optional) |
|---|---|---|---|---|
| 1 | 4.53 to 4.67 s (f136 to f140) | safe zone (known) | K1's fingertips (y about 1465 to 1610) and the lower half of K2's palm and wrist (y about 1300 to 1610) are under Instagram's bottom 420 px for about 4 frames. K3 onward (the grip at y 1000 to 1450) is clear. | Raise K1/K2 about 150 px, or accept it (it is listed in FINAL's open items). |
| 2 | 4.10 to 7.73 s | ghost look (known) | The eye halo is still slightly glowing, against LEARNINGS' "not glowing". It is strongest in the hit hold f226 to f231. | Listed in FINAL's open items; his call. |
| 3 | 0.00 to 1.00 s | motion | The "slow push" on the empty room measures about 1 px over 30 frames (phase correlation f0 vs f29). On a phone this first second reads as a still, though only grain and the quiet sound move. It is deliberate ("the quiet empty room") and under the 1.5 s dead-still limit. | A real 2 to 3% push would make frame 0 to 1.0 s feel alive. |
| 4 | whole file | loudness | Integrated -15.3 LUFS (target about -14), true peak -1.4 dBTP, LRA 9.1. It is 1.3 LU quieter than the house target because the hit's margins are kept (rule 8 has 0.3 dB of room). | None needed (Instagram normalises). Do not lift "Beta" or the thunder without lifting the hit. |
| 5 | doc | stale doc | HOOK-TEST's title line still says v8.7 and points to `hook-test-v8.7.mp4`. The FINAL section is correct. | Change the title line to v9.8. |

## 3. Every cut and transition

| t | frames | cut | check | verdict |
|---|---|---|---|---|
| 1.00 | f29 -> f30 | empty H4 -> L1 lit | room 0 to 1 px; she appears only on the flash | clean |
| 1.90 | f56 -> f57 (r2) | L1 dark -> L1 brighter flash, same place | room 0 to 1 px; same pose | clean |
| 2.70 | f80 -> f81 | L1 dark -> L2 lit | room 2 px (lit frame) | clean |
| 3.40 | f101 -> f102 | L2 dark -> L3 lit (close, the one bright frame) | room 1 to 2 px | clean |
| 3.90 to 4.20 | f117 -> f126 | L3 dark sinks to luma 7.5; hard cut to the K room in the darkest frame (f126) | no dissolve between rooms; no residue at 6x | clean |
| 4.53 to 5.27 | f136 to f158 | K1 to K8 hard cuts | room (top, right, bed) within 1 to 2 px; jamb fixed | clean |
| 5.47 | f163 -> f164 | K8 -> P1 | same hand size, 3 bangles both sides, room within 2 px **including the right side** (the window is gone from K) | clean |
| 5.57, 5.67, 6.17 | f167, f170, f185 | P1 -> P2 -> P3 (silent flash, dip, aftershock) -> P4 | one drawing per frame; one eye | clean |
| 7.40 | f222 -> f226 | the rush, 4 frames; f226 = 5x eye, shake, hold to f231 | eye stays at x about 490 to 565 (centred) | clean |
| 7.73 | f232 | hard cut to black | | clean |
| 8.73 to 9.73 | f262 to f291 | VHS rewind back through peek, grab and strikes | reversed strikes f278, f281 are designed flashes | clean |
| 9.73 | f292 to f327 | "3 din pehle..." 1.2 s, Latin, centred, no em-dash | | clean |

Lightning rule: in every dark frame she is still there in the same pose and place (6x: f45 doorway, f70 doorway, f90 at
the bed, f115 close). She moves only on a lit frame (f57 same place, f81, f102). She leaves only in the dark (f117 to
f125). No lit frame shows an empty spot where she should be.

## 4. Hands at full size

K1 three fingertips rising (bottom left). K2 is an open left hand, palm out, thumb on picture right, 5 digits, long dark
nails, 3 red bangles: correct. K3 to K8 grip the jamb with 4 fingers wrapped, nails at the edge (accepted by design). P1 to P4
have the same hand at the same size and position on the jamb, 4 fingers, 3 bangles. No extra or missing digits in any
frame, and no doubled frames.

## 5. Say-see

| time | words | on screen | verdict |
|---|---|---|---|
| 6.12 to 6.76 ("Be" 6.12 to 6.28, "ta" 6.36 to 6.76; cue `line` 5.97, the file has its lead) | "Beta..." | P3, then the P4 tilt lands on "Be" (f185, 6.17); mouth not on screen by design | MATCH |

## 6. SFX / sound table

| cue | sound onset (10 ms) | visual event | offset |
|---|---|---|---|
| room tone + rain | 0.00 (about -36 dB, no thunder) | empty room | designed |
| thunder1 | rise 1.02, crack 1.07 | strike 1 flash f30 (1.000) | +1 to +2 frames |
| thunder5 (r2) | rise 1.90 to 1.92, roar 1.95 to 2.00 | r2 flash f57 (1.900) | 0 to +1 frame |
| thunder3 | rise 2.71, crack 2.74 to 2.76 | strike 2 flash f81 (2.700) | +1 to +2 frames |
| thunder4 | rise 3.42, crack 3.43 to 3.45 | strike 3 flash f102 (3.400) | +1 frame |
| thunder4 roll | -28 at 4.0, -43 by 4.3 | gone before K1 (4.50) | OK |
| peek | none (-45 dB room tone, 5.5 to 6.0) | silent pulse f170 | designed (FINAL) |
| "Beta..." | 6.12 to 6.76 | P3/P4 | see say-see |
| silence before the hit | -44 to -46 dB, 6.84 to 7.52 | P4 hold, rush | OK |
| hit | onset 7.525 to 7.53 (5 ms window -52 -> -22 -> -3) | f226 (7.533), last rush frame | 0 |
| hit cut | drop 7.73 to 7.74 (-30 dB) | black f232 (7.733) | 0 |
| laugh x3 | 7.75 on | black, rewind, card | -10.9 / -17.9 / -24.5 phone |

Margins (`measure_hook.py`, phone band, loudest 200 ms): "Beta" -14.6, hit -6.3 = **+8.3 over "Beta"** (rule 8, passes),
loudest thunder -13.7 = **hit +7.4** (rule 6, passes), peek window -48.6 (silent), gap before the hit -45.0 full band.
The hit is the loudest event in the file. No music, no synthesized whoosh, creak or stinger.

## 7. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 10.933 s, 328 frames (= cues `end` 10.933).
- blackdetect: 1.23 to 1.90, 2.20 to 2.70, 3.00 to 3.40 (dark frames between strikes, with her there at gain), 3.73 to
  4.50 (the leave and the dark clean room), 7.73 to 8.73 (black), 9.73 to 10.90 (card on near-black). All designed.
  Frame 0 is no longer black (luma 15.5): the empty room reads.
- freezedetect: none. flicker_scan: 3.40 s (the close strike's bright frame, designed).
- dropout_scan: f30 to f32, f57 to f59, f81 to f84, f106 (strike pulses), f171, f172 (peek pulse), f281 (rewind strike): all designed.
- ebur128: -15.3 LUFS integrated, LRA 9.1 LU, true peak -1.4 dBTP. silencedetect (-45 dB, 1 s): none.
- check_framing.py / safe-zone sheet: not run (no STORYBOARD). By hand: the top 230 px holds only the wall and the jamb top; the
  right band (x 940+, y 900 to 1500) has only the wall and bed edge; the bottom 420 px holds the bed and saree, plus K1/K2 for 4 frames
  (minor 1). Side crops of 48 px leave the grip (reach about 170 px) visible. Frame 0: the empty room (deliberate).

## 8. What is good (keep)

- The strike sequence: an empty room, then she is only ever seen on light, an r2 roar in the same doorway, then the
  mid and close strikes. Each thunder is on its own flash.
- The grab to the peek in one room and one layout: the jamb never moves, the hand never changes size, every change is a hard
  cut. It is fast (dark room to eye in about 1.2 s).
- A silent peek pulse, then "Beta..." out of near silence, then the only hit, cut dead into black.
