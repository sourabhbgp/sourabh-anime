# Scene 3: tears in the boy's eyes (drawing worker brief)

You are a worker agent. Never call the advisor; if stuck, write it in your report and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Load the skills `reel-expression`, `reel-art`,
`continuity-check`. Read `projects/reel13-story-copy/S3-PLAN.md` (the last section is the reason for this job),
`art/s3/REPORT.md` and `art/s3/build_jobs.py` (how Scene 3 was drawn), memory notes in the skills on tears
(tears are allowed; heartbreak faces must read: welling, glistening eyes).

## Job
1. Look at the reference yourself: `projects/reel13-story-copy/ref/dl/ref.mp4` 73 to 92 s (band crop
   `crop=1080:608:0:654`), a frame every 0.5 s, full size on the boy's eyes. Write down exactly what his eyes do over
   time (when the tears fill, how much, whether one spills, while he smiles).
2. Copy that into our frames as IN-PLACE EDITS (head locked, change only the eyes: wet, glistening, tears filling
   the lower lids, highlights from the warm bulb; on the forced smile the eyes still wet; one tear about to spill if
   the reference has it): S3-04a, S3-04b, S3-05a, and S3-06a if his eyes are visible. Use the frame itself as the
   first image and the reference crop as the second; `python3 scripts/codex_image.py --jobs ... --force`. Keep the
   gold RIGHT eye on the picture LEFT, the same face, the same smile in 04b. Outside the eyes pixel-identical (paste
   the edited eye region back with a feather, like `art/s3/register_b.py`).
3. Check each at full size: tears read at phone size, no face change, no extra tears on cheeks unless the
   reference has them, no paste box. Rebuild `scene3.html` (`art/s3/make_page.py`) and `art/s3/contact.jpg`.
Reply with one line: frames changed, and what the reference's eyes do.
