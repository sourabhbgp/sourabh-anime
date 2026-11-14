# Slip masks (hook v6, B2 GIF approach, 2026-11-15)

All REL-g and FALL-g files are ALREADY pasted through their mask onto our plate: 0 px changed outside the mask
(checked per file, max diff 1 level). The builder can hard-swap whole frames; no further compositing needed.
Registration: every raw drawing measured against the plate by phase correlation on parts that never move
(cabinets, left saree / left tiles, hem): shift 0 px on all, 1 px on two. Colour: per-drawing gain + offset fitted
outside the mask. Raw drawings are not kept in the repo (scratchpad only).

## Release (K3b), plate `REL-g01.png`
- Plate = `v4/mo/crop-release.png` (K3 crop [300,400,1260,940]) upscaled LANCZOS to 1672x941. Scale to 1920x1080 in the build.
- ONE fixed mask `MASK-release.png` (white = drawing, feather 6 px, 12% of frame): her right hand + the ladle path
  (old ladle footprint and the straight-down fall to the frame bottom). Pleats, border, cabinets, stove outside it are the plate.
- Inside the mask the saree print is the drawing's own (small print shuffle between drawings, accepted as S1-17).
  The drawings are a little crisper than the upscaled plate; watch at full size.

## Fall (K4), plate `v4/F5-clean.png`
- ONE fixed mask `MASK-fall.png` (feather 6 px, 14% of frame): the floor right of her feet and the fall path right of
  the hem. It NEVER covers her feet or the hem (keep-out polygon round both feet and the hem, about 10 px outside them).
- Only where the raised handle passes in front of the hem/far foot (FALL-g06, g07, g08) a thin per-drawing matte of
  the ladle's own pixels (connected to the ladle in the floor region, feather 1.2 px) is added. Feet and hem pixels
  not under the ladle: 0 changed on every file.
- `FALL-g16.png` = `F6-settled.png` (kept, the approved end state) pasted through the same mask.
