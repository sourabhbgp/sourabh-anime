# QA: out/s4-v1.mp4 (hook v11.9 + S2 v2 + S3 + S4), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. Scope: S2 v2 (20.8 to 36.7, fixes from qa-s2-v1.md), S3 (36.70 to
39.70), S4 (39.70 to 43.40), the joins at 36.70 and 39.70. The hook (0 to 20.8) passed before and was not re-reviewed.
S2 audio is approved and was not judged. Every frame 615 to 1301 was extracted (scratchpad `qas4/f/`). The per-frame
difference log and stem levels were rebuilt from `mix_s34.py` (each layer measured alone against the rest, phone band
300 Hz to 8 kHz).

## 1. Verdict: FAIL

0 critical, 4 major, 9 minor. It fails on more than 3 majors. No MISMATCH and no continuity break. S2 v2 is now clean:
every fix that was taken landed. The picture of S3 and S4 is good. The failures are mostly sound: none of the three
small story sounds (buzz, wick, leak) can be heard on a phone. Add the flame composite and a rushed C3 reveal.

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 40.40 to 40.75 | **major** | SFX / phone | The wick catch cannot be heard. In the phone band its loudest 50 ms is -42.4 dBFS against the cricket bed's -29.4 (13 dB under). The mix shows no bump at the lit frame (40.6 -30.3, 40.7 -30.0, 40.8 -30.0). Its phone-band energy also peaks around 40.40, about 0.3 s before the flame (f1222, 40.73): the file's absolute peak, used for alignment, is low-frequency content that the lowpass/phone band ignores. | Duck the far crickets and the close cricket 8 to 10 dB for 0.5 s around 40.70 (a held breath of the place; also sells "wrong"). Raise the wick to about -22 peak. Align the wick's 1 to 6 kHz onset (not its absolute peak) to 1 frame before f1222. Target: the wick at least +6 dB over the bed in the phone band. |
| 2 | 37.80 to 38.60 (f1134 to 1157) | **major** | story readability / SFX | His phone lights for only 0.8 s, and it is about 140 x 60 px in the lower left. Meanwhile the eye is on him and the bright window in the top right. The buzz cannot be heard: phone band -47.8 against the bed -39.5 (8 dB under). It is a 300 Hz-limited vibration, and phone speakers drop it. A real incoming call stays lit while it rings, so 0.8 s also reads as a notification, not Nani calling. Frame: `qas4/phone.png`. | Hold the lit screen 1.6 to 2.0 s (S3 to about 3.6 s if needed; the hook-like ring timing makes it a call). Give it 2 or 3 buzz pulses with the buzz's harmonics kept (no 2.5 kHz lowpass on the rattle; a hard-surface rattle on the bed frame). Put it at -30 to -32 in the phone band so it is clearly over the colony. Optional: a slow 0.9 to 1.0 brightness pulse on the screen in time with the buzz. |
| 3 | 40.73 to 41.90 | **major** | composite | The flame floats next to the wick. Its blue base sits about 10 px right of and below C1's wick tip, so there is a gap. C2's own wick or rim came along with the flame as a ghost: an orange horizontal stroke runs right from the flame base past the bowl's rim (at about x 690 to 770, y 1265 to 1290 at f1240), plus a faint second diagonal stroke left of the base. The diya body does NOT jump (frame diff 3.6 to 4.1 at the catch, flame only). Frames: `qas4/flame.png` (3x), `qas4/diya.png` (f1220 to 1230). | Mask the flame layer tighter to the flame only (alpha from the flame's own brightness, cut below the blue base). Move it so the base sits on C1's wick tip. Then the ghost C2 wick goes. Keep the added glow, which reads well. |
| 4 | 41.90 to 43.40 (f1257 to 1301) | **major** | pacing / story readability | C3 (the empty rectangle) is on for 1.5 s, and the 1.00 to 1.08 push is the fastest move in the reel (frame diff peaks at 6.0 mid-shot, against about 3 elsewhere). A viewer who did not see reel six gets a dark flat rectangle in the dust under a cot. It reads as "something was here" only if you look for it, and 1.5 s is too short to find it. "The bag is gone" does not land. Frame: `qas4/s4.png` (panels 3, 4). | Hold C3 for 2.5 s with a gentle push (1.00 to 1.04). Better: open C3 for about 0.6 s on a version with the bag (r6-112's bag, edited into C3's camera, or a C3 edit with the bag), then a 0.6 s dissolve to the empty dust. The bag fades away in the same frame, which matches the diya lighting itself, and no one has to remember reel six. |
| 5 | 36.70 to 39.70 | minor | everything moves | S3 is one drawing with a 1.00 to 1.04 push. He "nods to the song" but never moves (eyes closed, hands at the grille, 3.0 s). There is no freeze (grain and push), but the figure is static. | Add a second drawing (head tilted or a nod, hands a few cm along the wire) and swap on the beat of the leak (about every 0.5 s, on twos). Swap whole poses, no part warps. |
| 6 | 36.70 to 39.70 | minor | sound / phone | The earbud leak is inaudible: phone band -43.0 against the rest at -36.3. The earbuds themselves are about 15 px in the picture (`qas4/face.png`), so nothing tells the viewer why he does not hear the phone. | Raise the leak to about -46 phone band (+3 to 4 dB), keep its 6 to 10 kHz hats, and dip the colony 3 dB while the phone is lit. Or accept it: his closed eyes and the smile carry "lost in music". |
| 7 | 37.30 | minor | SFX | The far cracker is 9 dB under the bed in the phone band (-45.1 against -36.2). It is lost. | +6 dB, or drop it. |
| 8 | 40.10 | minor | SFX | The far dog is 14 dB under the crickets (-43.2 against -29.5). Not heard. | +8 dB with less lowpass (3.5 kHz), or drop it. |
| 9 | 40.73 (f1222) | minor | composite / timing | The flame appears at full size in 1 to 2 frames. A wick catch grows (small blue bead, then the flame stretches up over about 6 to 8 frames). | Scale the flame layer from about 0.3 to 1.0 high over 6 frames, eased, starting with the sound's onset. |
| 10 | 36.70 (f1101) | minor | join | S2 to S3 is a hard cut across a time jump (morning in bed to afternoon at the window). It is readable, but the rest of this reel's transitions to a new time are softer. | A 6 to 8 frame dissolve, or keep it (it is clean: no strip or pop). |
| 11 | 36.70 to 39.70 | minor | readability | The jhalar is a thin dark green wire against the green trees outside, so it barely reads as Diwali lights (`qas4/hands.png`). Mummy's "Jhalar lagani hai" sets it up, which helps. | If S3a is touched again, have a few bulbs in warm colour or a coiled string over his shoulder. |
| 12 | 20.95 | minor | carried over (qa-s2-v1 #2) | The gulp still has no jaw or throat beat. | As before, or accept. |
| 13 | 34.73 to 34.83 | minor | carried over (qa-s2-v1 #11) | The soft lower-lip shadow on Y7 mouth states 1 and 2 is unchanged. | As before. |

Not an issue (noted so it is not "fixed"): S4's semi-realistic look against the anime look of S2 and S3. It is reel
six's courtyard style (refs r6-96, r6-112), so it is intended. The cut feels like a different world, which serves
"her place".

## 3. S2 v2: fixes from qa-s2-v1.md

| qa-s2-v1 # | Fix | Landed? |
|---|---|---|
| 1 grade step at 20.8 | Y8 cooler, x0.95 | Yes. f623/624 now differ mostly in drawing, and the grade step is small |
| 4 wide mouth on the nervous line | cap at medium | Yes. Y8 uses states 0 to 2 only (45/21/35 frames). The strip `qas4/m8.png` shows clean outlines, true closed in the dots pause |
| 5 tap + Calling too short, phone jump | one PV plate, screen swap | Yes. PV 24.17 to 26.37 (2.2 s), swap at f746 with no cut (diff 7.2, screen only). "Calling... Nani" held 1.5 s through the ring, readable |
| 7 Y6 reaction late | Y7 cut on "Beta" | Yes, at f909 (30.30) |
| 8 jump cut Y6 to Y7 | one push, registered | Yes. f908/909 diff 12 (head only), the room holds |
| 9 hand and phone under the icons | reframed | Yes. Phone and fingers end at about x 915, y about 1490 |
| 10 Y8 phone in the icon column | 50 px left | Partly (about x 1000, accepted minor) |
| 2, 3, 11 | not done | Logged as minors 12 and 13. #3 (eyes) is art only |

## 4. Say-see (S3, S4: no dialogue)

| Time | Event | On screen | Verdict |
|---|---|---|---|
| 36.70 | colony afternoon in | S3a wide, afternoon | MATCH |
| 37.30 | far cracker | S3a (off screen) | MATCH (inaudible, #7) |
| 37.80 to 38.60 | phone lit + buzz | S3b, phone lit on the bed, he does not react | MATCH on picture (buzz inaudible, too short: #2) |
| 39.70 | crickets, cricket, breeze in on the cut | C1 courtyard, cold diya | MATCH |
| 40.10 | far dog | C1 | MATCH (inaudible, #8) |
| 40.73 | wick catch | flame on f1222 | sound about 0.3 s EARLY in the phone band and masked (#1) |
| 41.90 | close cricket stops, breeze out, crickets -6 dB darker | C3 empty rectangle | MATCH: an 11 dB drop (-29 to -41 phone band), the strongest sound idea in S4 |

## 5. Sound

- New place: yes, strongly. Above 5 kHz the level jumps from about -60 to -33 at 39.70 on the exact cut, and the phone
  band goes from -42 to -33. S3 and S4 are told apart in a fraction of a second. The C3 hush is felt.
- The S2 to S3 join: S2's tail is -53 in the phone band, S3 enters at -38 to -42 over 2 frames, and there is no click
  or hole.
- Loudness: -14.4 LUFS integrated, true peak -1.5 dBTP. That is acceptable for a partial. S3/S4 are quiet by design
  and nothing is near the hook's peaks. LRA 15.9.
- silencedetect (-45 dB, 1 s): no silence. C3 runs at -41 to -44 in the phone band: quiet air, not dead.

## 6. Joins and cuts

- 36.70 (f1100/1101): Y7 to S3a, a clean hard cut. Same room (posters, plant, bookshelf, navy blanket), same costume
  (grey tee). The phone moves from face down on his chest to face up on the bed, which is fine across hours. See #10.
- 37.80 / 38.60: S3a/S3b swap only the phone screen (max diff 213 in that region, mean 3.7). The rest is
  pixel-identical. Good.
- 39.70 (f1190/1191): S3a to C1, a hard cut, luma 92 to 39, planned. No strip or pop.
- 41.90 (f1256/1257): C1 to C3, a clean cut. The charpai has the blanket in C1 and the bare rope net in C3 (the other
  side, as in reel six). The light goes from warm dusk to cold blue: acceptable as "emptier", noted only.
- Safe zones: the S3 head and hands are below y 230. The lit phone is at about x 100 to 300, y 1250 to 1310 (clear).
  The C1 diya and the C3 rectangle are inside x 940.

## 7. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 43.400 s, 1302 frames.
- blackdetect: none. freezedetect (n 0.003, d 1.5): none.
- flicker_scan: 0 flash frames. dropout_scan: 10 suspects (f108 to 111, 150 to 153, 298 to 299), all in the passed
  hook, none in S2 to S4.
- check_framing.py: ok.
- ebur128: -14.4 LUFS integrated, true peak -1.5 dBTP.
- Per-frame cuts in 615 to 1301: f624, 725, 746 (screen swap), 791, 875, 909, 1101, 1134/1158 (phone screen only),
  1191, 1222 (flame only), 1257. Nothing else jumps.
- Not done: playing it end to end in QuickTime, or by ear on a phone (this agent cannot). The phone verdicts come from
  band-limited stem measurements.

## 8. What is good (keep)

- The S3a drawing: warm afternoon, he is clearly lost in music (eyes closed, smile, earbuds), and the phone is on the
  bed in plain view behind him. The composition does the "he does not see it" job.
- The S3b local edit is clean: only the screen changes.
- The diya body does not jump at all when it lights. The added glow on the bowl and the dust is convincing. The flame
  flickers per frame.
- The C3 sound drop (cricket stops dead, breeze out, crickets darker) is the best moment in S4. Keep it exactly.
- The S2 v2 phone shot (one plate, screen swap, Calling held through the ring) and the registered Y6/Y7 head turn.
