# Independent continuity + technical QA: ep 02 v5. Round {ROUND}

Do not call the advisor. Never start other agents. Change no file except your report. Load the `reel-qa` and
`continuity-check` skills.

**Video:** `final/out/preview-sarjo-v5.mp4` (with the song) and `final/out/final-v5-nomusic-clean.mp4` (the Edits base).
**Story and cues:** `STORY.md`, `final/timing.json`, `final/open/timing-open5.json`.

**The creator's overrides** (these are NOT faults):
- A small open smile with a blush at the pickup (`BETRAYAL-TEST-BRIEF.md`, addendum).
- Light, held-in faces in the opening (`IRRITATION-BRIEF.md`).
- LOTS of cut hair on his face (`MORE-HAIR-BRIEF.md`).
- No room or fan bed in the preview (`final/MUSIC-PREVIEW.md`).
- The nose tuft he blows off in the opening (it replaces an old upper-lip strand).

## Check across every cut and every frame
- **The boy:** the same face, the amber eye at picture-left, hands under the cape, and the face-hair map consistent
  (only growing in the opening, the same from the brush onward).
- **The barber:** the same man, the kada on his LEFT wrist, and he never looks at the boy.
- **ONE brush:** the same size and spot, and it never touches the boy.
- **The set and eye-lines.**
- **Picture:** black, frozen or flashing frames; jumps; dissolves that show two heads or two brushes; seams; hands;
  safe zones (the brush and the faces above the bottom 420 px and below the top 250 px).
- **Audio:** dropouts; every snip, tick, sniff, blow and brush sound on its picture within 2 frames; the song's start
  and end; loudness (preview -14 to -16 LUFS; the clean base peak about -1.5 dBFS); the loop.

## Score out of 10
Start at 10, then take off:
- 2 for each major. A major is a story or continuity break a viewer notices, two heads or two brushes, the brush or
  a face in the safe zone, or a sound off its picture by more than 2 frames.
- 0.5 for each minor.
- 0.25 for each nit (at most 1 in total from nits).

Write `reviews/QA-V5-TECH-R{ROUND}.md`:
- PASS/FAIL per shot, with timecodes and an exact fix for each fault.
- The score, with its arithmetic.
- A 3-line summary.

Reply with one line: the score, plus any majors.
