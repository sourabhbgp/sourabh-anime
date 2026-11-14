# 16:9 stage: how the copied compositions become 1920x1080

Plan as of Sourabh's 2026-11-14 change: each new panel is a **composed 16:9 frame** (not the old picture widened).
The stage is a native 1920x1080 frame, panels fill it, and every timing, ease, cut and scale amount stays exactly as
posted. Push origins, drifts and overlays are **re-aimed on the new art** through `panel-map.json`.

## Files

| file | what |
|---|---|
| `tools/to_wide.py` | the converter: `video/compositions/<sid>.html` (never edited) + `panel-map.json` -> `video/wide/<sid>.html`, a host project `video/hosts/<sid>/`, and `todo/<sid>.json` |
| `tools/wide_dump.mjs` | loads each converted scene in headless Chrome and records every origin/drift the shim mapped (old and new values) and any JS error -> `todo/<sid>.runtime.json` |
| `tools/wide_todo.py` | writes `todo/<sid>.md`, the per-scene list of every value to re-measure, with the old origins and drifts in its tables (reads the merged map, never writes it) |
| `tools/place.py` | placement from two matching points (old panel px vs new art px) |
| `tools/make_placeholders.py` | placeholder panels: old panel centred at full height on a blurred wide copy (`new/placeholder/`) |
| `tools/compare_wide.py` | contact sheet + diff: posted reel vs the 16:9 render (crop where the old picture sits) |
| `panel-map.json` | base map: every panel/kb/overlay key, empty (`null`). Do not edit during parallel builds |
| `panel-map.d/*.json` | per-builder overrides, deep-merged over the base in name order (later files win; dicts merge per key: panel, scene, kb, overlay). `00-s1-placeholder.json` points s1 at the placeholders and sorts first |
| `tools/render.sh <sid>` | renders `video/hosts/<sid>` to `render/<sid>-wide.mp4` behind the machine-wide lock `/tmp/film02-render.lock` (one render at a time; stale lock of a dead pid is cleared; released on exit) |
| `video/assets/new` | symlink to `copy/new/`, so map paths look like `assets/new/w/s1a-twirl.png` |

Scenes converted: hook-c, s1, s3, s4, b-s5, s6, b-s7, s8 (not b-s2: it is being replaced). Rebuild everything:

```sh
cd projects/film-02-mummy-birthday/copy
python3 tools/to_wide.py --all && node tools/wide_dump.mjs hook-c s1 s3 s4 b-s5 s6 b-s7 s8 && python3 tools/wide_todo.py
cd video/hosts/<sid> && npx --yes hyperframes@0.8.78 check        # one scene
tools/render.sh <sid>                                              # one render at a time, waits for the lock
```

## Patch steps after `to_wide.py` (run in this order before rendering)

- s3: `python3 new/derived/s3fix/patch.py` (fix2: cutaway s3h-busy and the return shot removed; s3h-give runs 0 to 5.40
  as one take, push 1.00 to 1.07, her lip flap over both lines from the full posted states).
