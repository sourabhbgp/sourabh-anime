# Thoda Waqt (reel 10): media cleanup list

Worker cleanup, 2026-11-18, per `CLEANUP-BRIEF.md` (Sourabh: "delete all the resource and push the Hugging Face"). Only files git does not track are in scope; tracked files (scripts, docs, JSON plans) are untouched.

## How the keep set was traced

- **Posted chain:** `anim/JOIN/thoda-waqt-TRIAL-30fps.mp4` = `audio/edits-trial/build_trial_master.py` on `thoda-waqt-HOOK1-30fps.mp4` (the final 30 fps master minus its first 197 frames); the final master `thoda-waqt-FULL-30fps.mp4` = `anim/JOIN/work/run-final.sh` (`join_s1_s5.py --audio-only`, then `join_s1_s7.py`). The join reads the scene files S1 `steps/S1-motion-v14-steps`, S2 `S2-slideshow-v14`, S3 `S3-slideshow-v5g`, S4 `S4-v5`, S5 `S5-v6`, S6+7 `S6S7-v6` (24 and 30 fps each), the audio `S1/stems-S1-FINAL-space-v12`, `S2/stems-v12`, `S3/S3-FINAL-music.wav`, `S4/S4-v3-FINAL-music.wav`, `S5/S5-FINAL-music.wav`, `S6-S7/S6S7-v7-E1walk.wav`, and renders a few live frames with the scene builders (S1 v13, S2 v12, S3 v5c, S5 v2), whose source art is kept.
- **Splice bases:** S1 v14 is a GOP splice on `S1-motion-v13`, S3 v5g on `S3-slideshow-v5f`: both bases kept (both fps). Older bases (S1 v12, v11 ...) are not: the chain stops at the immediate base. S5 v6 reads `S4-v5`; S6S7 v6 reads `S6-S7/work/S6S7-prep.mp4` and `board/work/s67/*-plate-s1.png`.
- **24 fps twin:** `thoda-waqt-FULL.mp4` kept: the same final run builds it (no licensed music; Edits used the 30 fps file).
- **Code closure:** the 15 final build and mix scripts were imported read-only (writes and renders blocked) and their imports followed (77 modules); every string and f-string in them was matched against the untracked files. Data-driven inputs (chart.json frame lists, e.g. the kitchen `shoulder2/frames24`) were checked by hand.
- **When unsure: kept.** Files in `work/` folders that are not QA output (masks, plates, registrations, Codex edits) are kept. Deleted from `work/`: QA and frame-dump folders (`qa*`, `chk`, `check*`, `*strips*`, `sheets`, `frames-24/30`, `f24/f30`, `live*`, ...), QA-named files (`still_*`, sheet, strip, compare, zoom, diff, contact ...), numbered frame dumps, and videos/audio (except the two final film audio masters and files named in final code). Audio stems of earlier mix versions are kept (later mixes are built from them), except the S6-S7 v3 to v6 outputs.
- **Studio:** each frame's current picture is in `board/frames/` (all 134 equal a version), so `studio/versions/` history goes. The lead-options pictures that were used are byte-identical copies in `board/frames/` (S0-girl-back, S0-gate, S0-street, S0-lead-jacket, S0-lead-days); no build script reads `lead-options/` or `hook-options/`. `s1-recut/frames/` is read by the S1 builders and is kept.

## Totals (untracked files, decimal GB)

| | Files | GB |
|---|---|---|
| Before | 9968 | 32.20 |
| Delete | 6560 | 23.44 |
| Keep (pushed to HF) | 3408 | 8.76 |

## Keep groups

| GB | Files | Group | Biggest folders |
|---|---|---|---|
| 5.11 | 2096 | source art, plates, faces, raw model clips, stems, takes, sfx, refs, exports | `anim/S1/cryface/frames` 825 MB, `board/frames` 309 MB, `audio/edits-s1s2` 259 MB, `audio/edits-final` 188 MB |
| 2.09 | 22 | final render / splice base / film input | `anim/JOIN` 753 MB, `anim/S3` 563 MB, `anim/S1/steps` 287 MB, `anim/S1` 287 MB |
| 1.30 | 1110 | work inputs kept when unsure (masks, plates, edits, registrations) | `anim/S1/motion/work` 166 MB, `anim/S3/work/h07` 154 MB, `anim/S1/fall/work` 99 MB, `board/work` 87 MB |
| 0.09 | 2 | final film audio masters (join output, 24 + 30 fps) | `anim/JOIN/work` 87 MB |
| 0.08 | 30 | work file named in final code (input) | `anim/S1/motion/work` 41 MB, `anim/S4/work` 11 MB, `board/work/b3` 6 MB, `anim/S6-S7/moves/walk` 5 MB |
| 0.08 | 129 | work file matched by a final-code path pattern | `anim/S1/clothmodel/work` 27 MB, `board/work/norain/out` 21 MB, `anim/S3/walk/work` 10 MB, `anim/S5/faces2/work` 8 MB |
| 0.00 | 19 | small notes/json in work | `anim/JOIN/work/qaround` 1 MB |

## Delete groups

