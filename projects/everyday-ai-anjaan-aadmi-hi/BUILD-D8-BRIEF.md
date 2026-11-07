# Reel nine: draft 8, new reaction shot with blink and funny lips

Project: /Users/sourabh/Desktop/sourabh-anime-reel09/projects/everyday-ai-anjaan-aadmi-hi. Work on video/build_v7.py (copy to video/build_v8.py), output out/draft-8.mp4, audio stays out/audio-v19.wav unchanged. No commit, no ElevenLabs, no new ChatGPT images, do not touch the main folder.

Sourabh approved plate media/art/v3/R3-b.png (941x1670). He wants: after Mummy's line the camera is on the son, who blinks and moves his lips in different funny ways. Funny, cute, never angry. Room must not move.

## 1. Patches from the sheet
media/art/v3/reaction/grid-v1.png: 3 columns, 2 rows, thin white gutters, each cell a copy of media/art/v3/reaction/face-crop.png, which is box (200,540,640,980) of R3-b.png upscaled 2x (reaction/CROP.txt).
Cells: 1 full blink, 2 half blink, 4 lips pushed to one side, 5 duck pout, 6 wavy flat lips. Cell 3 is REJECTED (reads as a sad frown): do not use.
For each cell: detect the cell, scale and register it to the crop using parts that must not change (hair outline, jaw, ear; check per cell, heads drift a little), match colour to the plate's skin. Paste ONLY a feathered mask over the eyes (cells 1, 2) or mouth area (cells 4, 5, 6) onto a copy of R3-b.png. Hair, background, jaw line and neck stay the plate's own pixels: diff outside the mask must be 0. No ghost of the old mouth or old eyes under the new one: in mouth cells remove the plate's pout. Save as media/art/v3/reaction/R3-b-<name>.png, same size as the plate. Check each at full size.

## 2. Timing
Reaction shot starts at the current frame 477 (15.90 s) and now runs through Papa's "Aur..." : Papa's voice is heard off screen over the son's face. Cut to Papa's shot at about 17.92 s, in the pause just before "aapka" (17.94), so we cut on the pause. About 2.0 s. Papa's shot starts there; remove his lip flap and blink for the part now off screen and keep "aapka shubh naam?" mouth exactly in sync. Papa's blink may go after "naam" if the shot allows.

Frames, on the plate R3-b.png:
0.00 base stare. 0.45 half blink 2 frames, full blink 3 frames, half blink 2 frames. back to base. 0.85 wavy lips, held. 1.35 duck pout, held to the cut, with one quick blink at about 1.65 if it does not look busy.
Mouth changes: 2-frame soft crossfade of the patch only, no hard pop. Camera locked on the plate, no zoom, no shake. If it reads busy at phone size, remove the second blink first.

Handle the plate's size in the build's framing: same cover logic as the other plates, no stretching.

## 3. Checks
Exact 29.618 s, audio identical to audio-v19, 0 black or flash frames, background pixels steady across the shot, cut before "aapka" with mouth in sync. Review stills of the patches at full size and at phone size with scripts/claude_review.py (EFFORT=high), asking only: angry or not, ghosted lips, face seams, is the lip change readable. Fix what fails.

Report short: patches kept, frames, final timings, what you changed, cost.
