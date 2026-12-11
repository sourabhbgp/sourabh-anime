# Poster brief (worker: poster1)
Goal: ONE funny 9:16 thank-you image for 100K followers. He approved the idea "You are the K": giant cardboard 1, 0, 0 in his room and
Sourabh's own body is the K. No Mummy. It is the sequel to `refs/50k-poster.png`.
You are a worker: no advisor, no sub-agents, no git, no posting, no browser. Work only in `projects/100k-thank-you/poster/`.
1. From the repo root run: `python3 scripts/codex_image.py --jobs projects/100k-thank-you/poster/jobs-k.json --max-parallel 3` (prompts are final).
2. Open each image at FULL size, then at 270 px wide (phone). Grade: (a) reads "100K" in one second, is the K clearly a K, vertical on the left and
   two diagonals to the right; (b) exactly 2 arms, 2 legs, right fingers, feet; one flip-flop on, one flying; (c) his face: same boy, golden eye
   picture-left, brown picture-right, natural open-eyed laugh, not cocky, not rubbery; head size normal; (d) spelling: 100, "cardboard khatam!",
   "in 2 months!", "@sourabh.anime", no leftover "50K"; (e) he stands out from the wall; (f) everything important between 16% and 86% of the height.
3. Fix: take the best one and correct its faults with `resume` + `edit_last: 1` (new output name k1b, k1c ...; never overwrite). If the K pose
   itself is wrong, redraw fresh with clearer words. At most 8 images in total including the first 3. Never patch by pasting a head.
4. Write `REPORT.md`: one line per image (what works, what fails), your best pick and runner-up, honest remaining faults. Then stop.
