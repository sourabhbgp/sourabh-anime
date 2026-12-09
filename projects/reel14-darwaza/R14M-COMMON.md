# r14m fix round: rules every fixer follows (Sourabh 2026-12-09: "fix everything needed, make it above 7.5; fix
only that part, do not touch the other parts")

Master: `video/r14/darwaza-r14l.mp4` (2:21.43, 4243 frames, 30 fps). QA it failed: `reviews/r14l/QA-SUMMARY.md`,
`reviews/r14l/qa-visual.md` (ids M1-M8, S*), `reviews/r14l/qa-audio.md`, `reviews/blind-r14l/judge1-3.md`.
Builder notes: `video/r14/R14H-REPORT.md` .. `R14L-REPORT.md`, `video/r14/splice_r14l.py`, `render_r14l.py`,
`art/r14s5/remouth_r14l.py`. Memories (in `~/.claude/projects/-Users-sourabh-Desktop-sourabh-anime/memory/`):
`fix-only-the-shot`, `head-locked-features-only`, `mouths-frame-by-frame`, `soft-transitions-slow-zoom`,
`hands-full-size-check`, `lip-sync-learnings`, `kitchen-hand-action-method`, `continuity-review`, `new-name-per-render`.
Do not call the advisor. No em-dashes in anything you write.

## Never touch the master
You deliver REPLACEMENT CLIPS keyed to r14l frame numbers; you never write into `video/r14/darwaza-r14l.mp4` and never
build a whole reel. One integrator agent splices everything later.

## Step 0 (blocks): baseline check
Some old scratch folders under `video/r14/work/` and `video/hook/work/` were deleted today (decoded frames and old
splice dirs). Before changing anything, re-render your shot(s) UNCHANGED from their sources and diff against r14l's
frames for that range (mean abs diff at codec-noise level, about 2 or less, no structural difference). If you cannot
reproduce a shot, say what is missing and stop on that shot (others may go on). Never rebuild a source by guessing.

## Deliverable (per package) in `video/r14m/parts/<package>/`
- `MANIFEST.md`: for each replaced range: r14l frames [a, b), the clip file, its frame count (same as b-a unless the
  brief allows a length change), encode settings equal to r14l (size, fps, pix_fmt, colour), what changed, and the
  audio: "unchanged" or the exact audio edit needed (the integrator does audio).
- the clips (lossless or high-quality intermediate, e.g. ffv1 or ProRes, so the integrator encodes once);
- `before-after.png`: strips of every changed range (before top, after bottom), plus full-size crops of every face,
  mouth and hand you changed;
- step 0 result.

## Craft rules
- A wrong drawing is redrawn whole from refs and the beat (scripts/codex_image.py), never patched on a patch. Features
  only (eyes, brows, mouth) on a locked head for expression and speech; arm-only drawings on the locked plate for hand
  moves (hand-action method). No cross-dissolve between two whole drawings (that makes ghosts), and no instant pops
  either (his rule): use in-place in-between drawings.
- Lip sync: chart every syllable on the voice stem (`sound/r14/stems-r14k-voice.wav` = r14l's voice, same clock):
  closed lips on m, b, p; a mid shape for most vowels; open only on open vowels and laughs; 0 to 1 frame lead. Look at
  EVERY frame of every talking range by eye at 360 px wide AND at full size before you deliver (a script scan said
  2:03 was clean and he found the fault in minutes).
- Something besides the mouth is alive in every held shot over about 1.5 s (blink at a thought change, breath,
  a small head or hand move, hair, light); keep the slow push matched to the original shot.
- Never shorten a scene 10 face or the last picture. Never time-stretch a voice.
- Small frames (inserts, hand and feature edits, in-betweens) are approved by the orchestrator on your full-size
  check; a NEW key frame with a new face or body pose: render it, put it in the manifest as "NEEDS HIS YES", and go on
  with the rest.

## Machine
16 GB Mac, several agents. Every heavy job (render, frame decode, whisper, encode) runs inside the shared lock:
`until mkdir /private/tmp/r14m-heavy.lock 2>/dev/null; do sleep 15; done; <job>; rmdir /private/tmp/r14m-heavy.lock`
(always release it, also on error: use a trap). Image generation (codex) needs no lock. Delete your scratch at the end.

## Report
`video/r14m/parts/<package>/REPORT.md`: 8 short lines first (what was fixed, frames, any length change in frames,
anything NEEDS HIS YES, anything you could not fix and why). Then stop and reply with only its path.
