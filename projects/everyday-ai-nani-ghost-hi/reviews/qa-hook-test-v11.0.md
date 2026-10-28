# QA: hook-test-v11.0.mp4 (independent, reel-qa skill, 2026-10-28)

Frame paths below are under /private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/qa/ (temporary).

Render: `out/hook-test-v11.0.mp4`, 12.00 s hook test alone. Plan: SCENES.md S1 + head of S2, `hook-test/v11/NOTES.md`,
`hook-test/SOUND-v11.md`. No lines, no lip flap. Frames checked: every one of the 360 at 360 px, every cut strip,
full size at 6.0, 6.9, 8.7, 10.0, 11.9 s, Beta's morning face at 2x.

## 1. Verdict: PASS (conditional)

0 critical, 3 major, 7 minor. No continuity break, no MISMATCH. Every hook rule holds: Nani never appears (only the
planned wall shadow at 3.8 s), every drawing change is a hard cut, each thunder sits on its flash, no synthesized
whoosh/creak/slam (creak is the CC0 recording Robo9418 840331), the ring is the loudest moment and starts on the
light-up frame, it stops by itself 0.80 s after the cut. Fix the 3 majors before Sourabh sees it; the morning still
(#6) is the one a viewer will feel.

## 2. Issues

| # | Time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 0.00 | minor | frame 0 / preview | Frame 0 is very dark (luma about 26): as a feed preview it is a near-black blue rectangle with a door. | Accept for the hook (darkness is the point), but the cover must carry the post; or lift N1 frame 0 to about 32. |
| 2 | 1.60-2.50, 4.20-6.30 | major | dead element / "everything moves" | The curtain is ONE drawing, frozen mid-billow. On its beat (1.6 s, the wind gust peaks 1.90) it does not move at all, and it stays frozen in the air through the creep while the wind audibly dies. Reads as a still, and a curtain hanging in the air with no wind looks like a mistake. Frames: `f/049.png`, `f/180.png`. | Two or three drawn curtain states (down, half, up) hard-cut on the gust (1.6 / 1.8 / 2.0), and a "fallen" state for N4 from 4.2 on (wind is dying). If no new drawings: crop the curtain out of the creep framing from 4.2 on. |
| 3 | 3.00-3.80 to 3.80 | minor | continuity (door) | N2 shows the door half open; the flash cut to N3 shows it wide open. It reads as "the door kept opening in the dark", which works for the story, but the door changes state on a cut, not on screen. | Keep it (intended reading), or add one creak tail in the dark 3.3-3.6 so the extra opening has a cause. |
| 4 | 2.50 | minor | SFX sync | Thunder 1 crack rises at about 2.56, loud at 2.58-2.60: 2 frames after the first lit frame (2.50). Within the 2-frame gate; thunder 2 (3.84 vs flash 3.80) is tighter. | Optional: pull thunder3 30 ms earlier. |
| 5 | 6.30-7.00 | minor | camera | The creep is a 2D zoom on N4, so the foreground door leaf and its handle grow at the left edge (handle about 1/10 of frame height by 6.9 s) instead of sliding out as a real move forward would. Reads as a zoom, not something walking in. `full/creep2.png` in QA scratch. | Shift the creep's anchor right (toward his head) so the door leaf exits left by about 6.0, or crop it out from 4.6 on. |
| 6 | 8.80-12.00 | major | dead still / acting | The morning is a single drawing held 3.2 s with a 2.5% push: no "jerk up" (he is already upright), the open-mouth scream face frozen the whole time; after the ring stops (9.6) nothing on screen reacts for 2.4 s. Also the frozen scream reads slightly comic at phone size (head about 100 px wide). | Two or three drawings hard-cut: (a) 8.8 mid-jerk, torso still rising, scared; (b) about 9.6 on the ring stop, upright, breathing, eyes going to the window; (c) about 10.6 the breath out. At minimum one change on the ring stop. |
| 7 | 8.50-8.80 | major | safe zone | S1/S2 phone (the hook's key object) reaches x about 990 at y 880-1180: its right edge sits under Instagram's right-side buttons (x > 940, y 900-1500). Frame: `full/s2.png`. Builder already flagged this. | Shift the S1/S2 crop 60 px left or scale to 0.95; his face can lose a little of the left cheek, which is far from any UI. |
| 8 | 8.50-12.00 | minor | phone look | The lit screen is a pure white rectangle (no call UI). Fine at night as "light", but in the morning (still lit after the ring stopped) a blank white phone looks like a placeholder. | Night: keep. Morning: dim the screen after 9.6, or give it a tiny drawn call screen (our own UI, no Nani photo visible, she must not appear). |
| 9 | 8.80 | minor | sound | Ring 20 ms RMS -9 dB just before the cut, -11 to -12 dB just after: about 2 dB step on the picture cut (notes measured -0.8 in a 250 ms window). Not a jump a phone listener will notice, but the plan says equal. | Trim the morning reverb return 1.5 dB or raise the post-cut dry ring 1 dB. |
| 10 | 8.80-12.00 | minor | morning read | The morning reads as a different time (warm window light, sun on the floor, green outside), but the walls and ceiling stay a dull grey-brown; "bright" is only half there. | Lift the S3 grade (walls +10 luma, slight warm); keep the sun patch as the brightest area. |
| 11 | 7.00-8.50 | minor | light | When the phone lights at 8.50 the pillow gets a glow but his face gets almost none (it is 15 cm away). | Add a soft cold spill on the right cheek and ear on the S2 frames. |

## 3. Say-see table

No spoken lines in this render. Sound-on-picture only:

| Time | Sound | On screen | Verdict |
|---|---|---|---|
| 0.00-1.85 | door creak (recorded) | door swinging in 3 drawn states | MATCH |
| 1.60-2.20 | wind gust | curtain up (but frozen, #2) | MATCH (weak) |
| 2.50 | thunder 1 | flash 1, room + his sleeping shape | MATCH |
| 3.80 | thunder 2 (stronger) | flash 2, the long shadow on the corridor wall | MATCH |
| 7.00-8.50 | near silence (room tone, rain whisper) | his sleeping face, dark phone | MATCH |
| 8.50 | ring | phone lights the same frame | MATCH |
| 8.80 | ring carries; morning beds in | hard cut to morning | MATCH |
| 9.60 | ring stops (missed call) | nothing reacts on screen | MATCH (see #6) |
| 10.50 | cooker whistle, through the wall | off screen (kitchen), designed | MATCH |

## SFX table (cue, time, visual event, offset)

| Cue | Sound onset | Visual | Offset |
|---|---|---|---|
| creak | 0.00 | door moving, frame 0 | 0 |
| thunder 1 | rise 2.56, loud 2.58 | flash frame 75 (2.50) | +2 frames |
| thunder 2 | 3.84 | flash frame 114 (3.80) | +1 frame |
| ring | 8.500 (from -53 to -9 dB in one 20 ms window) | phone lit frame 255 (8.50) | 0 |
| ring stop | 9.58-9.60 | none (stops by itself, as briefed) | 0.80 s after cut |

## Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 12.000 s. Pass.
- blackdetect (0.2 s, 0.10): none. freezedetect (0.003, 1.5 s): none (the morning push keeps it just above the
  threshold; by eye it is still a held drawing, #6).
- flicker_scan: 1 flash frame at 3.833 s (74 -> 47): the designed flash-2 pulse. Pass.
- dropout_scan: 6 suspects, frames 75-77 and 115-117: both are the designed lightning pulses, viewed, correct panel. Pass.
- ebur128: -14.7 LUFS integrated, LRA 15.1, true peak -1.4 dBTP. Pass (hook mostly quiet by design).
- silence window 7.0-8.5: loudest 100 ms -49.2 dBFS, max sample 469 (never digital zero). silencedetect -45 dB/1 s:
  no hits. Pass.
- Dip before thunder 1: about -40 dB (2.30-2.50); before thunder 2: about -40 dB (3.60-3.80). Pass.
- Safe zone sheet: clean except #7.

## 4. What is good (do not break)

- The first second moves: push already running on frame 0, the creak from frame 0, door state cuts at 0.5 and 1.0.
- Room geography is consistent across all night panels and the morning (door, window, desk, bed, two prints,
  bookshelf, plant all in mirrored/consistent places; phone on the pillow at his picture-right in S1 and the morning).
- The shadow on the corridor wall at the flash is the strongest image; it stays out of the doorway, Nani is never shown.
- The builder's choice to cut to N4 at 4.2 instead of back to N2 was right: N2 would have shut the door again.
- The silence really is near-silent and alive, and the ring out of it is a true jump (about 40 dB in one frame).
- Ring stop as a mid-cycle missed call, 0.8 s after the cut, then the morning bed and the far cooker: ordinary
  world established fast.
