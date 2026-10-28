# QA: out/s2-v1.mp4 (hook v11.9 + S2 v1), S2 and the join (2026-10-29)

Independent QA per `.claude/skills/reel-qa`. Scope: 20.8 s to 36.7 s plus the 20.8 join. The hook (0 to 20.8) was
already QA-passed and was only checked at the join.
Frames: every frame 600 to 1100 extracted (scratchpad `qas2/f/`), plus a per-frame difference and luma log.

## 1. Verdict: FAIL

0 critical, 4 major, 7 minor. It fails on more than 3 majors. There is no MISMATCH and no continuity break of a prop's
state. Audio and lip sync are good. Two of the majors are cheap to fix, and none needs the approved audio changed.

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 20.80 (f624) | minor | join / continuity | The Y4 to Y8 cut-in is about 1.25x, but Y8 is a new drawing, not a push. Stubble appears on his chin, the hair over the forehead changes, and the grade jumps (mean luma 108.7 to 115.4, Y8 warmer). It reads as a cut, not a glitch. | Match Y8's grade to Y4's last frame (about -6 luma, less warm). Optionally soften the chin stubble on Y8 so the face matches Y4. |
| 2 | 20.95 to 21.05 | minor | say-see | The gulp is loud (-11.8 dBFS 50 ms RMS), but nothing moves on screen: mouth closed, no throat or jaw beat. | Add a 2 to 3 frame jaw or throat dip on the gulp, or accept it. |
| 3 | 20.8 to 24.3 | minor | say-see | In Y8 (and in Y4) his pupils look down-left, away from the phone at picture-right, while he "reads" Nani's number. | If Y8 is ever redrawn, put his eyes on the screen. Not worth a redraw alone. |
| 4 | 21.67 to 23.93 (f652 to 716) | **major** | lip flap / composite | Mouths-Y8 state 3 (wide) is a big yawn or shout shape on a nervous, near-murmured line. It plays on about 40% of the speaking frames (face does not match the voice's intensity). Its lower-left outline is feathered away by the mask, so the tongue fades into the skin with no lip line. Frames: `qas2/face8.png`, `qas2/seam8.png` (middle = f655). | Cap Y8 at state 2 (map RMS above 0.62 to state 2, or rescale the thresholds so state 3 never fires on this line). If state 3 stays, tighten the mask feather on its lower edge so the drawn outline survives. |
| 5 | 24.30 to 25.23 (f729 to 756) | **major** | text on screen / pacing / continuity | The Recents press (0.47 s) and "Calling... Nani" (0.47 s) are both under the 1.2 s minimum. The whole tap-and-call action takes 0.93 s, which feels rushed. "Calling..." is small (about 24 px cap height), so 0.47 s is not enough to read it. Between the two inserts the phone also jumps from picture-right to picture-left, with a different tilt and grip. The tap has no finger: only a highlight and a ripple, with the thumb far away at the top right. Frame: `qas2/ui.png`. | Keep the audio as it is. Put the calling UI on the SAME PV plate (screen swap, no cut, no phone jump), and hold "Calling... Nani" through the ringback (24.75 to about 26.35). Then cut to Y5 about 0.2 s before the operator starts (26.55). Y5 drops to about 2.8 s, and the ring is heard while "Calling" is on screen. Optional: a 3-frame thumb dip onto the Nani row on the press. |
| 6 | 25.23 to 29.17 | minor | pacing | Y5 runs 3.9 s on one drawing with only a push. That is acceptable under the operator line. | Fix #5 cuts Y5 to about 2.8 s. |
| 7 | 29.17 to 33.77 (f875 to 1012) | minor | pacing / reaction | Y6 holds 4.6 s with only a 1.00 to 1.05 push. While Mummy calls "Beta, utho!", his eyes stay on the ceiling until she has finished. The next visual event comes 4.6 s later (target 2 to 3.5 s). | Move the Y7 cut to about 30.3 s, on "Beta". His head turns to her voice on his name, and he listens through her line in Y7 with the mouth closed. Y6 becomes about 1.1 s (the stare plus the cooker). |
| 8 | 33.77 (f1012 to 1013) | **major** | cut / framing | The cut from Y6 to Y7 is a jump cut on the same angle. Y6 ends pushed in to 1.05 and Y7 starts at 1.0, so the whole room (posters, shelf, curtain) jumps about 5% while only his head should turn. It reads as a glitch, not a pose swap. Frame: `qas2/pair1013.png`. | Start Y7 at Y6's end scale and offset (register Y7 onto Y6's last frame) and continue the push from there. Then the room holds and only the head changes. Or use a 6 to 8 frame dissolve. |
| 9 | 29.17 to 36.70 | **major** | safe zone | In Y6 and Y7, his hand and the face-down phone (the object of the beat) sit at about x 830 to 1060, y 1380 to 1560. That is under the right icon column (x > 940, y 900 to 1500) and partly under the caption band (y > 1500). Frame: `qas2/safezone.png` (panels 5, 6). | Reframe Y6 and Y7 about 120 px left and about 60 px up (or add room on the right as was done for S1/S2 in v11.1). Keep the phone and fingertips inside x 940 and y 1500. |
| 10 | 20.8 to 24.3 | minor | safe zone | Y8's phone back reaches x about 982 at y 900 to 1120, in the icon column. It is not essential content (the screen faces him). | Shift Y8 about 50 px left, or accept it. |
| 11 | 34.73 to 34.83 (f1042 to 1046) | minor | lip flap composite | On mouths-Y7 states 1 and 2, the sheet's soft lower-lip shadow floats about 10 px below the drawn mouth, separate from it. Frame: `qas2/seam7.png` (2nd and 3rd). | Mask out the lower-lip shadow on those states, or move it up to touch the lip. |

