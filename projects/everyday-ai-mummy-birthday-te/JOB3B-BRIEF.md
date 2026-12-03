# Job 3B: Telugu dub VIDEO v2: on-screen text in Telugu, mouths re-timed to the Telugu voices

You are a worker agent. Never call the advisor. If stuck, write what blocks you in REPORT-JOB3B.md and stop.
Repo rules: `CLAUDE.md` (no em-dashes, nothing private). Branch `reel/14-telugu-dub`.
Write only inside `projects/everyday-ai-mummy-birthday-te/`. Never write into `projects/everyday-ai-mummy-birthday-hi/`
except files that `media.py pull` restores there (or pull into our folder: your choice, say which).
Read first: `REPORT-JOB1.md` (section 5 on-screen text, `onscreen.json`), `REPORT-JOB2.md`, the Hindi project's
`video-v9c/join-c.sh`, `video-v9b/` (PLAN.md, assemble-b.py, join-b.sh), `video-v8/`, `video/LIPFLAP.md`,
`scripts/lipflap.py`, the `reel` skill (steps 8 and 9, traps), the `reel-qa` skill.

A parallel worker (Job 3A) is re-recording the Telugu audio. It writes `audio/dub-te-v2.json` (beats on the posted
timeline) and then `audio/dub-te-v2.wav`. Prepare everything else while it works; do the mouths when the json exists.

## Goal
A new full reel `media/view/PREVIEW-te-v2.mp4`: the same picture and timing as the posted
`out/final-instagram-c.mp4`, with:
1. **Every Hindi text on screen in Telugu written in English letters** (Sourabh 2026-12-03), e.g. the S4 wishes:
   Neha "Happy birthday Amma!", Mausi becomes a Telugu aunt ("Puttinaroju subhakankshalu Akka!" from her younger
   sister, sender label in Telugu kinship, e.g. "Chinni"), neighbour "Happy birthday aunty garu!". Calendar "Mummy"
   becomes "Amma". The S2 sticker ("Maps kholo > Ask Maps > bolke poocho") in simple roman Telugu. The S2 Ask Maps
   caption cards show the NEW Telugu lines (roman) from Job 3A (wait for `audio/dub-te-v2.json` / script). CTA cards
   at the end match the Telugu narrator lines (roman Telugu).
2. **Map labels in plain English** (his words): "Mithai ki dukaanein" becomes "Sweet shops", "Gole Market" becomes
   "Lakdikapul", "21 min paidal" becomes "21 min walk".
3. **Mouths re-timed to the Telugu beats**: re-run `lipflap.py` on each Telugu beat and re-render only the talking
   shots (and the hook), so mouths open and close with the Telugu words.
4. Audio = `audio/dub-te-v2.wav` exactly (mux at the end; no HyperFrames audio).

## How
- Pull from HF only what the re-render needs (the HyperFrames projects, art, mouth sprites for the affected scenes).
  Check the size first; up to ~2.5 GB is fine, more: stop and report.
- Render only what changed (`--from/--to` or per scene) and join with unchanged footage from the posted master;
  every join frame-exact (same frame count as the posted reel, 30 fps).
- Text: Baloo 2 800, same size, place and timing as the Hindi text, inside the safe zones; long Telugu roman words
  must not overflow (auto-size).
- New file names only, never overwrite.

## Gate before reporting
Run the `reel-qa` skill yourself on the result (or as a second agent): text correct and readable at phone size,
mouths move only on Telugu speech, every join clean, frame count equal to the posted reel, audio in sync.
Then `open -a "QuickTime Player" media/view/PREVIEW-te-v2.mp4` is NOT yours to do: just report.

## Report
`REPORT-JOB3B.md`: what was re-rendered, the list of every changed text (old > new), QA result, anything not done.
Do not commit.
