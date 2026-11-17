# QA: Scenes 6+7 v4 (worker qa67, 2026-11-17). Report only, nothing changed

Files checked: `S6S7-v4.mp4` (24 fps), `S6S7-v4-30fps.mp4` (every one of its 520 frames, full size), `S5S6-join-v4.mp4`,
audio `audio/S6-S7/S6S7-v6-E1short.wav` and its stems, `timing-v6.json`, Sourabh's notes `NOTES-SOURABH-v2.md`.
Times are scene time t' (timing-v6 clock). File time in the S6S7 files = t' + 0.35. Proof frames: `work/qa67-v4/`.

## Verdict: PASS with 3 should-fix items. No blockers
Everything he asked for in v3 item 27 (a to e) is done and reads right. The 3 should-fix items are older than v4 or sit
at the edge of a cut: a hard pop to a smirk at the turn (t' 5.98), two Mummies in the P4 > P5 dissolve (t' 10.85) and the
gate passing through his arm for 2 frames (t' 0.82).

## PASS / FAIL table
| check | result |
|---|---|
| ffprobe: 1080x1920, H.264, AAC 48 kHz stereo 256k; 24 fps 416 fr / 30 fps 520 fr, 17.33 s; join 599 fr, 19.97 s | PASS |
| black / flash / dropout (all 3 files, every frame) | PASS: none / 0 / 0 |
| loudness | PASS: -15.3 LUFS, TP -1.8 dBTP (join -15.0 / -1.8), LRA 8.6 |
| silence over 1 s under -45 dB | PASS: none |
| freezedetect | designed hold: house wide t' 14.88 to 16.78. Not dead: drips, puddle rings, reflections and leaf shadows move (`house-hold-motion-map.jpg`) |
| A/V sync (mp4 audio vs v6 wav, cross-correlation) | PASS: 0 ms offset |
| walk: legs alternate, gate only a little open at the cut | PASS, but see #3 (the gate passes through his arm in the last 2 frames) |
| feet shot 0.69 s | PASS: one simple picture (bare foot, flip-flops off), reads in its 0.47 s clean part |
| hall line "Mummy! Kahan ho?" lip sync | PASS: closed on the M (2.15), open on "my" (2.22 to 2.45), shut in the gap (2.48 to 2.85), opens on "Ka" 2.88 (voice onset 2.88), round O on "ho", closes 3.48 |
| new warm smile (S6-04b) | PASS: open, boyish, soft open eyes toward her voice (her voice pans right, his eyes look right). No paste edges at 2x |
| S6-04 smile-swap blink (4.82 to 4.95) | PASS: half, 3 closed, half, open; the mouth changes inside the closed frames |
| S6-04c turn (5.98) | **should fix #1** |
| kitchen GIF: room never moves | PASS: frame-to-frame change only on his arm, her ladle arm and mouths |
| kitchen lip sync "Dho liye!" / "Chal hat!" | PASS: mouth open from voice onset 6.98, closes for the L at 7.45; hers opens 8.65 on "Chal", narrows in the 8.95 dip, opens on "hat" 9.02, closed by 9.42 |
| kitchen hands, ladle | PASS: the reach, the potato and the bite all use the same hand; the ladle rests on his wrist 8.48 to 8.62; her right hand never leaves the ladle; no hand into the cabinet |
| laughs, eyes open | PASS: P4 both laugh with eyes open; P5 she laughs with eyes open (11.15) |
| P4 > P5 lean | **should fix #2** |
| Mummy's new blink (P5, 11.36 to 11.61) | PASS: half, closed, half, open with a closed smile; her laugh audio ends 11.30, before the blink |
| pull-away + dissolve P5 > house (12.59 to 13.59), wide 14.37 | PASS: smooth, eased, no pop |
| final chord / fade | PASS: the chord rings from 14.41 and dies away naturally by about 16.5; rain alone under the 6-frame fade; last sample at zero (no click) |
| music splice at t' 0.90 | PASS: no click (no HF spike in the music stem), level change -33 > -35 dB across the splice, inaudible under the soft cut |
| clicks in the full mix | PASS: the only HF spikes are the "Ch" of "Chal", the bite (9.39) and the designed eave drip (14.99) |
| voices from the right place | PASS: his call pan R-L -1.2 dB (he stands left of centre), her off-screen reply +4.7 dB right (through the arch, low-passed), "Dho liye" -3.2 (he is screen-left), "Chal hat" +3.4 (she is screen-right) |
| S5 > S6 join | PASS: no pop at the boundary (picture diff 1.9 vs 1.5 to 2.3 around it), same loudness, the S5 head is sample-exact |
| continuity (clothes, flip-flops > barefoot, gate, door, ladle, one kadhai) | PASS |
| safe zones | PASS: no text; every point of the shot is clear of the top 230 / bottom 420; only the brown sandals in the feet shot touch the right band |
| no em-dash, no Devanagari, nothing private on screen | PASS |

## Issues by time
| # | t' (file) | severity | what is wrong | proof | exact fix |
|---|---|---|---|---|---|
| 1 | 5.98 (6.33) | should fix | S6-04b > S6-04c is a one-frame hard pop inside one shot (frame diff 40 against 1.7 around it): head, body, camera and wall all jump, and the face jumps from the new warm open smile to the old c plate's closed-lip half-smile with narrowed eyes looking at the camera, which is close to the "sly" look he rejected in item 27d. Seen once at phone size, it reads as a glitch plus a smirk. Not new in v4 (v3 had the same c plate), but v4's warmer b makes the jump bigger | `01-turn-pop-t5.98.jpg`, `01-turn-strip.jpg` | (a) Give c the same warm face: features-only edit on the S6-04c plate (soft open eyes, open boyish smile, like S6-04b-v4), head locked. (b) Hide the pose change in a blink as at 4.89: close his eyes on the last 2 b frames and open them on c, or use a 6-frame soft cut. Cheapest: (b) alone with a 4-frame dissolve; best: (a) + (b) |
| 2 | 10.85 to 10.98 (11.20 to 11.33) | should fix | The P4 > P5 "lean" is a 4-frame cross-dissolve between two different drawings: for 4 frames there are two Mummies (one at the stove laughing, one on his shoulder) and a ghost of his face (reel-qa rule: face-over-face dissolve = major). Not new in v4 | `02-p4p5-two-mummies-t10.85.jpg` | Hard cut on the laugh peak (P4 last frame > P5 first frame, no blend), or 2 drawn lean in-betweens. If a blend is wanted, dissolve only the background and cut the faces |
| 3 | 0.82 to 0.88 (1.17 to 1.23) | should fix | Last 2 walk frames before the soft cut: his right hand is behind the gate bars and the bars run across his sleeve and cuff (the gate leaf passes through his arm). Small at phone size, but the gate opening is the action the shot points at | `03-gate-through-arm-t0.82.jpg`, `03-gate-strip.jpg` | End S6-01 on walk frame t' 0.78 (hold it under the 6-frame soft cut) or start the soft cut 2 frames earlier; the gate still reads "a little open" there |
| 4 | 1.14 (1.49) | nice | Feet shot: the "bare step in" sound plays but no foot moves (one held drawing on a slow push) | `contact-every-5th.jpg` (#41 to #56) | Move the foot sound into the S6-03 soft cut, or slide the bare foot 10 to 20 px forward over 3 frames at 1.14 |
| 5 | 0.62 to 0.85 | nice | A rain streak sits on his hair/neck and at 2x reads as a small white arrow | `walk-per-frame.jpg` (#30 to #37) | None needed at phone size; if touched, paint it out on 5 frames |
| 6 | 10.28 to 10.65 | nice | P4 laughs: both open-mouth laugh drawings are held still (no laugh pulse) while the laugh audio pulses at about 10.03, 10.17, 10.37, 10.57 | `p4-laughs.jpg` | Optional: 1 or 2 mouth swaps (open > half > open) on her pulses |
| 7 | 14.88 to 16.78 | nice | The house hold is alive but very quiet (1.6% of pixels change per 0.5 s) and freezedetect flags it. A "still" risk only if he says so | `house-hold-motion-map.jpg` | If he wants more life: more puddle rings or drips; no camera move (approved plan) |

## Say-see table (t')
| t' | words | on screen | verdict |
|---|---|---|---|
| 1.98 to 3.45 | Mummy! Kahan ho? | hall wide, his mouth per syllable, hand gesture | MATCH |
| 3.88 to 5.75 | Yahan hoon, pehle haath dho le. (off screen) | his MCU listening, eyes toward her voice, new warm smile from 4.89 | MATCH |
| 6.98 to 7.72 | Dho liye! | kitchen wide, both palms up, his mouth | MATCH |
| 8.57 to 9.20 | Chal hat! | the ladle on his wrist, then her laughing mouth | MATCH |
| 9.87 to 10.80 | (his laugh) | bite at 9.28 to 10.08 (mouth on the potato), then P4 laugh | MATCH (the first 0.2 s of laugh is behind the potato: fine) |
| 10.33 to 11.29 | (her laugh) | P4 her open laugh, then P5 open laugh, closed by 11.35 | MATCH |

SFX: gate latch 0.85 on walk-19 (gate begins to open) MATCH; bare step 1.14 (see #4); hall step 1.64 MATCH under the cut;
ladle tap 6.83 under the soft cut to the kitchen; eave drip 14.97 over the house, drips visible MATCH.

## What is good (keep it)
- The new S6-04b smile is exactly what he asked for: warm, open, boyish, soft eyes; clean blink swap, no paste edges.
- The trims work: walk to a gate only a little open, then 0.69 s of feet, then the hall. The scene now moves fast to the call.
- The hall line's lip sync is per syllable, including the closed M and the silent gap.
- The kitchen GIF: the room is locked, one hand from reach to bite, the ladle always in her hand and resting on his wrist.
- Eyes open on every laugh; Mummy's blink is natural and comes after her laugh ends.
- The music splice is invisible and inaudible; A/V sync is exact; voices sit where the people are; the final chord rings
  out and dies before the fade with no click.
- The S5 > S6 join is seamless in picture, level and bed.
