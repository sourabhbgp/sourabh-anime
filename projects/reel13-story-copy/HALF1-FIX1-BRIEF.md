# First half fix round 1 (worker brief): apply the QA findings. Your part is in your prompt.

You are a worker agent. Never call the advisor; if stuck, write it and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Read `projects/reel13-story-copy/qa/HALF1-V1-VISUAL.md` and
`qa/HALF1-V1-TECH.md` (both reviewers' full issue lists with timecodes and exact fixes) and `HANDOFF.md` (his lessons:
keep what worked, change only the listed items; mouths fully replace the old mouth; no paste boxes; head locked; no
red under crying eyes; tears only in Scene 3 shot 04). Keep the audio (`media/half1/HALF1-mix.wav`) and timing.

- **Part BOY (Scene 3 shots 04, 05, 06; drawings in `s3anim/shots/`):** VISUAL #1 the wet eyes must READ at phone
  size (stronger welling: a clear bright tear line along both lower lids and big catch lights, one tear at the edge
  ready to fall on "Sach mein"; still no red), and on "Achha tha. Sach mein." the smile must read FORCED, not a happy
  grin (smaller, pressed, the brows still up and worried, eyes wet); #2 eyes close with the mouth flat, the smile
  only after they open; #3 the visible eye in S3-06 is his RIGHT eye: gold (fix the plate S3-06a and every 06
  drawing); #4 lip sync for the whole "Thank you, Mummy" in 05; plus every other boy-mouth item in both reports.
- **Part MAA+BUILD:** TECH #3 Maa's "Le beta, tera tiffin" mouth timing, VISUAL #13 matte (not glossy) open mouths in
  S3-03, VISUAL #5 the touch: she REACHES and FINDS his cheek over about 1 s (start the reach earlier, slower, a
  searching hand that touches then settles; add drawings), VISUAL #6 and #18 the fans in Scene 2 (the frozen blade in
  S2-05, the still fans in S2-04), the Scene 3 leftovers (door handle, wood texture, cheek jump) and every other
  non-boy item in both reports; then re-render Scene 2 (`s2anim/out/s2-step2-v3.mp4`), Scene 3
  (`s3anim/out/s3-step2-v2.mp4`, after Part BOY reports done: poll for `s3anim/out/BOY-FIX-DONE`), and the first half
  `media/half1/HALF1-v2.mp4` the same way as v1.
- Part BOY: when done, write `s3anim/out/BOY-FIX-DONE` (one line per change). Do not render.
Report `qa/HALF1-FIX1-<PART>.md`: each issue, done or not, how. Reply with one line.
