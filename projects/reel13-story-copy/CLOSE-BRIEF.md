# Reel 13 close-out, part 1: the delete list (worker brief). REPORT ONLY, delete nothing.

You are a worker agent. Never call the advisor; if stuck, write it and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Read `CLAUDE.md` (Git section: "Once a reel is live, first
delete its drafts: trace what the final used and show Sourabh the delete list"), an earlier close list for the format
(`projects/everyday-ai-totli-zabaan-hi/CLOSE-DELETE-LIST.md`), `scripts/media.py --help`.

The reel is POSTED (2026-12-02). Final file: `projects/reel13-story-copy/media/final/poora-final.mp4` from
`media/view/FULL-v5.mp4` = `media/half1/HALF1-v5.mp4` + part 2 v4 (`s456anim/out/s456-step2-v4.mp4`), audio
`media/full/` mix; cover A `cover/cover-A.png`; caption `CAPTION.md`; decisions `S456-DECISIONS.md`, `S3-PLAN.md`,
`HANDOFF.md`. Trace what the final actually used, through the build scripts (`s1anim/build.py`, `s2anim/build.py`,
`s3anim/build.py`, `s456anim/build.py`, `sound/*/build_*.py`, the join scripts) and every `seq.json`.

Write `projects/reel13-story-copy/CLOSE-DELETE-LIST.md`:
- KEEP: everything the final used (approved frames, the drawings the seq.json files reference, the final voice takes,
  the mixes/stems that build the final, the final renders, the approved sheets, refs, cover A and the other covers?
  (keep only A plus one line on the rest), scripts and all text).
- DELETE: superseded renders (every older vN of each scene and half and full, step1 renders, preview mp4s, view
  copies except the final), rejected art and options (touch options a and c, end-wide A and the outpaint, rejected
  voice takes and audition files not used, old frames replaced by edits, pre-* backup folders only if the final does
  not use them), frame dumps and check images (chk-*.jpg, qa strips) unless a report links them as evidence you think
  must stay, imgqueue job files and outputs already copied into shots, scratch.
Group by folder, with file counts and sizes per group, the total size freed, and anything you are unsure about in a
separate "ask Sourabh" list. Give one command per group that would delete it (do not run them). Only this project
folder (projects/reel13-story-copy) and reel-13-only files elsewhere (e.g. brand/characters/chhota-sourabh is NOT
this reel: leave it out). Reply with one line: the list path and the total size freed.
