# Independent QA: reel 13 Scene 1, step 2 render (2026-12-02)

You are an independent reviewer worker. Never call the advisor. Do not edit any file except your own report.
Do not generate images. Do NOT read any other report in this qa folder: judge fresh. Plain English, no em-dashes. Be strict: anything a viewer would notice on a phone FAILS.

The render: `projects/reel13-story-copy/s1anim/out/s1-step2-v3.mp4` (28 s, 1080x1920). It copies the reference
reel shot by shot: `projects/reel13-story-copy/ref/dl/ref.mp4` 0:00 to 0:28 (crop the band with
`crop=1080:608:0:654`). The plan: `projects/reel13-story-copy/s1anim/MOTION-PLAN.md`, `timing-s1.json`, the page
`projects/reel13-story-copy/scene1.html` (lines). Character sheets: `projects/reel13-story-copy/board/frames/S0-*.png`.

## Reviewer T (technical): load the `reel-qa` skill and run its full checklist on the render
(black, frozen or flashing frames, loudness, audio dropouts, every cut, say-see sync, lip flap, SFX on picture,
hands, continuity, framing, safe zones). Report: `projects/reel13-story-copy/qa/S1-V3-TECH.md`.

## Reviewer V (visual and feeling)
1. Lip sync: for every talking line, a strip of the mouth every 2nd frame; at PHONE SIZE does the mouth visibly
   change with the words and stay closed in silences; does only the speaker's mouth move.
2. Hands: every drawing at full size (extract frames at each drawing change): finger count, which hand, floating or
   fused fingers, paste seams, ghost limbs.
3. Faces: the boy's RIGHT eye GOLD on the picture LEFT in every frame; same face as the sheet; no added smiles (the
   reference boy never smiles in this scene); expressions match the reference's.
4. Motion vs the reference, shot by shot: build a pair sheet (reference frame vs ours at the same moments) and say
   where our motion is missing, wrong, jumpy or too much. Anything that pops, shimmers or jumps.
5. Does it feel like the reference (sad, quiet, the boy small and hurt)? Score out of 10.
Report: `projects/reel13-story-copy/qa/S1-V3-VISUAL.md`.

Both reports: a table (time or shot | problem | where in frame | exact fix), then the top fixes in order, then a
score out of 10. Reply with one line when written.
