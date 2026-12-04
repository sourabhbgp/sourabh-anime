# Hook v8: build fixes (from the blind judges on v7c)

Never call the advisor. You build hook v8 from v7c (`video/hook/build.py`, `NOTES.md`). Read the three judges in
`reviews/blind-hook-v7c/` and, when it lands, `reviews/qa-hook-v7c-independent.md` (fold in its critical/major fixes).
You own the picture AND the sound edits for v8 (use `sound/hook/mix_hook.py`, skills `sound-mix`, `sound-ambience`).
Never overwrite renders or v2 sound files: write `hook-v8.wav/.json` and `video/hook/hook-v8.mp4`.

Fixes, all approved:
1. **No body fade at the end.** Drop the placeholder dissolve. The hook ends on H9: she reaches, the fingers stop,
   hold, then a short fade to black (about 0.4 s). All three judges read the fade of her body as death or a ghost.
2. **Reorder so the finger lift comes before the run:** H6 (laugh, "Aa rahi hai!") > H7 (press, the finger lifts
   on the first "Bhaag", the bell stops DEAD on that frame, the arm swings away) > H6c (the boys turn on the second
   "bhaag") > H8 run. The ringer's line keeps its take and timing; move the bell stop to the new lift frame. Judges
   found the old order repeated.
3. **H9 closer and alive:** start the H9 push closer on her (she read "tiny"; frame her body and hand bigger, the door
   and the light line still in frame), keep the slow push. Under the silence: her faint, shallow breathing and a slow
   clock tick (free sources, never looped audibly); one far crow stays. Two judges felt the audio had dropped.
4. **H9 hand swaps:** hard swaps or a 3-frame mix, no doubled fingers.
5. **New drawings, being drawn now by another agent** (use them when they land in `board/frames/`):
   S1-H1a0 (her eyes on the son's photo first, about 0.4 s, then H1a to the door); S1-H6r1/S1-H6r2 (the ringer
   laughing with his body: swap with the boys' laugh drawings so he never stands frozen); fall in-betweens
   S1-H4F12, F23, F34 (play F1, F12, F2, F23, F3 hold, F34, F4 so it reads as one fall). Build everything else
   first; drop these in as they arrive.
6. The smallest boy's face under the right buttons in H6c: shift the framing if it can be done inside the clamp;
   otherwise note it.
Run your own reel-qa pass, then report in plain words: path, length, what changed. Stop.