## 3. Say-see

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 20.95 to 21.05 | [gulp] | Y8, mouth closed, no swallow | MATCH (minor #2) |
| 21.65 to 22.88 | "Nani ka number..." | Y8, lip flap: closed until f649, opens f650 (21.667) on the first syllable, open on syllables | MATCH (mouth onset +0.02 s) |
| 22.90 to 23.27 | (pause on the dots) | Y8, true closed line f687 to 698 | MATCH |
| 23.30 to 23.97 | "teen baje?" | Y8, opens f699 (23.30), closes f718 (23.93), audio ends about 24.0 | MATCH |
| 24.45 | (tap) | PV Nani row highlight f734 to 737 | MATCH (no finger, #5) |
| 25.20 to 26.2 | ringback | Y5 from 25.233 (Calling screen ends 1 frame after the ring starts) | MATCH (see #5 for the better spot) |
| 26.55 to 29.1 | Operator: "The number you are calling is switched off." | Y5, phone at his right ear, no lip flap, eyes up | MATCH (planned voice-over on the phone) |
| 29.60 | cooker whistle (off screen) | Y6, phone on chest | MATCH (cause set up in the hook, through the wall) |
| 30.05 to about 33.4 | Mummy (off screen): "Beta, utho! Kab se phone kar rahi hoon. Jhalar lagani hai!" | Y6, he stares at the ceiling, no reaction to his name | MATCH (planned off screen; reaction late, #7) |
| 34.75 to 35.9 | "Aa raha hoon!" | Y7, head turned to the kitchen, lip flap opens f1042 (34.73), closes f1080 (36.0), true closed after | MATCH |

The mouth strips were checked frame by frame (`qas2/m8.png` f644 to 723, `qas2/m7.png` f1036 to 1095). True closed
lips show in every pause and after both lines, the mouth is open on syllables, and every state is held for at least
2 frames. The composite touches the mouth region only, and the eyes and nose stay stable across states. The only
seam problems are #4 and #11.

## 4. SFX and sound

| Cue | Time | Visual | Offset |
|---|---|---|---|
| ringback | 25.20 | cut to Y5 at 25.233 | 1 frame early (fine) |
| operator | 26.55 | Y5, phone at ear | n/a |
| cooker | 29.60 | Y6 (off screen, wall) | n/a |
| Mummy far | 30.05 | Y6 (off screen) | n/a |

The voices are clear. The bed continues across 20.8 (the same files, sample-continuous per the notes). 50 ms RMS
around the seam: -24 to -28 dBFS against -23 to -27 before it, with no hole. No music in S2. No clicks heard in the
measured envelope.

## 5. Join (20.8)

Hook end Y4 into S2 Y8: same room, same morning light, same costume and phone hand, and the bed is continuous. The cut
from Y4 to Y8 is a clean cut-in (no pop, no double exposure, no uncovered strip in f618 to 636). The only issues are the
small grade step and the redraw differences in #1. The line "Nani ka number" follows "Nani 3:12 AM" in the hook
naturally, with no repeated or skipped beat. It plays as one reel.

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 36.700 s, 1101 frames.
- blackdetect (d 0.2, pix_th 0.10): none. freezedetect (n 0.003, d 1.5): none (grain and the pushes keep every shot moving).
- flicker_scan: 0 flash frames. dropout_scan: 10 suspects (f108 to 111, 150 to 153, 298 to 299), all inside the hook, which already passed. None in S2.
- ebur128: -13.9 LUFS integrated, true peak -1.5 dBTP. silencedetect (-45 dB, 1 s): no silence.
- check_framing.py: ok (all camera scales <= 1.1).
- Per-frame difference: cuts only at f624, 729, 743, 757, 875 and 1013. Every other frame is 3 to 4 (grain, push, lip flap).
- Not done: watching it end to end in QuickTime (this agent cannot play video). The frame log shows no frozen or repeated stretch.

## 7. What is good (keep)

- Lip sync is tight: the mouth opens within 1 frame of each line's onset, the dots pause is a true closed mouth, and
  the lips are closed after each line.
- The right hand is consistent through every shot: the phone in the right hand in Y8, at the right ear in Y5, face
  down under the right hand in Y6 and Y7. In the POV inserts the grip is a right hand (fingers wrapping the left
  edge, the thumb and palm on the right).
- The Recents UI is clean and readable: "Mummy, Missed call, 8:04 AM" and "Nani" in red with "3:12 AM", inside the
  safe area. The "8:05" clock is consistent with Mummy's call.
- The Y5 phone-at-ear drawing and Y6's stare at the ceiling carry the "switched off" beat well. The audio clock
  (approved) is untouched and well placed.
- The backgrounds are stable within every shot (no part-warps).
