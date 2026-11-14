# Brief: art fixer for the film 02 copy (Opus, drawer)

Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Load the `reel-art`, `reel-expression` and
`continuity-check` skills first.

## Context
We are remaking the posted reel (reel four part 1) frame by frame at 16:9 with the film 02 characters. New frames are in
`projects/film-02-mummy-birthday/copy/new/w/` (made by `copy/new/make_jobs.py` -> `jobs-w1.json`, `jobs-w2.json`, with
`scripts/codex_image.py`). The old frame for each is the first ref in its job (posted art under
`copy/video/assets/img/`). Sourabh watches `http://localhost:8765/` live (old vs new). Rejected versions go to
`copy/new/rejected/<name>-vN.png` before you overwrite (the live page shows the file in `w/`).

Characters: lead = `projects/film-02-mummy-birthday/chars/lead-sheet-C.png` (SPIKY black hair, yellow left eye,
brown right eye, navy t-shirt with mustard collar and cuffs, BLACK SHORTS, barefoot indoors). Mummy = `mummy-sheet-E`
(morning, pink saree), `mummy-sheet-evening-d` (sage saree, maroon blouse), `mummy-sheet-night-d` (lilac nightie,
braid), face `mummy-face-D2.png`. A mother of about 38 to 40, never girlish or coy. No tears in this film.

## Known problems (fix these)
1. `s1a-twirl`, `s1b-ask` (and wave-2 `s1b-falter`, `s1b-odd` made from s1b-ask): her eyes look to picture-RIGHT; she
   must look to picture-LEFT and slightly down at her son's feet on the sofa at the left edge. Two full redraws failed,
   so switch method: features only. Ask the image model for an eyes-only change on the current frame (fresh session,
   prompt says what is RIGHT to keep and the exact eye change: pupils in the picture-left corners of both eyes), then
   paste ONLY the eye/brow region back onto the frame with a soft mask, registered. If the model cannot, shift the
   irises yourself in code (move each iris+pupil to the left inside the eye white, repaint the white). Check at full
   size: both eyes agree, she reads as looking at him.
2. Lead's hair curly instead of spiky in `s5r-ots-b`, probably `s7a-game-b`, `s7b-guilt2` (and check every lead frame).
3. Grey track pants instead of black shorts in `s7b-guilt2` (and check every lead frame: s1a-wide, s1b-two, s3h-hurt,
   s4i-look, s4i-ots, s5r-angry-b, s7a-*).
4. Check eyelines and the feeling against the posted frame for: `s5k-call` (she calls toward the doorway on picture
   LEFT, hopeful smile), `s5r-angry-b` (he snaps toward the door on picture LEFT, angry, mouth closed), `s5r-door` (she
   in his doorway, HURT, not smiling), `s6a-bed-sad` (very sad, eyes dry), `s3h-hurt`, `s4i-look`.

## Then: a full pass on every frame in `w/`
For each, at full size, beside its posted frame: same beat, same feeling (never weaker than posted), eyeline to the
right person, lead outfit + hair, Mummy outfit for the time of day, hands (count fingers on the focus hand), no text
drawn except the s6-photo card, phone/monitor screens blank and plain. Fix what fails: a fresh session per fix with clean
refs (never ask the model to "improve" a wrong image); a second fail = features-only paste. Time-box: about 40 minutes
total. Keep a list in `copy/new/FIXES.md` (frame, problem, fix, status) and update
`copy/live/STATUS.txt` with one line when you start each fix.

Codex image: `python3 scripts/codex_image.py --prompt ... --ref ... --aspect 16:9 --out ...` (or a jobs file),
at most 4 parallel (another batch may be running). Reply with a 6-line summary when done.
