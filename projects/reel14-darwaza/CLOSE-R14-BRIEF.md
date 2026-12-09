# Reel 14 Darwaza: session close (posted as TRIAL 2026-12-09 from Edits, file r14p)

Worker agent. Never call the advisor. No em-dashes. Sourabh: "upload all the resources to Hugging Face, delete all the
middle resources, commit and push everything." Follow the repo CLAUDE.md section "Git: one branch per reel" exactly.
Branch `reel/14-darwaza`. Do NOT merge into main (trial is read at 24 h; a re-cut may follow). Work ONLY in
`projects/reel14-darwaza/` (+ docs/STATE.md, the reel skill learnings if you add any); leave every other untracked path
in the repo alone (brand/, chhota-sourabh, telugu dub, profile pics: not this job).

## 1. Delete drafts (folder is 29 GB)
Final = `video/r14p/darwaza-r14p.mp4` (+ `darwaza-r14p-pic.mp4`, `~/Desktop/darwaza-r14p.mp4`). Trace what is needed
to rebuild or re-cut it: the final master and pic lock, the latest sound stems and mix script it uses (r14m stems +
r14n mix changes: read `video/r14n/R14N-REPORT.md`, `sound/r14m/`), the approved art every build script loads
(chain + s10fix/n10fix/o10fix/p10fix and the scene build scripts: grep their paths), voice takes used by the stems,
cover final, the score source. KEEP those. DELETE: superseded renders (every darwaza-r14*.mp4 except r14p and its pic,
old r1-r13 renders), frame dumps and render work folders (`video/*/work`, `*/frames`, scratch PNG sequences), FFV1
part clips already spliced into a kept master, review frame dumps and QA work folders (keep the .md reports and small
sheets under 2 MB), rejected art and unused variants, old sound stems and mixes not used by the final, board drafts
not used. Desktop copies of old renders (`~/Desktop/darwaza-r14*.mp4` except r14p, `darwaza-cover.png` keep).
Write `CLEANUP-R14.md`: KEPT (path, why), DELETED (folder/pattern, size). When unsure whether a file feeds the final
build, KEEP it.
## 2. Git add text and code BEFORE push (push/free treat untracked files as media): briefs, reports, plans, scripts
(.py/.sh/.md/.json/.txt/.html small), in this folder. No heavy media in git.
## 3. `.venv-voice/bin/python scripts/media.py push projects/reel14-darwaza` (uploads untracked, hash-checks, writes
MEDIA.json), commit MEDIA.json, then `media.py free projects/reel14-darwaza --yes`.
## 4. docs/STATE.md: reel 14 posted as trial 2026-12-09 (~16:40 IST) from Edits, r14p, cover A, caption 3; next: read
the trial at ~24 h (reel-analytics), then graduate or re-cut; media on HF (`media.py pull` to restore).
## 5. One batched commit on reel/14-darwaza (message summarising r14i to r14p, the trial, cleanup), then `git push`.
End the commit message with: Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Reply with: freed GB, HF files count, commit hash, push result. STOP.
