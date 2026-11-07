# Reel nine: draft 10, Papa's on-model head in the ending

Project: /Users/sourabh/Desktop/sourabh-anime-reel09/projects/everyday-ai-anjaan-aadmi-hi. Copy video/build_v9.py to video/build_v10.py, output out/draft-10.mp4, audio unchanged out/audio-v19.wav. Read BUILD-D9-REPORT.md and QA-D9-REPORT.md. No commit, no ElevenLabs, no ChatGPT, no Chrome tabs, do not touch the main folder.

ORDER: complete render of out/draft-10.mp4 with step 1 first. Never finish without it.

## 1. Papa's head (Sourabh rejected the realistic K4 face)
media/art/v3/papa-end/K6-head.png (1254x1254, flat warm wall behind) is his approved film-style head. K6-face-grid.png is 3x2: 1 blink, 2 slightly open, 3 half open, 4 wide aa, 5 round oo, 6 closed. K5-* is REJECTED: do not use.
Replace the head of the K4 body in every pose that shows his face (base, palm, namaste, tilt). Cut K6 out cleanly from the flat wall (hair strands, ears), keep the moustache and glasses; do not keep the K6 collar unless it joins better: the join sits at his neck and must look natural against the K4 shirt. Scale so head size is natural to his shoulders: a slightly large cartoon head is fine, about the proportions of F-v1.png. No trace of the old K4 head, hair or ears: rebuild the wall behind with K4-base's room. Match the skin colour of his face to his hands and neck in the K4 body, or shift hands to match, whichever looks one person. Mouth and blink patches from the grid, registered to K6-head, mouth area only / eye area only. Rest mouth = K6-head's. Cell 1 blink lids are slightly uneven: use it, or make both lids the same.
Tilt pose: rotate the K6 head about 8 to 12 degrees as in draft 9, in-between angles as before, mouth rotates with it.

## 2. QA-D9 nice-to-haves
- Palm starts about 24.6, full by 24.75, holds to about 25.45.
- Pose fades 2 frames, or hard swaps on a mouth change: no two arms visible.
- Paper-up shots 21.77 to 22.30 and 28.97 to end: paste only the paper and Papa onto K4-base so the lamp and plant do not shift.

## 3. Finish
Check: exact length, audio unchanged, 0 black or flash frames, room steady, hands, neck join, hair edge at full size, lip sync on every word of both lines (use a word-level sample, not 7 frames). Review stills with scripts/claude_review.py (EFFORT=high), comparing to F-v1 for "same man". Fix what fails.
Then out/draft-10-phone.mp4, under 9.5 MB, 1080x1920, AAC 192k from audio-v19.wav, peak at most -1 dBTP with loudness near -14 LUFS.
Report short: what changed, what remains, cost.
