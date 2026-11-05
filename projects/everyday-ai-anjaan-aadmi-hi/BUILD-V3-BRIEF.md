# Reel nine: make the mouths, then build draft 4 from the v3 art, then STOP

## Part 1: mouths, using Codex for the images (no Chrome)
For each talking plate, make media/art/v3/mouths/<plate>/ in the format of media/art/final/mouths/F03/ (see its NOTES.md, and the tools in media/art/final/mouths/tools/ and scripts/align_mouths.py). Crop the face, then generate the 2x2 mouth grid with Codex. Prompt goes on stdin, like this, run from the plate folder:
codex exec --skip-git-repo-check -s workspace-write --ephemeral --image face-1024.png - < prompt.txt
The prompt tells it to use its image generation tool, to save grid.png in the current folder, and gives: same face, same drawing, only the mouth changes, four mouths (truly closed, slightly open, open, wide), the exact spoken words and mood. Each Codex call takes a few minutes; run one at a time with a long enough wait.
Plates and words: D-v1 Mummy "Suniye... ghar mein koi anjaan aadmi ghoom raha hai." low and tense; G-v2 hero "Mummy... main hoon." sleepy; H-v2 Mummy "Arre!" big fake shock; I-v2 Mummy "Maaf kijiyega..." polite; I2-v2 Mummy "Din mein... kabhi dekha nahi na." sweet; F-v1 Papa "Aap... kitne din rukenge?" dead calm; J-v1 hero "Kya Papa..." sigh; K-v2 Papa "Aaye hain toh... follow karke hi jaiyega." polite. Papa's moustache stays the plate's own pixels. You cannot see images, so use scripts/claude_review.py with the check.png to get a look at each set (one combined review is fine), and fix only clear faults. At most 2 tries per plate. If a plate cannot be done cleanly, skip it and say so.

## Part 2: the build

Repo root /Users/sourabh/Desktop/sourabh-anime-reel09, project projects/everyday-ai-anjaan-aadmi-hi/. Read board/DIRECTOR-V2.md (the shot table is the edit), media/art/v3/ART-MAP.md, BUILD-NOTES.md, video/build_film.py. Copy build_film.py to video/build_v3.py and edit that. Audio is final: out/audio-v8.wav. Output out/draft-4.mp4, 1080x1920, 30 fps, 27.10 s.

Plates, all in media/art/v3/, by director shot:
1 B-v1.png | 2 C-v6.png (his pick), slow tilt from his feet up to the shadow head | 3 D-v1.png | 4 E-v1.png | 5 C-v6.png, tight crop on the flip-flops | 6 A-v2.png | 7 G-v2.png | 8 H-v2.png | 9 I-v2.png | 10 G2-v2.png | 11 I2-v2.png, slightly tighter | 12 F-v1.png | 13 J-v1.png | 14 J2-v1.png | 15 K2-v1.png | 16 K-v2.png | 17 K2-v1.png.
Use the shot table's times. Snap cuts inside Mummy's long line to 1 or 2 frames before the word starts, using the loudness of the beat in media/voice/v4/beats/04-maaf.wav (start 10.99 on the film).

Rules for this film (these differ from draft 1 on purpose):
- HARD CUTS everywhere, no dissolves. Paper up or down swaps: 2 to 3 frames on the sound; shot 15 to 16 lowering is a 6-frame wipe along the paper's top edge.
- Thriller half, shots 1 to 3: slow creeping pushes as in the table (100 to 108 percent). Shot 2 tilts from the flip-flops up to the shadow's head, starting at about 2.3 s and easing to a stop by 3.1 s, over a plate scaled about 1.5x. Shot 4 is locked, shot 5 locked.
- From shot 6 on, the camera is LOCKED. Stillness is the joke. Do not add pushes.
- NO stickers, no overlays, no sweat drops, no vignette in the bright half. Set OVERLAYS and STICKERS empty.
- Shot 12: one slow blink at about 16.9 s if a closed-eye version is available; otherwise skip it.
- Dark frames (shots 1, 3, 4): lift them a little in the grade so they read as a dim home at night with one lamp on, not a black horror house. Leave shot 2 as it is: it is his pick.
- Scale each plate to cover the frame, no black edges. No camera shake, no part warps.
- Lip flap as in build_film.py, reading media/art/v3/mouths/<plate>/ when present, with the correct beat wav from media/voice/v4/beats/ (08-follow.wav for the last line). Mummy's line 04-maaf crosses shots 8, 9 and 11: run one state list over the whole line and map film time onto it, using each plate's own mouths. Shot 10 shows the hero while Mummy speaks: no flap on him. Render once all mouths are done, and keep the script ready to re-run.

Checks: duration, 0 black or frozen frames beyond the locked shots being still by design, loudness -14 LUFS after mux. Note: run scripts/flicker_scan.py and dropout_scan.py.
Report short: what you built, how to rebuild, what is weak. You cannot see images, so state what you could not verify. No commit, push or post.
