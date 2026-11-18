# Brief: close out reel 10 media (worker, Opus). Never call the advisor. Do not commit, do not touch git-tracked files.

Sourabh, 2026-11-18 ~9:30 PM: the reel is published; "delete all the resource and push the Hugging Face, do everything".
That is his approval to delete this reel's drafts. Rules: CLAUDE.md "Git: one branch per reel" (last bullet) and
memory: drafts are pruned LOCALLY, the keep set is traced from the final render chain, then pushed to HF.

`projects/thoda-waqt-hi/` is 30 GB (anim 23 GB, audio 4.7 GB, board 1.4 GB). Only UNTRACKED files are in scope.

## 1. Trace the keep set (write it down before deleting anything)
Keep = what is needed to rebuild or re-cut what was posted:
- Posted chain: `anim/JOIN/thoda-waqt-TRIAL-30fps.mp4` (built by `audio/edits-trial/build_trial_master.py` from
  `anim/JOIN/thoda-waqt-HOOK1-30fps.mp4`, cut from the final 30 fps master). Find the final master and how it was
  joined (`anim/JOIN/join_s1_s7.py`, `plan-s7-30.json`, `audio-s7-30.json`, `JOINS.md`, `QA-FULL-FINAL.md`): every scene
  render, audio mix and sound file those read. Keep the 24 fps twin only if it is a final too (say what you chose).
- The three Edits exports (`audio/edits-final/`, `audio/edits-hook1/`, `audio/edits-trial/` mp4s), the cover
  (`cover/`), every voice take used, music actually used (Simple Duet and its CREDITS; the CREDITS.md file of each
  folder), the approved character and place refs and the approved board frames each scene's final used.
- Each scene's final render and the source drawings (keyframes, in-betweens, plates) its final composition reads, so a
  scene can be re-rendered. Trace from the scene's final build script or plan, not from file names.
Delete = drafts: QA/work dumps (`work/`, `*.npy`, `*.raw`, diff images, contact sheets of drafts), frame dumps that a
final render can regenerate, old versions and rejected takes, rejected art, `lead-options` and `hook-options` previews
not used, unused music candidates (keep CREDITS.md), `s1-recut` drafts, old Edits exports superseded inside the same
folder. When unsure whether a file is used: keep it.

## 2. Write `projects/thoda-waqt-hi/CLEANUP-LIST.md`
Keep groups (path pattern, size, why) and delete groups (path pattern, file count, size). Totals before/after.

## 3. Delete, push, free
1. Check HF quota first (`HfApi().get_dataset ... ` or the repo's storage); stop and report if the push would pass ~70 %.
2. Delete the delete list (untracked files only; `git ls-files` must be unchanged after). Remove empty folders.
3. `.venv-voice/bin/python scripts/media.py push projects/thoda-waqt-hi` (uploads untracked files, verifies hashes,
   writes `MEDIA.json`). Then `media.py verify projects/thoda-waqt-hi`. Then `media.py free projects/thoda-waqt-hi --yes`.
   Copies of the posted files also live in `~/Movies/edits-import/` and `~/Desktop/`; leave those alone.
4. Append to CLEANUP-LIST.md: files pushed, GB, HF commit, verify result, local size after.
Never run heavy jobs in parallel (16 GB Mac). Reply in 3 lines: GB deleted, GB pushed + verify result, anything odd.
