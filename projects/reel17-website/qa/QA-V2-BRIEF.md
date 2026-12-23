# Independent QA, reel 17 v2
You are a fresh reviewer. Work alone: start no other agents, never call an advisor. Load the `reel-qa` and `continuity-check` skills.
Video: `projects/reel17-website/build/reel17-v2.mp4` (22.80 s, 684 frames). Times: `audio/timing-r2.json`. Intent: `PLAN.md`, `DIRECTOR-R2.md`. Read no other report.
Work from full-size frames and frame by frame strips, not contact sheets. Look hardest at:
1. The pull back 0.00 to 3.95: any swap, softness, speed jump, doubled edge.
2. The chair turn 3.95 to 4.65 (frames 118 to 140, above all 124 to 125) and the turn back 21.67 to 22.80. Does it read as a person turning, or a jump?
3. Body: legs, arms, hands, fingers, eye colours (gold on picture left, brown on right) in every pose AND every in-between. Sourabh already caught a missing leg.
4. Every spoken line: lips on the words, closed in pauses, head not popping, blinks natural. Faces: surprised, amused, proud, warm, easy goodbye; not stern.
5. The website: address readable on a phone, not covered by hair or hand; steps match the words. Address line never over his face or hair.
6. Watermark (`brand/watermark/README.md`): touches nothing important in any frame.
7. The loop: play the end into the start. Black, frozen, flashing frames; sound identical to `audio/reel17-audio-r2.wav`; safe zones; nothing from "Kitne aaye?".
Write `qa/QA-v2.md`: line 1 PASS or FAIL and a score out of 10; then issues sorted worst first, each with time, frame number, what is wrong, exact fix, and
MUST FIX or NICE. Do not invent issues to fill a list. Save proof strips in `qa/proof/`. Last line `QA done`. Change nothing else. No em-dashes.
Do your own full pass first. Only then open `qa/QA-v1.md` and say for each old issue: fixed, better or still there. The watermark is now absent from the film part on
purpose. Compare v2 against v1 at every place you did not expect to change: nothing good may have broken.
