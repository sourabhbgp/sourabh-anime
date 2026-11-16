# Brief: Scene 1 slideshow v2: fewer, longer shots, every join smooth

Worker agent: never call the advisor. Do not commit. Do not edit konte.json or any frame.

Read first: `ANIM-BRIEF-S1-STEP1.md` (v1 brief), `anim/S1/S1-TIMING.md`, `anim/S1/build_slideshow.py` (reuse it; it
already zooms with sub-pixel LANCZOS boxes). Same audio, same 36.67 s scene, same output format.

## Sourabh on v1

"Too much is changing, it pains the eye. One frame, two frames, three, four: very fast. Change should be smooth;
transitions very smooth. It looks like it vibrates." v1 had 23 shots, hard cuts, shots as short as 0.3 s.

## v2 rules

1. **No shot under 1.5 s** (aim 2 to 4 s). 15 shots, not 23. The orchestrator's cut list (keep this order; times
   are guides, land lines and beats as in v1):
   | # | Shot | About |
   |---|---|---|
   | 1 | S1-00w wide | 0 to 2.0 |
   | 2 | S1-01 over her shoulder (her line 1 ends here) | 2.0 to 3.8 |
   | 3 | S1-02 his face, "Bhool jao mujhe" blow (a, b, c) | 3.8 to 6.5 |
   | 4 | S1-03c his line (c, d) | 6.5 to about 9.6 |
   | 5 | S1-03h his hand lifts toward her sleeve and stops (his line's last words run over it) | 9.6 to 11.3 |
   | 6 | S1-04s "Kaha tha to?", shrug | 11.3 to 13.1 |
   | 7 | S1-04e "Ab mann badal gaya", eyes | 13.1 to 17.1 |
   | 8 | S1-05t she turns away | 17.1 to 18.9 |
   | 9 | S1-05j her boot breaks his reflection (puddle step 19.27) | 18.9 to 20.4 |
   | 10 | S1-05p his hand in the foreground, she walks off | 20.4 to 21.9 |
   | 11 | S1-06 his gaze follows, then drops | 21.9 to 23.5 |
   | 12 | S1-07 knees give (a, then b by the splash 24.57) | 23.5 to 25.4 |
   | 13 | S1-07t knelt, pull back | 25.4 to 27.8 |
   | 14 | S1-08a, then S1-08d (the drop lands 30.37) as ONE shot: a dissolves into d | 27.8 to 31.2 |
   | 15 | S1-08g the grip, then S1-08r push in to the end (one shot, g dissolves into r) | 31.2 to 36.67 |
   **Dropped** (list them on the page so he can bring any back): S1-01f (her hand tightens), S1-03f (his half step,
   feet), S1-06w (him alone, wide), S1-07i1 (knee impact insert), S1-08i2 (puddle drop).
2. **Every join is soft**: a 0.4 to 0.5 s cross-dissolve between shots (no hard cuts at all in this version). Inside
   a shot, a pose swap (a to b) is a 10 to 14 frame dissolve, and only where the board has a real change; where the
   two plates differ a lot in position (ghosting), use the longer dissolve and place it on a still moment.
3. **Always moving, never shaking**: every shot a slow eased push or pull (the board's direction; about 1.00 to 1.06
   over 2 s, more on long shots), one continuous ease per shot (no speed change mid-shot), sub-pixel smooth. Check:
   render a 1 s strip of shot 7 and shot 15 at full res and compare consecutive frames: no jumps, no wobble.
4. Output `anim/S1/S1-slideshow-v2.mp4`, `S1-TIMING-v2.md` (one line per shot: number, ids, start, length), update
   `watch.html` to v2 (the cut list clickable, the dropped list under it), keep v1 files. The page server on 8771 is
   already running (scripts/serve_listen.py); do not restart it.

Report in under 8 lines: shot count, shortest shot, anything unsure. Then stop.
