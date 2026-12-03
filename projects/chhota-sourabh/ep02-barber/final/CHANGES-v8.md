# Ep 02 final v8: hair treatment B on every face (builder notes, 2026-11-28)

The job: put hair look B from the hair test on every face of the v7 cut and keep everything else of v7 the same.
B is the fine two-tone coat (`hairtest/CHECK.md`: 7 of 7 blind reads said "hair clippings"). Cue sheet: `v8-cues.md`.

| File | What |
|---|---|
| `out/preview-sarjo-v8.mp4` | PRIVATE: v8 picture, v7's song + scissors/brush mix (audio bit-identical to v7) |
| `out/final-v8-nomusic-clean.mp4` | Edits base: v8 picture, v7's clean mix (audio bit-identical to v7) |
| `out/final-v8-nomusic.mp4`, `out/final-v8-sheet.jpg` | Silent picture; every 9th frame with frame number and time |
| `v8/look/phone-360-strip.jpg` | One frame per face state, each frame 360 px wide (the phone check) |
| `v8/look/blind2-f*.txt`, `blind-f*-360.png` | Blind Codex answers and the frames they were given |

## Method (the same for every face)
1. **Lift B as a layer** (`v8/layer/lift_b.py`). B is a Codex in-place edit of the clean brush-insert face, so it lines up
   with it almost exactly (ECC shift under 0.1 px). Inside the clean face's skin (line art, eyes, brows and nostrils left
   out), hair = wherever B is darker than the clean skin. Opacity comes from how much darker it is; colour is solved
   from the mix. Output: `layer.png` (BGRA, B's 1254 px grid) and `layer.json`, which maps that grid to the opening
   plate's space through the inverse of S1-03r1's plate-to-face transform. Putting the layer back on the clean face
   reproduces B (`check-recomp.png`).
2. **`v8/hair.py`**: the same API as `v6/hair.py`, so every v6/v7 face script runs unchanged with it on the path.
   `draw()` now warps B's coat through each face's own landmark transform. The coat is masked to that face's skin in
   that frame, so open mouths, eyes, the brimming waterline, brows, outlines and head hair stay clear. Small wide faces
   (v6 `level` 0.6) get the coat at 84 % opacity. The falling hairs and the nose tuft stay vector strokes (`render`,
   unchanged).
3. **Opening build-up** (`v8/open/build_open_v8.py` = v7's script plus one step). Hairs still fall from the blades as
   v7's strokes (same times, same 9 to 12 frames in the air). When a hair lands it turns into its own share of B's coat
   (each pixel of the face belongs to its nearest landing spot, 3-frame fade), so the face builds up by snip and lands
   exactly on B's coat at frame 104. Frames 0 to 22 are pixel-identical to v7 (clean face). The 3 hairs on the face at
   frame 0 give way to the coat with the second snip.
4. **Later faces**: `v8/end/faces8.py` (the 8 face files, from v6's clean edits), `v8/end/build_end8.py` (brush insert,
   wide, close, pickup and the ending), `v8/B/build_B8.py` (forearm shot, v6's drawings). Each is a copy of its v6
   script with paths pointed at v8. v6 and v7 files are untouched.
5. **Join** (`build_v8.py`): same segments and frame counts. It asserts the timing equals `timing-v7.json`. The forearm
   reframe is the same as v6. The v7 mix WAVs are muxed exactly as v7 did.

## One change beyond the coat: the nose tuft is now a lock
The first v8 blind read of the last shot said "tiny hair clippings, with a **small black spider on his nose**". In v6
the tuft was 6 longer hairs fanned across about 114 degrees and crossing at one point. `v8/hair.py load()` redraws them
as a small curved lock: same centre, same order, side by side, one shared bend, 85 % length. Its motion (lands, pff,
hops, lands back, in the opening and the last shot) is unchanged. After the change no read mentions a spider (below).

## Checks
- **Timing, song, sounds**: 463 frames, 15.43 s, P 201. The timing dict equals v7's. Decoded audio of both outputs is
  bit-identical to v7 (md5). Hard cuts at 105, 129, 177, 201, 249, 329, 359, 379, 403, the same as v7. No black frames.
- **Picture vs v7**: 416 frames changed, all inside face boxes. The 47 unchanged frames are 0 to 22 (clean face before
  the first landing) and 105 to 128 (the brush insert, no face).
- **Phone size** (`v8/look/phone-360-strip.jpg`, every face state): close faces (opening, forearm shot, last shot) read
  as fine clippings. Eyes, open mouths (pff, shock, smile) and the waterline are clear. The small wide faces (150, 210,
  395) show the coat as a light texture: visible, never a dark mass. Full-size crops checked on frames 62, 300 and 445.
- **Blind Codex** (fresh session, the 360 px frame alone, "What is on his face? One line."):
  - f80 (opening, tuft landed): "His face is covered in tiny clippings of cut hair."
  - f104 (opening, full coat): "His face is covered in tiny hair clippings from the haircut."
  - f290 (forearm shot, shock): "There are tiny hair clippings scattered across the boy's face."
  - f445 (last shot): "His face is covered with small hair clippings." (before the tuft fix: "... with a small black spider on his nose")

## Known
- Not heard by ear (the audio is v7's, byte for byte). No full blind QA of the reel was run (that is for the orchestrator).
- The coat is the same pattern on every face, warped to each. Faces that cut to each other show the same hair in the
  same places, which is the intended continuity. Because it is one pattern, it does not grow with the later snips.
- On turned heads (FD-up) the coat follows the face transform, and a little reaches the jaw and neck skin.
- The lock is thicker in the last shot (v6's `TUFT_W` 1.7, kept so the hop reads at phone size). At full size it can
  look like an eyelash. All blind reads say hair.

## Rebuild (from `ep02-barber/`)
```
uv run --with opencv-python-headless --with numpy --with scipy python final/v8/layer/lift_b.py
uv run --with opencv-python-headless --with numpy --with scipy python final/v8/end/faces8.py
uv run --with opencv-python-headless --with numpy --with scipy --with pillow python final/v8/end/build_end8.py
cd final/v8/B && uv run --with opencv-python-headless --with numpy --with scipy --with pillow python build_B8.py && cd ../../..
cd final/v8/open && uv run --with opencv-python-headless --with numpy --with scipy python build_open_v8.py && cd ../../..
../../../.venv-parler/bin/python final/build_v8.py
```
No new Codex images (the layer comes from B). Codex weekly limit: 27 %.
