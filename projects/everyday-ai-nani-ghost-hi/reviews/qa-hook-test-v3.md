# QA: hook-test-v3.mp4 (2026-10-26)

Independent QA, reel-qa skill. Spec: `hook-test/HOOK-TEST.md` (its exceptions judged as choices). Timecodes are global
in the comparison file (version A hook starts at 1.00 = f30, version B at 15.03 = f451), frames at 30 fps.

## 1. Verdict: PASS

0 critical, 0 major, 4 minor, 3 nice to have. Every v2 issue is fixed or written down as a choice. Nothing new blocks.
The one new thing worth fixing before Sourabh studies it frame by frame is the first 3 frames of the face rush (#1).

## 2. v2 issues, checked on v3

| v2 # | issue | v3 result |
|---|---|---|
| 2 | E3 decay dissolved over the empty room | FIXED. f125-132 (A) / f546-553 (B): E3 alone dims to near black (YAVG 79, 56, 32, 35 flicker, 31 ... 26), then a hard cut to the dark room at f133. No double exposure; E1/E2/E4 decays the same (f52-59, f76-83, f100-107). |
| 6 | push carried the card UI under Instagram's UI | FIXED, measured on every frame f180-351 and f600-784. Caption text bottom (descender) at y 1483 at rest, worst y 1490 at f350/f783 (last frame before the rush): 10 px above 1500. Icons x 883-920 at rest, worst x 932 at f351: left of 940. Only the progress bar (y 1516-1518 at the end of the push) and the card's own edge line (about y 1535) cross 1500: the progress bar is a written exception, the edge is a 1 px line. |
| 4 | straight shoulder edges in B3/B4 | FIXED. Full size (and at 2.5x brightness) f212 and f227: the side fade is a curve that widens upward from the bangles, no straight vertical edge. Frames: `sh_212.png`, `shb_212.png`, `shb_227.png`. |
| 7 | rush on the pitiful B4 face | FIXED as specced: hard cut B4 to B3 at f351 / f784, the rush runs on B3 (f351-356), held f356-370, black f371-375. |
| 3 | B1 arm rectangle inside the card | FIXED. f190 at 2.5x brightness (`b1arm.png`): the sleeve fades down into the card's room by about y 1090, no hard vertical or horizontal edge. |
| 9 | digital silence before the rush (B) | FIXED. After line end the room holds at -40 to -44 dB RMS (A f336-350, B f767-783); never below -48 dB inside a hook. The only digital silence is on the label cards (comparison file only). |
| 1 | dark room read as black | FIXED. Dark room YAVG 31.7 (v2: 25). At phone size bed, quilt, door, lamp and candle all read (`dark.png`). |
| 5 | still mouth under the line | Now a written choice (HOOK-TEST.md exceptions): judged as executed, mouth stays still. |
| 8 | B1 clay-like hand | Unchanged, still nice to have (#6 below). |
| 10 | 1-frame rewind flashes | Unchanged, still nice to have (#7 below). |

## 3. Issues (by time)

| # | timecode (A / B) | severity | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 11.70-11.80 (f351-354) / 26.13-26.23 (f784-787) | minor | layering / matte | First 3 frames of the face rush: the B3 layer scales around her eyes while the card stays, so her body slides DOWN through the card. f353/f786: the card's top edge line and frame show through her sari, her hands let go of the edge and sit over the card's room, and a dark rectangle (B3's black lip strip below the grip row) covers the room between her hands. At speed it is 0.1 s, but stepped through it reads as a compositing slip, not as her lunging out. Frames: `rush4.png`, `f353.png`, `f786.png`. | In `render_hook.py`, on the rush start: drop the card (and its UI and edge line) under the B3 layer and fade it out over the first 2 frames, and fade the lip strip's alpha to 0 at f351 (or crop B3 at its grip row during the rush), so only her face and body scale toward the lens over plain dark. |
| 2 | 7.07-7.57 (f202-226) / 21.10-21.60 | minor | sound | The stinger swell sits at a flat -14 dB RMS from f202 (right after the creak), before the B3 cut at f212; at B4 (f227) it fades over 7 frames instead of cutting off. Same as v2's SFX note. | In `mix_hook.py` start the stinger at the B3 cue (f212) and end it with a 1 to 2 frame fade at B4. |
| 3 | 13.13-14.03 / 27.57-28.47 | minor | text | "3 din pehle..." is on screen 0.9 s (spec choice); the skill's floor is 1.2 s. Three short words, readable, but tight on a first watch. | Hold it 1.2 s (or accept as a test-only choice; decide before the real reel). |
| 4 | 7.57-11.70 / 21.60-26.13 | minor | taste | B4 (one still, slow push to 1.03) still reads as a worried, pleading grandma for 4.1 s (B: 4.5 s). The rush face B3 is better but its round open mouth is closer to "startled" than "threat". Works as a sad-ghost hook; it is less scary than it could be. | Optional for the real reel: a B4 redraw with a flat unblinking stare, mouth closed, head tilt kept. Not needed to judge A vs B. |
| 5 | 1.97-2.00 etc. (f59->60, f83->84, f107->108, f132->133) | nice to have | grade | Each decay ends darker (YAVG 26) than the dark room (32), so the room steps back up by 6 luma on the cut. Reads like eyes adjusting; barely visible. | End the decay at the room's level (about 31) or accept. |
| 6 | 6.17 (f185-199) / 20.20 | nice to have | art consistency | B1's hand is still the smooth grey CG claw, a different style from the B2-B4 hands. Anatomy correct (5 digits, bangles match). | Redraw B1 in the B2/B3 style when the real reel's art is made. |
| 7 | 12.93, 13.07 (f388, f392) / 27.47 (f824) | nice to have | flashes | Rewind replays the lightning as single bright frames (luma 33 to 74 / 120). Designed, but 1-frame flashes. | Hold each reversed flash 2 frames or clamp to about 60. |

## 4. Say-see table

| time | words | on screen | verdict |
|---|---|---|---|
| A 8.33-9.16 | "Beta..." | B4, mouth still (written choice) | MATCH |
| A 9.95-10.68 | "aa jao" | B4, slow push | MATCH |
| B 22.39-23.15 | "Beta..." | B4 | MATCH |
| B 23.87-25.24 | "is Diwali aa jaun?" | B4 | MATCH |

## 5. SFX table (onset = largest peak rise in the window)

| cue | A frame | B frame | visual event | offset |
|---|---|---|---|---|
| thunder 1 | f45 | f466 | flash0, empty room | 0 |
| thunder 2 | f69 | f490 | flash1, doorway (second hit on the second pulse f71-72) | 0 |
| thunder 3 | f93 | f514 | flash2, near bed | 0 |
| thunder 4 | f114 | f535 | flash3, leaning in | 0 |
| slam (low) | f185 | f606 | B1 hand bursts out | 0 |
| creak | f200 | f621 | B2 grip | 0 |
| slam (full) | f351 | f784 | cut to B3 + rush | 0; loudest hit (-6 dB RMS vs thunder -13/-14) |
| whirr | f376 | f808 | rewind | 0 |

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 28.467 s (854 frames) = cues.json total. PASS.
- blackdetect (pix_th 0.02, d 0.1): only 12.37-12.53 and 26.80-26.97 = the 5 planned pure-black frames per version
  (f371-375, f803-807). PASS.
- freezedetect (n 0.003, d 0.5): none (grain keeps holds alive). PASS.
- flicker_scan: 11 flash frames: the 8 lightning first pulses (designed, now flagged because the room is brighter) and
  the 3 rewind frames (#7).
- dropout_scan: 34 suspects, all looked at: lightning pulses, rush scale frames, rewind frames. No missing layer.
- ebur128: integrated -15.0 LUFS, true peak -1.5 dBTP, LRA 11.4. PASS (within about 1 LU of -14 for a test file with
  2 s of silent label cards).
- silencedetect (-45 dB, 0.3 s): only the two label cards. PASS.
- Text: Latin only, spelled right, no em-dash, no Instagram logo, no real names.
- Hands at full size (f212, f227): 4 fingers over the edge per hand, thumb toward the centre (correct for fingers
  pointing down, back of hand to camera), red bangles on both wrists in every pose.
- Cuts B1/B2, B2/B3, B3/B4 (f197-202, f209-214, f224-229): clean hard cuts, no leftover strips.
- Not run: `check_framing.py` and `safe_zone_sheet.sh` (they need a storyboard this test does not have); safe zones
  measured on every frame instead (section 2).

Frame files: `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/9cba8ade-d0a0-4a18-8871-a8abd408e89f/scratchpad/v3/`
(`f/` every frame 360x640, `full/` full size f180-421 and f600-853, plus the named crops above).

## 7. What is good (keep it)

- The lightning now goes out like lightning: each lit shot dims on its own and the dark room cuts back in; no ghost fade.
- The dark room is readable but still dark; she gets closer in every flash; thunder lands on the first bright frame
  every time.
- The push stays inside the safe zones with the 1.03 cap; the card at rest and its UI are clean.
- Shoulders fade on a curve, the B1 arm melts into the card's room, the grips sit right on the card edge.
- The rush on B3 with the one full slam, the 5 black frames, the rewind and the room floor all run to the frame.
