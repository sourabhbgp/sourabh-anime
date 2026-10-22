# QA: v5 p3 draft 2 (`out/v5/p3-draft-2.mp4`, reel 49.082 to 72.983: 2026 call, the last diya, flame-out)

Reviewer: independent QA (reel-qa skill), 2026-10-22. Times are REEL seconds (local = reel - 49.082).

## 1. Verdict: FAIL (1 MISMATCH)

The last diya's flame burns on the tip of the match still held in her fingers, for the whole shot. The viewer sees an
old woman holding a burning match for 4.4 s and then the MATCH goes out, not the diya she lit for them. That
contradicts the storyboard ("65.70 the match flame dies"; the flame is born on the wick) and the point of S6.
Everything else is close: 1 MISMATCH, 1 major, minors.

## 2. Issues

| # | Reel time | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 66.60 to 70.983 (CF-6) | critical / MISMATCH | say-see, story read | The drawn white match stick stays in her LEFT fingers, dipped into the diya, after the match flame (`mf`) dies at 67.10. The diya flame (`fouter`/`fcore`) is anchored at the match tip, above the bowl rim, so through the push (67.18 to 69.60) and the flame-out it reads as a lit match in her hand. Frames `f2/p3_20.6.png`, zoom `f2/p3_flamezoom.png`, `p3_flamezoom2.png`. | No new image: (a) paint the white match stick out of `cf6-4x.png` as a patch (fingers stay, now just resting by the diya, as if she has just set it down) and cross-fade it in over 4 frames at 67.10 when the match flame dies; until then the drawn stick carries the match flame. (b) Move the diya flame's base down onto the drawn wick inside the bowl (about 10 px lower in CF-6 1x px, about 25 px at the end window), so the flame grows out of the diya. The smoke source (`SX`, `SY`) and the ember move with it. Re-check at full size at 67.5, 69.0, 70.9. |
| 2 | 66.183 to 67.6 (CF-6 wide) | major | light rule floor | Darkest frames with her face before the push takes her out: frame mean 3 to 6; face crop mean 20, max 69 of 255; the face is about 60 px wide. At phone size and low brightness her eyes and mouth do not read. Frames `f2/p3_17.3.png`, `f2/cf6face.png`. | Let the diya's warm pool (`pool2`) reach her face: widen it toward frame x 530, y 980 or add a second faint warm radial there tied to the same light value `Lt`, so face max reaches about 110 to 120 while the rest stays near black. |
| 3 | 49.082 to 50.75 (D1) | minor | script rule | The screen shows digits "9", "94", "947". SCENES-v5 says her phone screens show big plain contact names, no numbers (the storyboard shot 17 asks for digits). Three digits are not private data. | Accept as the storyboard's choice, or show dots / key-tone bars instead of digits and keep "BITIYA". |
| 4 | 49.082 to 66.183 | minor | join consistency | No film grain in p3, while p2 (just before) has it: the texture changes at the 49.082 join. Same note for the leaf: p3 fades it at 50.38 to 50.68 while p2 keeps it all year. | Make all parts match (one grain choice, one leaf rule). Recommended: p3's leaf behaviour is right; change p2 (see `qa-v5-p2.md` issue 3). |
| 5 | 55.1 to 58.0 (S26) | minor | everything moves | The background is dead still for about 3 s (no drift, no grain, no firework light between 54.13 and 58.38); only her face patches and flap move. Not a frozen frame (the face carries the beat), but the wall reads as a still. | Add the same subtle seeded grain p2 uses. Do not add firework light here: the decision beat 55.5 to 57.2 stays clean by design. |
| 6 | 50.75 to 64.933 (CF-4, S26) | minor | safe zone | The unlit diya in her lap (the "1" of the count) sits at y about 1480 to 1520, the top edge of the caption zone. It stays visible above the caption on most phones. | Accept, or shift CF-4/S26 up about 40 px (scale stays 1.0). |
| 7 | 59.0 to 60.7 (S26) | minor | taste | The open-mouth `m2` shape on "bas aise hi phone kiya tha" shows teeth and reads as a broad happy smile more than the "tender, slow" the script asks. | Use `m1` for most of that phrase (cap `m2` at 2 frames), so the smile stays small. |
| 8 | 49.082 | minor | join | The leaf "2024" is bright at p3's frame 0 after p2's last frames show it dimmed (p2 `ldim`). On a hard cut to a new shot it is small. | Goes away with p2 issue 3 (leaf gone before CF-3). |

## 3. Say-see table