| GB | Files | Group | Biggest folders |
|---|---|---|---|
| 9.55 | 4821 | work/ QA and frame dumps | `anim/S1/motion/work` 4444 MB, `anim/JOIN/work/qa15` 648 MB, `anim/JOIN/work` 648 MB, `anim/S1/steps/work` 468 MB |
| 5.17 | 140 | superseded scene renders & join previews (anim/S*/*.mp4) | `anim/S1` 2122 MB, `anim/S3` 1383 MB, `anim/S2` 825 MB, `anim/S6-S7` 381 MB |
| 2.59 | 16 | superseded full-film / S1-S5 joins (anim/JOIN/*.mp4) | `anim/JOIN` 2586 MB |
| 2.18 | 37 | edits-s1s2 drafts (endings A-E2, old exports; E3 kept) | `audio/edits-s1s2` 2046 MB, `audio/edits-s1s2/work-end` 135 MB |
| 1.10 | 474 | Studio version history (current copy is in frames/) | `board/studio/versions/S2-12b` 25 MB, `board/studio/versions/S3-07c` 25 MB, `board/studio/versions/S2-16b` 20 MB, `board/studio/versions/S1-08b` 20 MB |
| 0.86 | 430 | kitchen frame dumps of gif/gif2 + rejected lock/grid/ib (final = shoulder2/frames24) | `anim/S6-S7/kitchen/ib` 174 MB, `anim/S6-S7/kitchen/lock` 173 MB, `anim/S6-S7/kitchen/gif2` 172 MB, `anim/S6-S7/kitchen/gif` 172 MB |
| 0.54 | 54 | unused music candidates (S1 refs, private ref track) | `audio/S1` 102 MB, `audio/S1/music-cands` 86 MB, `audio/S1/stems-music-06-ref-snehithane-PRIVATE-trim` 61 MB, `audio/S1/stems-music-01-penumbra` 48 MB |
| 0.49 | 32 | QA compare / test videos | `anim/S1/clothmodel` 79 MB, `audio/edits-test` 69 MB, `anim/S3/walk` 64 MB, `anim/S2/sobs` 55 MB |
| 0.32 | 82 | lead-options / hook-options previews (used ones already copied to board/frames) | `hook-options` 162 MB, `lead-options/frames` 148 MB, `lead-options/work/s3seq` 4 MB, `lead-options/work` 4 MB |
| 0.21 | 42 | superseded S6-S7 mixes + stems (v3-v6; final v7-E1walk kept) | `audio/S6-S7` 37 MB, `audio/S6-S7/stems-v3` 31 MB, `audio/S6-S7/stems-v5-E2` 30 MB, `audio/S6-S7/stems-v5-E1` 28 MB |
| 0.12 | 12 | unused film music candidates (Simple Duet kept) | `audio/music-cands-film` 116 MB |
| 0.11 | 327 | caches & logs (*.npy, *.raw, *.log, pyc) | `anim/S3/work/h07` 49 MB, `anim/JOIN/work/qa15` 37 MB, `audio/edits-s1s2/work-loop2` 12 MB, `anim/S6-S7/moves/kitchen` 9 MB |
| 0.07 | 38 | s1-recut drafts (s1-recut/work) | `s1-recut/work` 50 MB, `s1-recut/work/quietcry` 20 MB |
| 0.06 | 2 | unused S2 v15 lean-smooth experiment renders | `anim/S2/lean-smooth` 57 MB |
| 0.04 | 17 | board/work discarded art | `board/work/discard-s2` 37 MB |
| 0.03 | 14 | rejected kitchen art | `anim/S6-S7/kitchen/art2` 24 MB, `anim/S6-S7/kitchen/rejected` 8 MB |
| 0.03 | 22 | project work/ (QA dumps) | `work/s3-07bc-v3` 28 MB |

### The named finals

- `anim/JOIN/`: `thoda-waqt-FULL-30fps.mp4` (final master), `thoda-waqt-FULL.mp4` (24 fps twin), `thoda-waqt-HOOK1-30fps.mp4`, `thoda-waqt-TRIAL-30fps.mp4` (posted), `work/reel-s7-30.wav` + `work/reel-s7-24.wav` (film audio).
- Scenes (24 + 30 fps each): `S1/steps/S1-motion-v14-steps`, `S1/S1-motion-v13` (base), `S2/S2-slideshow-v14`, `S3/S3-slideshow-v5g`, `S3/S3-slideshow-v5f` (base), `S4/S4-v5`, `S5/S5-v6`, `S6-S7/S6S7-v6`; plus `S4/S3S4-join-final.mp4` (approved join) and `S6-S7/work/S6S7-prep.mp4`.
- Edits exports: `audio/edits-final/THODA-WAQT-POST-export.mp4`, `audio/edits-hook1/TIME-HEALS-HOOK1-export.mp4`, `audio/edits-trial/TIME-HEALS-TRIAL-export.mp4`; the approved E3 ending (`audio/edits-s1s2/S1S2-master-cut-endE3-30fps.mp4`, `end-E3.mp4`, `music-only-endE3.wav`, `work-end/endE3.wav`). Cover: `cover/`.
- Music: Simple Duet (`audio/music-cands-film/p2-simple-duet.mp3` and the scene music stems); every CREDITS.md is tracked in git.

## Result (2026-11-18)

- **Deleted:** 6,560 draft files, 23.44 GB (359 emptied folders removed). `git ls-files` unchanged (checked before and after).
- **Removed before the push:** the untracked symlink `audio/music-playlist-page/audio` (it pointed to `audio/music-cands-film`, the candidates page's audio folder; `media.py` cannot hash a folder link). The page's own files are tracked.
- **Pushed:** 3,404 files, 8.76 GB, to `datasets/sourabhbgp1994/sourabh-anime-media` at commit `7ca10778f7f2eab2a11a6519eac1dabc143ac102`; `MEDIA.json` written (commit it).
- **Verify:** `media.py verify`: 3404/3404 verified at 7ca10778f7.
- **Freed:** `media.py free --yes` deleted the 3,404 pushed files (8.76 GB). The project folder is now 20 MB (tracked text and scripts plus `MEDIA.json`). Bring the media back with `media.py pull projects/thoda-waqt-hi`.
- **HF storage:** 27.1 GB used before this push + 8.76 GB = about 36 GB of the 100 GB free private storage.
- Copies of the posted files in `~/Movies/edits-import/` and `~/Desktop/` were not touched.
