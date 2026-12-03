# v6-end notes (2026-11-28)

## What
- **Every face after the opening is clean, then carries the v6 hair.** One Codex in-place edit per face on a square
  face crop ("remove every clipping, change nothing else"), scaled back, registered by ECC (shift under 0.5 px) and
  pasted with a feathered ellipse. Then `hair.draw` (all 191 hairs, the tuft included) through each face's three
  landmarks. Per-face skips: FA-happy `lip, lip_l` (open smile); FD-up `lip, lip_l, lash, edge_l*` + auto_skin (open
  mouth, turned head); S1-08r2 `lash, lid_*` + auto_skin (brimming eyes stay clear); FC-down auto_skin.
- **Ending trimmed to 134 frames** (v5 185): C 30, D 20, E 24, last shot (08r2) 60. 08r1 dropped. The cut to E is
  50 frames after B ends (P+178, the second "kaahe ghabraaye"). I used D 20 instead of the brief's "about 22" so the cut
  lands exactly on P+178; E is 24.
- **Eyes brimming, nothing spilling:** in the Codex clean edits, the tears and hanging drops were removed and replaced by
  a wet waterline inside the lower lid in **FC-down (E), FD-up (D) and S1-08r2 (last shot)**. No drop on any cheek.
- **Ends on the cute hurt look** (08r2, the barber's hand works the hair at top right, cold soft snip at frame 96). The
  button is in: one small "pff" at the nose, round mouth for 8 frames (112 to 119) pasted on the locked head
  (`S1-08r2-blow.png`), nothing else moves; then the hard cut to the loop. `BLOW=0` builds it without.
- **pre/** = 02 insert 24 + 03W 48 + 03c 24 + A 48 = 144 frames, the v5 cameras unchanged, faces re-haired.

## Files
- `faces6.py` (re-runnable): writes `betrayal-test/v2/reg6/{FA,FA-happy,FA-sad,FC-down,FD-up}.png` and
  `final/v6/frames/{S1-03Wr1,S1-03r1,S1-08r2,S1-08r2-blow}.png`. No v5 file is touched. Clean versions without hair:
  `clean/<k>-clean.png`.
- `clean/` crops, `jobs-clean.json`, Codex outputs `clean/out/` (8 images, quota 25 to 26 %).
- `build_end6.py`: writes `frames/` (ending), `pre/`, `timing.json` (all frames relative to each block's first frame;
  `pre.P` = 96 is the pickup cut).
- `look/strip-360.jpg` (ending, every 3rd frame, red line = y 1500), `look/pre-360.jpg`, `look/faces6.jpg`
  (every face at full crop size), `look/seams.jpg`, `look/clean-ab.jpg` (Codex before/after), `look/eyes.jpg`.

## Checks
- Full size: every face crop (faces6.jpg, eyes.jpg) and the pasted faces in frames (seams.jpg): no seam, no ghost, same
  expression as v5, no tear outside the eye. 360 px: strip-360 and pre-360, faces and the pff mouth read.
- Brush head above y 1500 in C, E and pre (02, 03W, 03c, A) as v5. Kada and thread on the barber's LEFT wrist (08r2).
  One brush. Hard cuts only; face swaps inside a shot are features on the locked head.

## Round 2 (ep02-v6)
- Re-run on the regenerated hairmap (190 hairs, bigger nose tuft). Small wide faces (FA, FA-happy, FA-sad, FC-down,
  S1-03Wr1) at `level` 0.6 (`LEVEL` in faces6.py; named hairs stay); close faces at 1.0. `snip_soft` is a list.
  360 px re-check: `look/wide-360.jpg`, `look/strip-360.jpg`, `look/pre-360.jpg`: stare, smile and sad read, the tuft shows.

## Round 3 (ep02-v6): the last shot is the opening's gag as a callback
- Last shot (frames 74..133): cold snip 84; "pff" mouth 100..107; the nose tuft hops 102..111 and lands back on the same
  spot at 112 (model: `open/build_open_v6.py` tuft_xform, 112 plate px up through the face affine, one full turn), then
  the held hurt look to 133 and the hard cut. Face hair without the tuft is pre-drawn (`final/v6/frames/S1-08r2-notuft.png`,
  `S1-08r2-blow-notuft.png`, affine in `S1-08r2-affine.json`); `build_end6.py` renders the 6 tuft hairs per frame with
  `hair.render`. Now needs cv2: run it with `uv run --with opencv-python-headless --with numpy --with scipy --with pillow`.
- Three changes from the model so it reads on this smaller, tilted face: the hop goes SCREEN-up (not head-up), it arcs
  left between the eyes (dx -30, so it never crosses the brimming brown eye), and the tuft hairs are drawn 1.7x thicker
  in this shot. The camera push grew a little (z 1.00 to 1.16, toward his face; the barber's eyes and scissors stay in).
- timing.json: snip_soft [84], blow 100, tuft_hop 102, tuft_back 112. C, D, E and pre unchanged.
- Checks: full size every frame 98..115 (`look/tuft-hop-full.jpg`): the tuft rises to the brow, turns, lands back, no seam;
  360 px (`look/tuft-hop-360.jpg`): the pff mouth reads clearly. The tuft reads but is small (a dark star about 15 px tall).

## Open points
- If a blind read still misses the tuft at phone size, the fix is a closer framing for the gag (a push or cut in to his
  face over 96..113), which changes the shot, so it is the orchestrator's call.
- B is not here (v6-arm). The C first frame (brush lifted, wide) is unchanged from v5, so it should still follow B.
