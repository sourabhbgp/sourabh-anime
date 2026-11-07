# Reel nine: draft 9, Papa's new ending poses plus QA fixes

Project: /Users/sourabh/Desktop/sourabh-anime-reel09/projects/everyday-ai-anjaan-aadmi-hi. Copy video/build_v8.py to video/build_v9.py, output out/draft-9.mp4 on the unchanged approved audio out/audio-v19.wav (29.618 s). No commit, no ElevenLabs, no new ChatGPT images, do not touch the main folder or any Chrome tab. Read QA-D8-REPORT.md.

ORDER: get a complete render of out/draft-9.mp4 first with steps 1 to 3 working simply, then polish. Never end without draft-9.mp4 existing.

## 1. Ending plates
media/art/v3/papa-end/: K4-base (paper on lap), K4-palm, K4-tilt, K4-namaste, K4-paperup. Sizes differ by a pixel or two. Shots 15, 16, 17 move from K-v3 / K2-v2 to these.
- Room must not jump between poses: register each pose to K4-base on the room, and paste only Papa's changed body area with a feathered mask onto K4-base. Check K4-tilt: it drifted most; its head tilt may be reduced by a small rotation of the head region if it looks too much, without warping the room.
- Framing: one fixed crop for all these shots, about 1.3x, centred on Papa, so his shoes are out of frame and his face is larger; about half-frame rule, room still visible. Fixed: camera does not move.
- Match his earlier shots: his shirt in F-v1.png is lighter blue-lavender: shift the shirt colour in the plates toward it with a mask. Do not touch his face.

## 2. Ending timing (words from media/voice/v19/timing.json and the D7 report)
21.77 paper up (K4-paperup, with the snap). 22.33 paper lowers, K4-base. 23.04 line starts. About 24.84 to 25.50 "ko share kijiye": K4-palm. Back to base at 25.55. Blink 25.57 to 25.70. 25.97 "Aaye hain toh...": K4-tilt, held through the pause to 27.31. "follow karke hi": base. On "jaiyega" (about 27.9): K4-namaste, held past the last word to the final paper snap 28.968, then K4-paperup with the snap, to the end.
Pose changes are soft: 3 to 4 frame crossfade of Papa's area only, no pop. Exception: the paper snaps stay hard on the sound.

## 3. Papa's lips and blink
papa-end/K4-face-grid.png, 3x2 cells, each a copy of K4-face-crop.png (box in CROP.txt, from K4-base): 1 blink, 2 slightly open, 3 half open, 4 wide "aa", 5 round "oo", 6 closed flat. Register each cell to the crop, paste only mouth area (or eyes, for the blink). Lip flap by the existing method from the real audio of 08-share-follow, closed in the pauses. It must work on all poses: for K4-palm and K4-namaste, the head should match base; for K4-tilt, rotate and place the mouth patch to fit his tilted head. No ghost lips. Say-see check on every word.

## 4. QA fixes in the reaction shot (after draft-9.mp4 exists)
- Wavy lips start at frame 499 and duck pout at 509, so his mouth is still before Papa's "Aur" at 17.05 (f511). Hard swaps, no 2-frame fades.
- Full blink frame held 4 to 5 frames.
- Paint out the thin tail left of the wavy lips stroke; stroke no heavier than his jaw line.
- Window in R3-b: repaint only the window glass with trees and moon like the neighbouring shots (use the window from K4-base or I-v2), and warm match. Skip if it looks pasted.

## 5. Finish
Check exact length, audio unchanged, 0 black or flash frames, room steady across pose changes, hands at full size, sync. Review stills with scripts/claude_review.py (EFFORT=high). Then make out/draft-9-phone.mp4, under 9.5 MB, 720x1280 or better, same audio. Report short: what changed, what you skipped and why, say-see result, cost.
