# Full reel v5 QA (independent reviewers): REPORT ONLY, fix nothing

You are an independent QA worker. Never call the advisor; if stuck, write it and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. DO NOT change, render or fix anything: report only.
Video: `projects/reel13-story-copy/media/view/FULL-v5.mp4` (2:09.5, all six scenes; the music is still the
placeholder "At Rest", judged separately). Reference `ref/dl/ref.mp4` (band crop `crop=1080:608:0:654`).
Standards: `qa/HALF1-V2-QA-BRIEF.md`, `qa/HALF2-V1-QA-BRIEF.md`, the earlier reports `qa/HALF1-V2-*.md`,
`qa/HALF2-V1-*.md` (check what is now fixed), `qa/PART2-SOURABH-NOTES.md`, `S456-DECISIONS.md`, `HANDOFF.md`.
Sourabh says small motion details are fine ("people do not notice small details"): rank by what a first-time
viewer on a phone WOULD notice; put small things in a separate short "minor" list.

- **AUDIO+TECH** (load `reel-qa`, `sound-mix`): file, loudness (reel target), joins, every line synced, mouths,
  black/frozen/flash frames, the CTA pills timing and safe zones. Output `qa/FULL-V5-TECH.md`.
- **VISUAL+STORY** (load `reel-expression`, `continuity-check`, `cinematic`): what a first-time viewer notices
  (faces, hands, continuity, the key beats: the shaming, her cloudy eyes, his forced smile with wet eyes, the touch,
  the perfect tiffin, the tears, the pull-back ending), and whether the story lands; a score out of 10 for "would a
  first-time viewer stay to the end and feel it". Output `qa/FULL-V5-VISUAL.md`.
Each: a short summary on top (score, top 5 issues a viewer would notice, each with timecode and the fix you would
propose), then the rest. Reply with one line: score and path.
