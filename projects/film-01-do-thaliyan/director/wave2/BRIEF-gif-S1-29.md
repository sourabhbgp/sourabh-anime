# Brief: S1-29 door opening by the GIF APPROACH, with a headless test first (round 6, Sourabh's note)

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/`. Do not commit. Do NOT call the
advisor tool. Do NOT start other agents. No em-dashes. Never `rm` a variable, relative or glob path. Load `reel-art`
and `continuity-check`. Do NOT open Chrome or ChatGPT unless step 1 proves headless cannot do it (then stop and say
so; the orchestrator decides).

## Sourabh's note on round 5 (`render/cuts/S1-29-B.mp4`)
- The arm does not look right: it does not attach together (her arm across her body to the door ring; the forearm
  coming from behind the leaf).
- She is OLD (about 70): she cannot open the door that fast. The opening must be slow, with weight: an old woman
  pulling a heavy wooden door, a small effort.
- Use the GIF APPROACH (memory `gif-approach`, method in `lab/gif-test/REPORT.md`, used for S1-17:
  `prod/cuts/G2-NOTES.md` row S1-17): a motion guide of the whole action first, then each guide frame becomes an
  in-place edit of OUR sharp picture, pasted through one fixed region.

## Step 1: can the headless Codex image tool make the guide? (answer this first, write it in NOTES)
So far the GIF guide came from ChatGPT in Chrome. Test the headless path: `python3 scripts/codex_image.py` with ONE
job asking for the motion guide as a single sprite sheet (4x4 = 16 frames, read left to right, top to bottom, the
same locked camera on the doorway in every frame) from our key frame (attach the shut-door frame and her approved
standing drawing, the Amma colour sheet): the door opening slowly from shut to fully open by her hand, she old and
careful, her arm joined to her shoulder in every frame, then she lets go. Check whether Codex can also return a real
animated GIF (ask in a second job only if the first prompt result suggests it; one image counts each). Report: does
the sheet give usable, progressing, consistent motion (door angle steps, arm always joined)? If yes, use it as the
guide. If no, stop and say what failed.

## Step 2: build
Pick 8 to 12 guide frames that make one smooth, SLOW opening. For each, an in-place edit of our sharp door region
(same camera, same plate, same Amma drawing: "change ONLY the door leaf angle and her arm and body as image 2"), the
Amma colour sheet attached every time. Paste only the door region through ONE fixed feathered mask; rembg mattes
where needed (`prod/cuts/g2/rb.py`). Budget about 12 images (plus the 1 or 2 for step 1).
Timing: SLOW. The opening may take about f10 to f45 (1.5 s); shorten the squint hold after it so the step and head
tip (f56 on) stay exactly as now and the cut stays 84 frames. Drawings held 2 to 3 frames, no crossfades.
Keep the current render as `render/cuts/S1-29-B-r5.mp4` first.

## Done
Your own viewer check frame by frame f8 to f56 at 1:1: arm joined to the shoulder on every frame, the door moves
because she pulls, slow and careful, one print and face. Then `prod/lib/cutcheck.py`. Write "Round 6 (GIF)" in
`prod/cuts/S1-29-B/NOTES.md`: step 1 answer, images, minutes. Print `GIF DONE`.
