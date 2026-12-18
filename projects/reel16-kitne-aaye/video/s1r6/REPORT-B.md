# Builder B, round 6 (self-check only, a fresh checker has not looked)
Files in `video/s1r6/`, 1080x1920, 30 fps, silent. Strip of the new drawings in film order: `strip-B.jpg`.

| File | Frames | Film frames (r6) | Spare |
|---|---|---|---|
| `S1-04-r6.mp4` | 72 | 471 to 542 | none |
| `S1-05-r6.mp4` | 49 | 543 to 591 | none |
| `S1-05h-r6.mp4` | 85 | 592 to 668 | 8 after (to 676) |
| `S1-07-r6.mp4` | 143 | 771 to 893 | 8 before (from 763), 12 after (to 905) |

## What changed
- **04:** the hand comes from below the bat (471, 475), fingers go over (478) and close (481, 483). Turn 511 to 524, six drawings; the bat sinks first. Her arm goes down in three steps and is at her side from 520. Toe on the rug 525 to 532, then the lift in three steps.
- **05:** Papa's hand comes in and closes in four steps (543 to 551). The bat and the boy's fist go up together (554, 556) and stop for 6 frames. His fingers open in three drawings (562, 564, 566) and slide down (568, 570, 572). From 572 his hands are r4's.
- **05h:** hands and forearms are smaller. Fingertips stay on the bat up to 603 and open in two steps (598, 601). The bat leaves at 604. The ending is half closed and empty from 639. All hand drawings sit on one body, so shirt and trousers do not jump.
- **07:** Papa's arm comes down 775 to 791, his head tilts 795 to 799 and he listens to 841. The arm goes up again 842 to 855. The pat stays where it was.

**Not ordered:** his sister's arm is at her side in 05 too, or it would jump at the cut. In 05h the shirt folds were redrawn and the bat swings 1.5 degrees after it is free.

## For the sound (film frames)
Fingers closed on the handle 483 | her hand off, bat sinks 511 | toe on the rug 525 | lift 533 | Papa touches 547 | his grip closes 551 | the pull 554 to 561 | fingers open 562, 564, 566 | slide 568 to 572 | bat leaves his hands 604 | Papa's hand leaves the bat 775 | hand back on the bat 855 | pat: up 858, down 862.

## Checked
- Frame count, size and frame rate of all four files. No frozen frame.
- 07 against the old shot before compression, 17 frames spread over the shot: the boy is the same (difference 0); changes only in x 110 to 616, y 409 to 1130, round Papa.
- Hands looked at enlarged, in stills and in frames taken from the 04 and 05 files: five fingers, thumb side, grip. The last 05h hands were looked at before the render.
- The cuts 542/543 and 591/592 as still pairs. Strips at small size: grip, turn, pull and letting go read.

## Not checked
- I saw frames in order, **not running video**. The weight of the pull and the speed of the turn must be judged in motion.
- 668 to 06 and 06 to 07 with S1-06 beside them. Bat length was not measured again (the bat is one fixed picture that the drawings were fitted to).

## Weak, in order
1. 04, 471 to 475: the palm turns over in one step.
2. 05h, 597 to 598: the hands drop about 5 % of the picture height in one step while the bat rises.
3. 05, 570 to 572: sleeve, arm colour and eyes change a little where r4's drawings begin. 562: one finger is out alone for 2 frames.
4. 04: shirt folds still change with the turn drawings; small broken fold lines at his left sleeve at 471 and 475.
5. 05, 551 to 567: the far hand's fingertips do not ride up with the bat (19 px of the drawing).

Rebuild from the project root with `.venv-parler`, in `workB/`: `final04.py`, `final05.py`, then `shots.py 04|05 write`, `shot05h.py write`, `shot07.py write`; checks `prove07.py`, `after.py`. `write` refuses to overwrite a file.
