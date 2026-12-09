# Brief: r14i, trim the opening hard (Sourabh 2026-12-09)

You are a worker agent on reel 14 "Darwaza" (branch `reel/14-darwaza`, folder `projects/reel14-darwaza/`). Read the
repo `CLAUDE.md`, then `NEXT-SESSION-PLAN.md`, `video/r14/R14H-REPORT.md` (head -15), `director/PLAN-scene3.md`,
`director/PLAN-scene4.md`, `video/r13/CHECK.md`, and the memories `fix-only-the-shot`, `cut-safe-keep-emotion`,
`new-name-per-render` in `~/.claude/projects/-Users-sourabh-Desktop-sourabh-anime/memory/`. Load the skills
`sound-mix` and `reel-qa` before the build. Do not call the advisor.

## His note (verbatim gist)
"It feels lengthy; at this point (scenes 2 to 3) I want to skip the video. Trim a lot, but keep the story. The only
things that matter between scene 2 and scene 4: he grew up, he goes in the cab, he goes to a different country, and
Mummy gets emotional. Cut the hug, the feet touch, him taking the trolley out. The bell exchange is fine."

## The new opening (base: `video/r14/darwaza-r14h.mp4`; the opening is the same as r14g)
1. Hook and scene 2: unchanged in content. You may tighten set-up or dead air (never her floor-face hold, never the
   scold, the jump or the school-shoe push-in's emotional point). List any trim with seconds.
2. Shoes transition (0:14.2 to 0:18.4): keep (this is "he grew up"). Tighten only if it drags.
3. Scene 3 (about 0:18.4 to 0:41.2) becomes only:
   - her at the door calling after him, "Aaoge toh ghanti aaram se bajana!" (S3-03b, front camera);
   - him at the cab window, "Bilkul nahi! Jab tak daantogi nahi, ungli nahi hataunga!", the cab goes (S3-04a/b);
   - her at the switch, the smile, then her wet-eyed close-up (S3-05a/b and the peak close-up S3-05c-cu-pk): this is
     "Mummy gets emotional"; keep its hold.
   CUT: shot 1 (trolley over the step), the hug ask "Beta, ek baar gale toh...", his "Mummy, flight chhoot jayegi!
   Pahunch ke phone karta hoon.", the feet-touch insert, the behind-her empty-step shot, the hug arms entirely.
   Check: S3-03b shows her arms coming down. Without the hug that gesture may read odd. Watch it at phone size; if it
   reads odd, start the shot later in its held frame, or open on S3-05a for her line instead. No new drawings in
   this round; if only a new drawing fixes it, say so in the report and do not draw.
4. Scene 4 (the flight, the airport, her relief, about 0:41.2 to 0:52): keep "abroad is shown" (plane + snowy
   airport + his "Mummy! Pahunch gaya!") and her relief, but trim hard: e.g. the jet-above-clouds slide, the porch
   look-up length, the 3.5 s relief hold. Target: scene 4 about 6 to 7 s.
Target for the whole opening (0:00 to the start of scene 5): at least 15 s shorter than r14h.

## How
- Write `video/r14/CUT-R14I-PLAN.md` first: a table of every shot from 0:00 to the start of scene 5 with r14h
  timecodes, KEEP / CUT / TRIM, seconds saved, total. Then build.
- Build `video/r14/darwaza-r14i.mp4` (and copy to `~/Desktop/darwaza-r14i.mp4`): r14h with those ranges removed.
  Everything after the opening must stay frame-identical (shifted) and its audio sample-identical (shifted):
  prove it with `video/shot_splice.py`-style verify as in `video/r14/SPLICE-*.md`.
- Sound: no voice take changes, no time-stretch. Remove the cut lines cleanly. The score is one continuous mix: rejoin
  it at musically matching points (equal-power crossfade, as r13's flight insert did), never a jump on a beat; lane,
  cab and room beds crossfaded at the new cuts; the cab honks/door that belonged to cut shots go with them unless
  they help. Loudness -14 LUFS, true peak under -1 dBTP.
- Checks: whisper every kept line in the opening (no word lost), a contact strip of every new cut
  (`reviews/r14/r14i-cuts.png`), watch each new join at phone size (cut mid-motion, jump cuts, a line starting on a
  wrong face, music jump).
- Rules: no em-dashes in anything you write; new file names (never overwrite r14h); Mac has 16 GB, run heavy jobs
  one at a time; delete your own scratch renders when done.

## Also (writing only, no build)
In the same plan file, section "Further cuts (rest of the reel)": scenes 5 to 10 in r14h (now 2:48), list safe
cuts (set-up, repeats, long transitions, dead air, a line the story survives without) with r14h timecodes and
seconds each, ranked by seconds saved per story lost. Never an emotional hold on a face that carries the beat. Say
honestly which ones hurt the story.

## Report
Write `video/r14/R14I-REPORT.md` (10 short lines first: new length, seconds saved per scene, what reads weak, what to
look at first with timecodes), then stop and reply with only its path.
