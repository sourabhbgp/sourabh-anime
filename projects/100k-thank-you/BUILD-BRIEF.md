# Build brief (animation). Read COMMON.md, PLAN.md, sound/timing.json, then load reel-art, hand-action, hair-wind, reel-expression and the
anime motion notes (docs, skill "reel" step 8). All 7 key frames in board/frames are APPROVED: never redraw or restyle them; animate them.
Sourabh approved voices, timing and the song (Edits, "Salaam Rocky Bhai"): the cut frames below are fixed.
30 fps, 1080x1920. Shots (frames, end exclusive): S1-01 0-71, S1-02 71-192, S2-01 192-282, S2-02 282-357, S2-03 357-585, S2-04 585-627,
S2-05 627-750. Music hits: 0.5 s foot, 1.63 s foot two, 6.4 s stop, 20.9 s restart, 21.28 s bag lands on the shoulder.
You own only the shots in your prompt. Deliver out/clips/<shot>.mp4 (exact frame count, no audio, H.264 crf 12) plus anim/<shot>/ (patches,
build script) and one check strip per shot: anim/<shot>/strip.png.
Method (PLAN.md "How each hard thing is solved" has every patch): keys upscaled once (Real-ESRGAN, scripts/upscale_art.sh); patches by
Codex in-place edit of the key, pasted through one soft mask so every other pixel stays the key; held drawings on twos or threes; mouths
from the voice loudness (scripts/lipflap.py), lips closed in silence; slow push sub-pixel smooth (no jitter) and always moving; steady
background: nothing shimmers, warps or rotates. Images: up to 3 at once for you (another builder runs too). One try per hard move, then
the PLAN.md fallback; say which you used. Never a video model.
The end text "100K. Thank you." is added by the S2-05 owner (PLAN.md numbers, Baloo 2 from an existing reel's fonts, frames 672 on).
Check: step through your strip at full size (hands, double edges, mouth on each word, feet order, jumps at cuts). First render in 30 min.
Report per shot: done / fallback used / what is weak, one line each.