- s4, s6, b-s7: `python3 new/derived/phones/patch.py <sid>` (b-s7 after b4's `patch.py`).
- After motion (hook-c only): `python3 new/derived/rewind/patch.py` (rewind icon centred, 300 px, dark disc).
- LAST, after all of the above: `python3 new/derived/motion/patch.py hook-c b-s5 s1 s3 b-s7` (motion touches: kheer steam,
  dust motes in the sun shafts, monitor flicker while the game runs; overlays only, re-runnable, config `CFG` in the file;
  `viz.py` draws it on the art, `snap.mjs <sid> <t>` screenshots a seek, `sheets.py` makes the 1 s render sheets).
  After a b-s5 render, rebuild `new/derived/b-frame0-comp.png` (frame 0 of b-s5 + offsets so hook-c's last frame
  matches it, see FINAL-NOTES motion) BEFORE rendering hook-c.

## Parallel scene builders (rules)

- Each builder writes ONLY `copy/panel-map.d/<builder>.json` (same shape as the map, only the keys it owns). Never
  `panel-map.json`, never another builder's file. `to_wide.py`, `wide_todo.py` and `place.py` never write the map
  (`to_wide.py --seed` does, setup only).
- Run the tools only for your own scenes: `python3 tools/to_wide.py <sids>`, `node tools/wide_dump.mjs <sids>`,
  `python3 tools/wide_todo.py <sids>` (each writes per-scene files only). Never `--all` while others build.
- A panel shared across scenes (s1a-twirl: s1, b-s7; s3h-give: s3, b-s7; s5r-angry-b: b-s5, b-s7) belongs to ONE
  builder: the one whose scene comes first. Others read it, never set it.
- Merging is per key, so set `src` AND `place` together for a panel (a src alone keeps the placeholder's place).
- Renders only through `tools/render.sh <sid>`.

## How the conversion works

1. **Frame.** Root `data-width/height` 1920x1080; `.shot`, `.kb`, `.jolt`, `img.panel` 1920x1080; panels
   `object-fit: cover` (the 1672x941 art loses under 1 px).
2. **Placement.** Everything authored in OLD px (the 1080x1920 panel) reaches the new frame through a placement
   `P = [sx, sy, dx, dy]` (new = s * old + d). Each panel has one placement in the map; the default
   `[0.5625, 0.5625, 656.25, 0]` is "old picture centred at full height", exactly right for the placeholders.
3. **Overlays** (mouth sets, svgs, phone/game screens, sprites, steam boxes, stickers, end-card text): every element
   that is not a panel or a full-frame fill is wrapped, one per element (mouth m0..m3 as one group), in
   `<div class="wol" data-wol="<key>">` carrying its placement as a CSS matrix. Inside, nothing changed: content, sizes
   and their own GSAP x/y stay in old px. The wrapper sits inside the `.kb`, so overlays ride the Ken Burns.
4. **Full-frame fills** (tints, dims, cool, dips, shade, vignettes, glows): they fill the 16:9 frame. Gradient centres
   and sizes given in px are mapped with the placement (subject glows); %-centred vignettes are resized to keep their
   share of the frame; vertical gradients with px stops (s8 `.grad`) map y only. Angled linear gradients are kept and
   listed as look checks.
5. **Ken Burns.** The scene's IIFE gets a wrapped `gsap` (`__wideGsap`). On `.kb`, `.jolt` and `img.panel`
   elements only: `transformOrigin: "Apx Bpx"` becomes the map's measured `origin`, else the placement applied to the
   old origin; numeric `x`/`y` are multiplied by the map's `xy` factors, else by the placement scale. Scale values,
   durations, eases and positions pass through untouched, so table-driven scenes (b-s5, b-s7 `MOVE`/`DRIFT`) work too.
6. Full-screen UI shots (s4 fs, s6 fs) keep their `.fs-bg`: the shot's panel, blurred, now full 16:9 behind the phone.

## panel-map.json and panel-map.d/<builder>.json (same shape; builders write only their own .d file)

```jsonc
{
 "default_place": [0.5625, 0.5625, 656.25, 0],
 "panels": {                               // key = the OLD src exactly as the composition has it (v8 and v9c differ)
   "assets/img/v8/s1a-twirl.png": {"src": "assets/new/w/s1a-twirl.png", "place": [s, s, dx, dy], "measured": true}
 },
 "src": {"assets/img/mouths/s1a-twirl/mouth0.png": "assets/new/mouths/s1a-twirl/mouth0.png"},   // any other asset
 "scenes": {
   "s1": {
     "kb":       {"ckb": {"origin": [x, y], "xy": [kx, ky]}},
     "overlays": {"twm": {"place": [s, s, dx, dy]}},     // null = use the panel's place
     "fills":    {"glow": {"place": null}}
   }
 }
}
```

- A panel is shared across scenes (s1a-twirl is in s1 and b-s7): measure it once.
- `origin` is NEW frame px (where the push aims in the new art). `xy` multiplies the old drift values (e.g. old
  `x: -70` with `xy: [0.6, 0]` gives `x: -42`; use a negative factor to reverse a drift toward the subject's new side).
- `place` for an overlay = where that subject is in the new art. `tools/place.py` gives it from two feature points.
- After any edit: rerun `to_wide.py <sid>` (and `wide_dump.mjs` + `wide_todo.py` to refresh the TODO).

## Pointing a scene at real art (per-scene builder)

0. All values below go into YOUR `panel-map.d/<builder>.json` only (see the parallel rules).
1. Set each panel's `src` (art lands in `copy/new/w/`; pilot `s1b-two`, `s1a-twirl` in `copy/new/pilot/`).
2. Measure its `place` (two feature points per subject with `tools/place.py`), set `measured: true`.
3. Fill `todo/<sid>.md` top to bottom: every kb origin (and drift factors), every overlay place, every px glow.
4. Remake the art-derived assets the TODO lists: mouth sprites (crops of the OLD faces), cut-out layers
   (`*-front`, `*-box`, `hk-open-hand`, `hk-spill`, `hk-floor`, `s6a-thumb-front`), screen masks (`*-scr.png`) and
   their `matrix3d` quads, mapped through `src`.
5. Render and check (reel-qa); compare mouths frame by frame.

## Proof on s1 (placeholder art)

`render/s1-wide-placeholder.mp4` (1920x1080, 19.2 s) vs posted 13.90 s + 19.17 s, `render/s1-compare.png`
(every 0.5 s, old | new centre column scaled back): all 39 pairs match, mean abs diff 3.6/255 (resampling only),
no spikes. Per-frame PSNR check (all 576 frames): aligned MSE stays at or below 64 everywhere. A one-frame
shift of the posted video gives 600-3200 at every cut and mouth change, so cuts and mouth swaps are frame-exact
(mouth regions of all three talking shots checked). The last frame (19.17 s) is the posted next scene: a boundary, not
an error.

## check results (placeholder s1 + other scenes on their OLD vertical art, unmapped)

`hyperframes check` passes on hook-c, s1, s3, b-s5, s6 and s8 (infos only: Ken Burns overflow, as before). Two fail on
layout/contrast heuristics INSIDE phone/game screen overlays: s4 (6 contrast warnings on the lock-screen card text)
and b-s7 (4 text-overlap errors in the game HUD "SQUAD 1 LEFT" and the voice-note card "Neha"). That screen content is
unchanged; at the 0.5625 placement it is smaller and sits on cover-cropped vertical art. Both screens are on the
rebuild list below; recheck once they sit on the new art. No JS errors in any converted scene (wide_dump).

## Needs a hand (from the conversion; full lists in `todo/<sid>.md` section 6)

- **Screens** (b-s5, b-s7, s8 guilt, s4 ots, s6 th): phone/game screens are perspective quads + masks fitted to the old
  art. On recomposed art they must be refitted (a wrapper placement only works if the screen keeps its shape).
- **hook-c** shot g is the first frame of the old b-s5 (colour pre-corrected): it must become frame 0 of the new 16:9
  b-s5. The rewind icon `mark` should move to the 16:9 top-left; `scanbox` is already stretched to the full frame.
- **s8 end card**: stage-level text defaults to the centre column at 0.5625 scale (80 px title -> 45 px): needs a
  16:9 layout decision.
- **Full-frame phone shots** (s4 fs, s6 fs): phone and hand default to the centre column on the blurred backdrop;
  fine as is, but s6 `fsoff` must take the same place as `fskb.o0`.
- **Look checks**: angled light gradients now span 16:9 (s4 `#dusk`, s6 `swblue`, `swmoon`).
- **Panels with no art job in `new/jobs-w1.json` or `jobs-w2.json`**: the cut-out layers `hk-open-hand`, `hk-spill`,
  `s4i-look-box`, `s4i-ots-box`, `s4i-ots-front`, `s6a-thumb-front` (cut them from the new full panels), and
  `b-frame0-comp` (a frame of the new b-s5 render, see hook-c).
