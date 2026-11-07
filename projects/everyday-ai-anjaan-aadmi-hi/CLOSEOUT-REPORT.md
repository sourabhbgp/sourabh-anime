Reel nine is closed out: 850 files (3.09 GB) deleted, a verified Hugging Face backup, local media freed, and learnings added to the skills. Nothing is committed. Your commit is `MEDIA.json` plus 4 skill files, `docs/STATE.md` and `docs/analytics.md`.

**Trace and kept files**
- I traced `build_v10.py` by rendering all 888 frames in memory while logging every file it opened (nothing was written to the project). `mix_v19.py` was traced by reading the code.
- The keep list has 552 paths:
  - **Final outputs:** `draft-10.mp4`, `draft-10-phone.mp4`, `audio-v19.wav` and `.mp3`.
  - **Picture:** all of `cover/`, `video/tools/`, `video/build/k4` and `k6`, and the 69 upscaled plates in `video/build/hd-v3` that the render reads. Also the plates and the `mouths`, `blink`, `reaction` and `papa-end` folders (except K5).
  - **Sound:** voice v15, v19 and v2, all of `media/music` and all of `media/sfx`, including CREDITS.md.

**Deleted:** 850 files, 3.09 GB. None were git-tracked, traced or on the keep list.
- **`out/`:** drafts 1 to 9, audio v1 to v17, music tests, ha ha tests, old listening pages, and the v18 and v19 take folders.
- **`video/build`:** old stills, qa, old upscales, and 212 of the 281 hd-v3 files.
- **Voice takes:** v3 to v14, v16 to v18, haha*.
- **Rejected art:** N1, D4, `art/v2`, `art/final`. In v3: the R-a, R-b, R-c, R-v1 and R2 families, K5, R3-a, R3-b-v1, and the unused A, C, G, G2, H, I, I2, K and K2 versions.
- These folders also held a few scripts (`art/final/mouths/tools/*.py`, `voice/v18/prep_v18.py`). They are gone and were not backed up, because deletion came before the backup.

**Test:** `--still 16.5 26.2` works. Each still matches its own frame in `draft-10.mp4` (36.0 dB, normal for the video compression) and scores clearly lower against nearby frames with other poses.

**Surprises**
- **Four plates re-made:** the test re-upscaled 4 variants (H-v2 m0 and m1, J-v1 m0, K4-base). The script checks these exist but no frame uses them, so the film is unaffected. My trace missed them because it only logged opened files.
- **Kept, but outside the delete categories:**
  - `out/shot2-test.mp4`
  - `out/listen-v19-full.html` (it plays the final audio)
  - K-v3, K2-v2 and its paper mask, still named in unused code in `build_v10.py`
  - the art refs, prompt .txt files, root voice wavs, `takes/` and `line7/`
  - 5 unused music tracks, the review and board frames
- **No reel-expression skill exists.** I put the expression learnings into reel-direction and reel-art.
- **CLOSEOUT files backed up and freed:** `CLOSEOUT-KEEP.txt`, `CLOSEOUT-DELETE.txt` and `CLOSEOUT-BRIEF.md` were untracked, so `free` removed them too. They are on Hugging Face (`media.py pull` brings them back). Only `MEDIA.json` is left in the folder.

**Hugging Face:** the first push failed on one file, this session's own log, which changed during the upload. A second push, with verify and free chained in one command, then passed: 1549/1549 verified at 4acb83a74b.

**Freed:** 1.44 GB (1,549 files plus 13 cache files). The project folder is now 1.3 MB.

**Skill edits** (no em-dashes)
- **reel:**
  - A line to fix is re-recorded inside its scene, not alone, and spliced into the approved audio. This replaces "regenerate that line alone".
  - A WhatsApp message is not posting approval.
  - Watch WhatsApp with the free title watcher, no timed polling, and send files as Document.
  - API agents: $10 cap, render before polish, notify at 70% of the cap.
- **reel-script:** the call to action runs about 5 s, never 10 s of a 30 s film. The 5.5 s example line is included. I dropped the old "4 to 5 s" wording.
- **reel-direction:** a reaction-shot rule (waist up, head about a fifth of the frame, looking off frame, blink plus silly lips). Also: a face to camera freezes by 6 s, so give it drawn poses on the words.
- **reel-art:** edits drift toward realism or toward flat and childish. For a head turn, upload the film head alone and say "do not simplify".
- **sound-mix:** unchanged; the scene-take learning fit better in reel.
- **Docs:** a new top entry in `docs/STATE.md`, and one line in the Log table of `docs/analytics.md` with the 15 h numbers and no conclusions.

**Cost:** no paid API calls. The work used the local upscaler and a free Hugging Face upload; I can't see this session's model cost.