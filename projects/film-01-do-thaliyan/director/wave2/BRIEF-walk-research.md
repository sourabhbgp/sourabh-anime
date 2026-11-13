# Brief: RESEARCH, how to make a smooth walk from AI still images (read-only, write one report)

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/`. Do not commit, no advisor, no
other agents, no em-dashes. Do NOT generate images. Use web search and fetch.

## The problem
S1-34: a milkman (about 50) walks his bicycle right to left along a lane for 3 s, 16:9, flat TV-anime cel figure on a
painted background. We make frames with an image model (Codex/gpt-image) as in-place edits of our sharp still, then
composite in code. Two builds failed. Sourabh: "vibrating too much, painful for the eye, not smooth"; "after half of
the video the head size increased"; "you are trying to cut and paste things ... it is not working".
What we did (see `prod/cuts/S1-34/NOTES.md`): one rigid body drawing (torso, head, bicycle) slid as a layer, separate
leg drawings swapped under it (cut out by colour), a separate head-turn patch pasted at f33, holds of 3 to 5 frames.
Also read `lab/gif-test/REPORT.md` and memories in `~/.claude/projects/-Users-sourabh-Desktop-sourabh-anime/memory/`
(walk-physics.md, walk-tests.md, real-walk-new-reveal.md, continuous-movement-grammar.md, gif-approach.md).
A door-opening (S1-29) WORKED with: a 4x4 sprite-sheet motion guide, then each guide frame as an in-place edit of the
WHOLE action region, pasted through ONE fixed mask, holds of 2 to 4 frames.

## Answer (with sources)
1. Why our walk vibrates (part swaps under a rigid body, inconsistent leg drawings, uneven holds, scale changes, cut
   lines) and which of these a viewer reads as "vibration".
2. How TV anime does a walk cheaply and smoothly: walk cycles on a pan (drawings per step, on twos or threes, bob,
   how the background pan hides it), limited-animation tricks (framing the legs out, foreground cover, held poses
   with a camera pan, the body-only bob), and which suits a 3 s walk-with-bicycle shot.
3. How people make smooth walk cycles from AI image models today (consistent sprite sheets, whole-figure frames,
   pose-guided generation, frame interpolation such as RIFE or FILM between drawn keys, onion-skin checks), with
   what works and what does not; free and open tools only (video models only as a note, Sourabh's call).
4. A ranked recommendation for S1-34 with steps we can run headless (codex_image.py + Python), image count, and a
   simple fallback that is guaranteed smooth.
Write `director/wave2/WALK-RESEARCH.md` (one page, plain words, sources at the end). Print RESEARCH DONE.
