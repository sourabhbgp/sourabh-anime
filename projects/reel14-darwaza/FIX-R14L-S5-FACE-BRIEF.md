# Brief: r14l, scene 5 talking face misaligned (Sourabh 2026-12-09, watching r14j)

Worker agent, reel 14 "Darwaza". Do not call the advisor. Diagnose and draw now on r14j (scene 5 has the same times in r14j and r14k). Splice base: `video/r14/darwaza-r14k.mp4`, being built by another agent now: before step 3 wait until `video/r14/R14K-REPORT.md` exists (check every few minutes) and
report says PASS; else stop and say so). Read `video/r14/SPLICE-r14d-s5.md` (the scene 5 age-55 redraw, r14h
52.70-71.43 s, where this came from), memories `fix-only-the-shot`, `head-locked-features-only`,
`mouths-frame-by-frame`, `new-name-per-render`. Load skills `reel-qa` and `reel-expression`.

## His note
Screenshot at r14j 0:47 (scene 5, Mummy about 55 in the chair, phone at her ear, saying "Haan haan, tum kaam karo.
Main kahan bhaagi ja rahi hoon." or the line before it): "when she is talking the face is not aligned; the frame of
the face is coming out." i.e. the lip-flap mouth drawings do not sit on the base face: the face jumps or a patch edge
shows when the mouth swaps.

## Do
1. Find every talking shot of scene 5 in r14k (both her lines). Dump the frames of each mouth swap at full size and
   measure: face offset between open/closed drawings (eyes, nose, jaw, hairline), any visible patch edge or colour
   seam, the push zoom applied the same to both.
2. Fix at the source: the mouth drawings must be the SAME drawing with only the mouth changed (head locked, features
   only), registered to the pixel under the same push. If a drawing is off, redraw it from the approved base frame
   (not a patch on a patch); `scripts/codex_image.py` for any new drawing; check at full size before use. Also check
   her other scene 5 shots for the same fault.
3. Splice only those shots into r14k with `video/shot_splice.py` + `--verify` (0 frames/packets differ outside,
   audio equal). Output `video/r14/darwaza-r14l.mp4`, copy to `~/Desktop/darwaza-r14l.mp4`.
4. Strip every swap before/after `reviews/r14/r14l-s5-mouths.png`; frame-by-frame look at the whole talking range.
No em-dashes; new names only; delete scratch.

## Report
`video/r14/R14L-REPORT.md`, 5 short lines (what was wrong, measured offset, what was redrawn, proof, where to look).
Then stop and reply with only its path.

## ADDED (his second screenshot, same fault)
Scene 8 gate: old lost-look Mummy (bump, red tee, pink pallu in hand, lamp at the door) talking to the boys, "Suno!
Mera Beta nahi dikha? Tumhare saath hi padhta hai." (S8-04 redrawn in the lost look with aa/oo mouths in r14h,
`video/r14/SPLICE-r14h-c-gate.md`). "When she is talking the face is not aligned properly." Same diagnosis, same fix,
same splice in the same r14l build. After both, also scan EVERY other talking shot in the reel (all characters) for
the same misalignment and list any you find in the report (fix them too if the fix is the same kind).
