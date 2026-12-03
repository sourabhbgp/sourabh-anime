# Scene 3 frames (worker brief): draw, check, page

You are a worker agent. Never call the advisor; if stuck, write what blocked you in your report and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Load the skills `reel-art`, `reel-expression`,
`continuity-check`, `hand-action` (for the tiffin hand-over and the cheek touch) before writing prompts.

## The job
Draw Scene 3 of reel 13 by COPYING THE REFERENCE FRAME BY FRAME (Sourabh's rule): same camera, composition, staging,
poses, expressions, eye-lines and light as the reference frame, made Indian, our cast, poor home. Read:
`projects/reel13-story-copy/S3-PLAN.md` (cut table, approved Hindi lines), `HANDOFF.md` (locked cast and look, the
steps, his lessons), `scene3.html` (the reference frames per cut), and how Scene 2 was done: `art/s2/jobs-copy-s2*.json`
and `scene2.html`. Reference frames: `ref/copy/c<t>.png` (extract more with the ffmpeg line in HANDOFF step 1 if a
moment needs it).

Frames to draw (ids in `board/konte.json`, Scene 3): S3-01a, S3-01b, S3-02a, S3-03a, S3-03b, S3-04a, S3-04b, S3-05a,
S3-06a, S3-07a. Approved sheets you may use: S0-boy, S0-maa, S0-tiffins, S0-kitchen-wide, S0-kitchen-stove,
S0-kitchen-tools, S0-kitchen-counter (all in `board/frames/`). Codex takes max 5 refs: the reference frame FIRST.
Run: `python3 scripts/codex_image.py --jobs <file> --max-parallel 6` (jobs in `art/s3/`; `--force` to redraw).

## What Scene 2 taught (do these)
- Prompts copy the PICTURE, not a note: read each reference frame yourself for eyes (half open vs closed), hands,
  who looks where. Sourabh caught "eyes closed" drawn when the reference had heavy half-open eyes.
- A ref you attach leaks into the frame: an approved frame with a foreground shoulder put that shoulder into a close
  that had none; a desk shot put extra people into a tiffin close. Attach only refs whose content belongs in the frame
  and say "nothing in the foreground" / "no people" where true.
- Name the character AND attach their sheet: a "pointing kid" came out as the bully.
- Two moments of one shot (a then b) = draw a, then b as an IN-PLACE EDIT of a ("keep everything, change only ...").
  Same for any fix: edit the drawn frame, head locked, change only the named part.
- Eye-lines at the object: who looks at whom must read (Maa cannot see: her eyes are cloudy and do NOT meet his;
  she looks a little past him; she finds his cheek by touch).

## Look and rules
Our anime style (match the approved Scene 1 and 2 frames). Night at home: one warm bulb, dark corners, rain at the
window; poor, matte, worn, nothing shiny, new or polished. Maa: pink saree, maroon blouse, plait, CLOUDY milky eyes
(she still has eyes; never erase them), burn mark on her right wrist, about 35-40, sad faces that read (welling eyes,
brows up). The boy: 11, his RIGHT eye GOLD (picture LEFT when he faces us), school uniform, dry, holding back tears,
no smiles except the one forced smile in S3-04b. The tiffin: our dented steel dabba tied in the faded red-and-white
checked gamchha. The stove: the approved two-burner, flame turned high in S3-01. Characters at most about half the
frame with the room visible, except the closes (S3-03, S3-04, S3-06) which copy the reference's size. Vertical 9:16.

## Check before reporting (your own, frame by frame)
Pair sheet per cut (reference left, ours right) at `art/s3/pairs/`. For every frame: who is in frame, eye-lines,
hands at full size (fingers, which hand), gold eye side, Maa's cloudy eyes visible, no added smiles, nothing shiny,
continuity (tiffin tied the same way, the same wall and bulb across cuts, door side). Redraw any fail (max 2 tries
per frame; if a frame still fails, say exactly what is wrong in the report).

## Page
Write `art/s3/make_page.py` (like `art/s2/make_page.py`) and rebuild `projects/reel13-story-copy/scene3.html` with
reference frames left and our frames right per cut, the approved lines, the three kitchen sheets section removed.
Open nothing in a browser. Do NOT record approvals in Studio (Sourabh approves).

Report `art/s3/REPORT.md` (short): frames drawn, redraws and why, anything still weak. Then reply with one line:
the page path and any frame you are unsure of.
