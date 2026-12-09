# Reel 14 Darwaza: Edits trial post, status (2026-12-09, r14p replaces r14n; the r14n project and its sandbox copy were deleted)

Nothing is posted. The project is ready in Edits. You fill the share sheet and tap Share yourself.

## Files
- Video: `video/r14p/darwaza-r14p.mp4` (2:13.97 (133.97 s), 1080x1920, unchanged). Sandbox copy: `~/Library/Containers/com.burbn.basel.mac/Data/tmp/darwaza-r14p.mp4`
- Cover: `cover/cover-A-final.png` ("Beta aa gaya kya?"). Sandbox copy: `~/Library/Containers/com.burbn.basel.mac/Data/tmp/darwaza-cover-A-final.png`
  - Crops: `cover/cover-A-final-grid-3x4.png`, `cover/cover-A-final-feed-4x5.png`, `cover/cover-A-final-grid-1x1.png`. Guide: `cover/guide-A-final.png`
- Caption: `CAPTION.md` (caption 3, exactly as on `cover-caption.html`). **It is on your clipboard now** (`pbcopy`).

## Cover A fix
The blurred dark band is gone. The frame (r14p at 1:32.4) is moved down 300 px, and the top 300 px is new: Codex
outpainted more of the same ceiling, the door top and the curtain rod. That band is blended into the original frame,
and every pixel below it is the original frame (`cover/outpaint/make_plate_A.py`, then `cover/build_covers.py A`). The
line moved up 40 px (top 1240). Checked: the seam at full size (the curtain rod is not doubled), her face and the line
sit inside the 3:4, 4:5 and 1:1 crops, and the text stays inside the 60 px side margins.

## Set in Edits (through the MCP)
- Project **"Darwaza r14p trial"** (id 86B6F559-66E3-4384-9785-F20D880423C9), saved. It holds one clip, the MP4 as it is.
- Canvas 9:16, 1080x1920, 30 fps. Length 133.97 s, same as the master. The picture fills the frame with no crop or zoom (checked frames at 0:05 and 1:32).
- Audio present: volume 1, speed 1, -13.8 LUFS. Master true peak is -1.8 dBFS (ffmpeg). Edits shows "samplePeakDb +1.1" from its own meter; the file itself does not clip.
- No music, captions, filters, text or effects added.

## What you do by hand (the MCP has no share, cover or caption tool)
This session's Edits MCP has no tool to open the share sheet or to tap in it, so none of these could be set:
1. In Edits, open **Darwaza r14p trial**, then **Share to Instagram** (or Next).
2. **Cover**: choose a custom cover (add from your Mac / upload) and pick `darwaza-cover-A-final.png`. The file is in the sandbox tmp folder above, or use `cover/cover-A-final.png`. Check that it is not shifted or cropped.
3. **Caption**: paste with Cmd+V (caption 3 is on the clipboard). Check that the first line reads "Beta door chala gaya, Maa darwaze pe hi reh gayi 🤍" and the last line is the music credit.
4. **Trial reel: ON** (shown to non-followers first).
5. Leave tagging, location, collaborators and music empty. If Edits asks about an AI label, leave its suggestion on (the caption already says AI made the cartoon and voices).
6. Tap **Share**: your action.

After posting, turn the Automation Server off (Settings > Automation).
