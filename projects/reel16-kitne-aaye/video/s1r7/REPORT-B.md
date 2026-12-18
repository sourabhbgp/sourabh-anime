# Builder B, round 7 (self-check only, a fresh checker has not looked)
Files in `video/s1r7/`, 1080x1920, 30 fps, silent. Strip in film order: `strip-B.jpg`. **S1-05 has no r7: use `video/s1r6/S1-05-r6.mp4`.**

| File | Frames | Film frames | Spare |
|---|---|---|---|
| `S1-04-r7.mp4` | 72 | 471 to 542 | none |
| `S1-05h-r7.mp4` | 85 | 592 to 668 | 8 after (to 676) |
| `S1-07-r7.mp4` | 143 | 771 to 893 | 8 before (from 763), 12 after (to 905) |

## What changed
- **A2, 05h:** a thumb and four fingers on both hands in every drawing, counted enlarged, also where the hands hold the bat. Three drawings had the little finger missing or as a thin sliver (616, 633, 639): drawn new.
- **B2 and weight, 05h:** hands and bat go up together in two steps (594, 596). He holds on until 605 while the wood creeps, then slides. 606 the end of the bat runs through his hands, 608 only fingertips, 610 empty and still high, 613 half sunk, 616 down. The bat now leaves his hands at **609** (r6: 604).
- **B1, 04:** the old 471 drawing is out; 475's holds from 471 to 477 and its sleeve folds are whole. From 478 on the film is r6's.
- **A1, 07:** boy and room together are 15 % larger from the first frame. The room is shifted 78 px right, so the taped end of the bat stays inside, and the boy 78 px up, so his sleeve hem stays in. Hair and the whole bat are in frame. The arch from 06 is out of the picture.
- **07, Papa:** the arm comes down once, 775 to 791, and stays down. His head goes toward the boy 795 to 799. One nod 857 to 863. He does not touch the bat again.

**Not ordered:** the greener patch on the almirah (on the leave list) is evened out while I was in that layer.

## For the sound (film frames)
- 04 and 05 as in r6: 483, 511, 525, 533 | 547, 551, 554 to 561, 562, 564, 566, 568 to 572.
- 05h: lifted with the bat 592 to 596 | wood slides in his hands 600 to 608 | **bat leaves his hands 609** (was 604) | hands down 616.
- 07: Papa's hand leaves the bat 775, arm down 791, nod 857 to 863. **No pat any more.**

## Checked
- Frame count, size, frame rate. No two frames in a row are identical.
- 04: only 471 to 477 differ from r6. 05h: from 624 the head is r6's (differences only at the level of compression). 07: the boy's face in 6 frames, scaled back, matches r6.
- Cuts as still pairs: 542/543, 591/592, 668, 770/771. 770/771 reads to me as a new, closer angle.

## Not checked
- I saw stills in order, **not running video**. To judge in motion: the two steps up at 592 to 596, the sinking at 610 to 616, the cut 770/771, the nod.
- Not seen joined with sound or with Builder G's S1-00.

## Weak, in order
1. 07: the nod is one drawing down and one back up, no drawing between. It is small and soft, but it may look quick.
2. 05h, 605 to 606: thumb and first finger come off the bat in one step.
3. 04, 477 to 478: the hand goes from below the bat to over it in one step. With 471 gone, his hand also starts right beside the bat.
4. 07: the camera moved closer by enlarging the picture, so room and Papa are slightly softer than in r6.

Studio: 12 new stills, ids `..-r7-..`. `S1-04-r6-reach` and the r6 stills of 05h and of Papa's arm going up again are no longer what the film shows.
Rebuild from the project root with `.venv-parler`, in `workB/`: `final04.py`, then `shots.py 04 write`, `shot05h.py write`, `shot07.py write`; checks `after.py`. `write` refuses to overwrite a file.
