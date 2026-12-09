# Reel 14 Darwaza: stage the TRIAL post in Instagram Edits (Mac) (worker brief)

Worker agent. Never call the advisor. No em-dashes. Sourabh's picks (2026-12-09): cover A ("Beta aa gaya kya?") and
caption 3 (both on `cover-caption.html`; files in `cover/`). Video: `video/r14n/darwaza-r14n.mp4` (2:13.97, final).
HARD RULE: you never post. You stop with everything filled and the final Share/Post button NOT pressed; Sourabh taps it.

## 1. Fix cover A first
Its top ~20 % is a dark blurred band (the frame was extended). Rebuild it (`cover/build_covers.py`, `cover-A.html`) so
the whole 1080x1920 is clean picture: a cleaner crop or a proper redraw/extension of the room top that matches the
frame (`scripts/codex_image.py` is allowed for an outpaint), same line and type, safe zones and grid crops checked.
Save as `cover/cover-A-final.png` and the crops. Write `CAPTION.md` with caption 3 exactly as on the page.

## 2. Edits
Read `docs/research/instagram-edits-desktop-mcp.md` and memory `edits-optional-last-step`. Edits is running with its
automation server on; the MCP server `metapilot-native` (http://127.0.0.1:19501/mcp) should be in your tools (if not,
say so and stop). Files must be copied into the app sandbox (`~/Library/Containers/com.burbn.basel.mac/Data/tmp/`).
Create a project from the MP4 (9:16, no edits to the picture or sound: no music, no captions, no filters), check its
length and that audio is present. Then open the share flow and fill what the tools allow: caption 3, cover A final
(as custom cover), Trial reel ON (non-followers only), and anything else the sheet asks that is plain (no tagging,
no location). If a field can't be set through the MCP, leave the project ready and list exactly which fields Sourabh
fills by hand (put the caption on the clipboard with `pbcopy`).
Stop before Share. Write `EDITS-TRIAL-STATUS.md` (what is set, what he must do, the cover and caption files), reply
with only its path.
