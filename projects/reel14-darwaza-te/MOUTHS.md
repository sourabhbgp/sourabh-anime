# Mouths: Darwaza Telugu v1b on the r14p picture (job 1, step 9). No picture was changed.

How it was checked: every on-camera talking shot, frame by frame (30 fps mouth crops), against where the Telugu voice
sounds (over -32 dB). Frames are r14p frames. The picture's mouths are the Hindi ones, so inside a phrase the flaps do
not match Telugu vowels; that is normal dub looseness and is not listed. Nothing is off by more than 9 frames (0.3 s).

| rank | line | shot | frames | what is wrong | how bad |
|---|---|---|---|---|---|
| 1 | 09 Choosthaanammaa | his desk, close | 1261 to 1269, 1274 to 1278 | 9 frames talking with a shut mouth, then 5 frames moving in silence | noticeable, close face |
| 2 | 24 ...evaru meeru? | her at the door, close | 3018 to 3022, 2991 to 2994 | 5 frames shut on "evaru"; 4 frames moving after "Cheppandi" | small, but a key line |
| 3 | 10 ...pothaale | her on the phone, close | 1505 to 1511 | 7 frames moving after the word ends (the shot is already pulling away) | small |
| 4 | 20 mellagaa kottu | her on the phone, close | 2567 to 2572 | 6 frames moving after the word ends | small |
| 5 | 16 chaduvuthaadu | her at the gate, close | 2144 to 2149 | 6 frames moving after the word ends | small |
| 6 | 22 vaccheshaadu | her rising, full figure | 2839 to 2846 | mouth still open 7 frames after the word ends; the face is small, reads as joy | tiny |
| 7 | 25 kodukuni | his crying close | 3203 to 3207 | 5 frames moving after the word ends | small |
| 8 | 06 cheripoyaanu | the airport, medium | 970 to 975 | 6 frames shut on the last "aanu" | tiny |
| 9 | 19 ayipoyindaa | her on the phone, close | 2437 to 2441 | 5 frames shut on the last "daa" | small |
| 10 | 20 vaccheyi | her on the phone, close | 2482 to 2485 | 4 frames moving after the word ends | tiny |
| 11 | 18 elaa unnaav | his office, medium | 2353 to 2356 | 4 frames shut on the last "aav" | tiny |
| 12 | 28 ...vellandi, baaboo | the last line, two-shot | 3696 to 3699 | 4 frames moving after the word ends | tiny |

Fine as they are: 01 (hook), 03, 04, 13, 14, 17, 21, 23, 26, 27. Mouth not on camera: 02, 05, 07, 08, 11, 15.
Line 12: the curly boy's mouth is drawn open the whole time, in the Hindi too.

## How to fix (if Sourabh wants it)

- No new art. Every shot already has its closed / mid / open mouths; only the order and timing of those drawings change.
- Rank 1 and rows 4, 9, 10, 11: re-chart the flap on `audio/te-voice.wav` (per-frame level, picture 1 frame ahead) in the
  posted shot's own build chain and splice only that shot into r14p (`fix only the shot`).
- Rank 2 and rows 7, 12 (scene 10): `reel14-darwaza/video/r14o/build/o10fix.py` already holds per-frame mouth charts for
  scene 10; write Telugu charts for these frames, with `video/r14p/build/p10fix.py`'s whole-mouth pastes on top.
- Cheaper for the "moving in silence" rows (3, 4, 5, 6, 7, 10, 12): paste the shot's closed mouth over those 4 to 7 frames.
- Rows 4 and 9 can also be closed from the sound side by moving the last phrase 0.1 s; say so and it is a 2 minute rebuild.

## Hindi text visible in the picture

None seen (contact sheets at 3 frames a second, scenes 1 to 10). The airport signs are icons; the phone screens have no words.
