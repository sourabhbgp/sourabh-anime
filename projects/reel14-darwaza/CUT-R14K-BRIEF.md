# Brief: r14k, restore the scene 6 fall (Sourabh 2026-12-09, after watching r14j)

Worker agent, reel 14 "Darwaza" (folder `projects/reel14-darwaza/`). Do not call the advisor. Read
`video/r14/R14J-REPORT.md`, `video/r14/SPLICE-r14j-cut.md`, memories `fix-only-the-shot`, `new-name-per-render`.
Templates: `cut_r14j`/`mix_r14j.py`/verify scripts the r14j agent wrote (and r14i's).

## His note
"In scene 6 her falling is missing. I wanted her to fall." Restore the scene 6 inside hook echo exactly as it was in
r14i (r14i 1:11.43-1:14.27 in r14h terms minus 15.97 s, i.e. the 2.83 s cut as item "S6 hook echo" in r14j): the
ring, her "aa rahi hoon", her run and the fall, her cry, then the cut outside to the boys with the thud as r14i had it.
Remove r14j's substitute (the hook thud through the door at 0.1 s into the boys' shot) so the fall is not heard twice.
Everything else stays exactly r14j.

## Build and checks
- `video/r14/darwaza-r14k.mp4`, copy to `~/Desktop/darwaza-r14k.mp4` (about 2:21.4). Outside the restored range:
  frames, packets identical (shifted) and audio PCM proof, as before. Score rejoined at a pitch-matched point (r14i's
  own score there if it fits); use the r14j master stems.
- Whisper every line; strip of the two joins `reviews/r14/r14k-cuts.png`; watch both joins at phone size.
- No em-dashes; new names only; delete scratch.

## Report
`video/r14/R14K-REPORT.md`, 5 short lines first (length, what was restored, proof, anything weak, where to look).
Then stop and reply with only its path.
