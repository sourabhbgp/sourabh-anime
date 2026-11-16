# Scene 2 blinks: patch for the S2 builder

Scene 2 ONLY (Sourabh 2026-11-17: Scene 1 stays v10, final). Plan and reasons: `../PLAN-v2.md` (v11: 3 places; `../PLAN.md` = the old 10, "too many").

## Merge into the next S2 build (v11 = v10 + blinks)

In `anim/S2/build_slideshow_v11.py` (a copy of v10), after the shot list and before `main()`:

```python
sys.path.insert(0, str(PROJ / "anim/blinks/S2"))
import s2_blinks
s2_blinks.install(globals())     # wraps variant() and plate(); only the eyes change
```

Nothing else changes: the timing json, joins and swaps are the same (blinks are not counted as changes). It works at
24 and 30 fps (it uses the builder's `f24()`), on top of Mom's mouths, the window layer and the sobs drawings.
If the cut moves again, edit `EVENTS` in `s2_blinks.py` (plate name as the builder uses it, who, first 24 fps frame,
pattern); keep each blink 0.5 s clear of a swap or join on that plate and off her spoken line (5.70 to 7.51).

## Files

| File | What |
|---|---|
| `s2_blinks.py` | the patch: `EVENTS` (v2: the slow blink 11.25 + lids shut across the soft cuts 16.70 and 20.17), `install(globals())` |
| `<plate>-<who>-<half or closed>.png` | RGBA lid patches at the face crop size; alpha = feathered eye mask |
| `boxes.json` | face crop per plate and person, `[x, y, size]` in plate px (S2-12a, 13a, 14a x2, 16a x2, 16c) |
| `crops/`, `raw/`, `jobs-blink-s2.json` | the face crops, the Codex lid edits, the jobs (fresh chat per edit, 1:1) |
| `align_s2.py`, `fits.json` | fit of each edit to its crop (all scale 1.000, shift 0) and the eye boxes found |
| `check_strips.py` | renders every blink frame by frame on the v10 builder, with and without the patch |
| `work/strip-<fps>-*.jpg`, `work/check24.log`, `work/check30.log` | the checks |

S2-12ab (shots 3 and 5) is the canvas of S2-12b with S2-12a pasted over the eyes, so the lids are drawn on S2-12a and
the canvas is rebuilt for a blink frame (the builder's own numbers).