| Reel time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 51.03 to 55.99 | Papa (phone): "Pranaam Amma ji! Happy Diwali! Woh andar mehmaanon mein hai... bulaaun?" | CF-4 (to 53.50) then S26: she listens, mouth closed (checked 54.58), blink 54.80, brows lift 55.65 on "bulaaun?" | MATCH (phone voice heard only) |
| 56.20 to 57.10 | (silence: the decision) | S26: lips part 56.20, eyes lower 56.70, small smile 57.10 | MATCH |
| 57.50 to 64.50 | Nani: "Nahi nahi, rehne do... bas aise hi phone kiya tha. Sabko Happy Diwali kehna." | S26, flap opens 57.47, closed in the 59.25 to 59.83 and 61.90 to 62.43 gaps (checked), eyes to the diya 62.00, smile back 62.40, drops 64.60 | MATCH |
| 64.933 | (thumb click) | cut to D2: right thumb on the red key, "BITIYA 00:14", screen goes dark from 65.20 | MATCH |
| 66.183 to 70.983 | (no words) | CF-6: match flare, flame, push, lean, flat, out | MISMATCH (issue 1: the flame reads as the match's) |

## 4. SFX table

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| tick | 49.132 | leaf turn 2024 to 2026 | 0 |
| keys x3 | 49.482, 49.932, 50.462 | digit + key backlight on each | 0 |
| keyclick | 64.933 | cut to D2, thumb on the end key | 0 |
| match | 66.183 | cut to CF-6, match flare | 0 |
| tanpura / push | 67.183 | push starts 67.183 | 0 |
| gust | 69.183 | flame leans and recovers | 0 |
| gust_out | 70.533 | flame bends flat | 0 |
| flame_out | 70.983 | black frame 657 (70.982); audio silence from 70.983 | 0 |

## 5. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo; 23.933 s (target 23.901). OK.
- Audio slice cross-correlated against `radio-C.wav` 49.082 to 72.983: lag 0 ms. OK.
- blackdetect: 70.98 to 72.98 (designed flame-out black; the smoke thread and the 0.3 s ember are there). OK.
- freezedetect (n 0.003, d 1.5): 54.92 to 58.42 and 59.18 to 60.68 flagged on the whole frame; regional check shows the
  face moves (flap and patches) through both, the background does not (issue 5). 70.98 on: designed black.
- flicker_scan: 718 frames, 0 flash. dropout_scan: 0 suspect.
- ebur128: -15.0 LUFS (quiet sad part; judge on the joined reel), sample peak -1.9 dBFS, LRA 8.1.
- silencedetect (-45 dB, 1 s): only 70.98 to 72.98 (designed true silence: RMS -108 dB). Under the call the bed stays.
- check_framing.py: ok (CF-6 push marked moving-shot). Safe-zone sheet: face, phone and screen text clear; issue 6.

## 6. Cuts (6 before to 12 after, every frame)

50.75 (CF-4), 53.50 (S26), 64.933 (D2), 66.183 (CF-6), 70.983 (black): all clean hard cuts, no strip, no double
exposure. The leaf is gone before the CF-4 cut.

## 7. Hands, phones, continuity (full size)

- D1, D2: the same black keypad with the orange band in her RIGHT hand (picture-right), screen up to her, right thumb
  on a key / on the red end key; the unlit diya in her LEFT palm; shawl on her shoulder. OK.
- CF-4, S26: keypad at her right ear (picture-left), back to camera, orange band, thumb hidden behind (back of the right
  hand to camera); unlit diya in her left hand in her lap; brown shawl over the saree, pallu on her head; bamboo stick
  leaning left of the door; charpai leaning at picture-left; no diyas anywhere (0 before the last one). OK.
- CF-6: ONE diya on the step's right corner, LEFT hand at the wick, RIGHT hand with the matchbox in her lap, shawl. OK
  apart from issue 1.
- Light by year: CF-4 frame mean 33, S26 36, CF-6 3 to 10, then true black. Her face in S26 stays readable (good).
- No em dashes, no Devanagari, no private data (the call timer "00:14" and three digits only).

## 8. Genuinely good (do not break)

- The S26 decision beat: listening, brow lift on "bulaaun?", lips part, eyes lower, small smile, all in silence before
  "Nahi nahi"; kept free of firework light.
- D2's "00:14" timer (the call she cut short) and the backlight dying 0.27 s after the click.
- Flame lean on the gust and the hard black frame-exact with the audio cut at 70.983; the short ember and the thin
  smoke thread over true silence.
- The CF-6 push timing and easing (67.183 to 69.600).
