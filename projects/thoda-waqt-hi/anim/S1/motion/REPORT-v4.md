# Scene 1 motion v4 (2026-11-16)

v4 is v3 plus two patches. `build_motion_v4.py` imports v3, adds the shot 4 lip sync, then imports
`anim/S1/cryface/build_cryface.py`. Rain, wind and push are v3 everywhere else.

1. **Shot 4 (6.35 to 9.70) uses one plate, S1-03c.** S1-03d and the c to d blend at 8.70 are gone. Sourabh saw the jaw
   and head move up and the two pictures mix; this also removes the double nose. The push is v3's.
   - His line "Tumne kaha tha... kabhi chhodkar nahi jaogi" is lip-synced with four drawn mouths: closed, slightly
     parted, small "aa", small "o". They come from one Codex chat off the face crop (`anim/S1/lipsync/c/`, grid
     `board/work/S1-03c-mouths.png`).
   - The mouths are pasted on the plate before the drips and the camera. The chart is `lipsync/states.json`
     (`make_states.py`): lipflap on the line as placed in the final voice stem, so the 0.9 s stretched pause after
     "tha" is closed. Open shapes follow the vowel ("Tumne", "jaogi" = o), are never open more than 4 frames, and each
     hold is at least 2 frames.
2. **Shots 14 and 15 come from the cry-face patch, unchanged** (`cryface/build_cryface.py`).
   - Shot 14 runs 29.0 to the 30.98 join. The grip goes from ga to gb at 30.55 to 30.85.
   - A 0.26 s soft join (30.85 to 31.11) leads into S1-08c4q, which has the held-in cry states and one painted tear.
   - The creep lands on v3's zoom at the cut.
3. **Outputs.**
   - `anim/S1/S1-motion-v4.mp4`: 24 fps, 952 frames, 39.67 s, final audio `S1-FINAL-snehithane.wav`.
   - `S1-motion-v4-30fps.mp4`: 1190 frames.
   - Both are at the top of `watch.html`. The lip-sync test entry is removed from the page.

## Checks

- **No frozen stretch over 1 s** (freezedetect n=0.003, d=1) and no black, in both the 24 fps and 30 fps files.
- **Shot 14/15 join, every frame from 30.6 to 31.45** (`work/v4/join14-15.png`): the grip settles by 30.84, then a
  6-frame dissolve into his bowed head. No pop and no double head after 31.12.
- **Each patch matches its own checked test** (mean difference about 1.2 to 1.5, which is encoding noise):
  - shot 4 matches `lipsync/S1-shot4-lipsync-test.mp4`;
  - 28.5 to 39.67 matches `cryface/S1-end-cry-test.mp4`.
- **The 30 fps copy matches the 24 fps file at shared times** (mean difference about 2): the mouth and cry charts run
  on the 24 fps clock in both files.
- **Note:** the old `S1-motion-v3.mp4` was rendered at 21:43, and `build_motion_v3.py` was edited after it (21:47).
  That is why v4 differs slightly from that file in shots 6 and 11 to 13 (leaves and rain). Stills from the current
  v3 code and from v4 are pixel-identical at 12.0, 22.0 and 26.0, so v4 adds nothing there.

## Round 3 (2026-11-16): Sourabh's ending note and QA-v4.md issues 1 to 5

Both files were re-rendered under the same names, and v4 stays at the top of `watch.html`. Every fixed spot was checked
frame by frame in both the 24 and 30 fps files: `check_v4.py` -> `work/v4/check-24/` and `check-30/`. Both files still
have no frozen stretch over 1 s.

1. **Ending face (his note, QA issue 2).** Shot 15 holds one face, `press`, for the whole shot (`cryface/build_cryface.py`
   `_chart`, `cryface/states.json`).
   - Press means lips closed, the same as S2-10, the Scene 2 match frame. The plate's own face has its teeth clenched,
     so it is not used.
   - There is ONE mouth open and close, on the catch: the `catch` drawing from 33.54 to 33.71 (5 frames, one frame
     before the sound), then press again until the end.
   - Press and catch differ only at the lips. There is no quiver, exhale or clench anywhere in shot 15.
2. **The tear seen landing on his hand (issue 1).**
   - The amber bead drawn on S1-08ga/gb is wiped: a diffusion fill plus skin grain taken from just up the wrist.
   - An amber drop with a short motion blur falls in from the top of frame from 30.20 to 30.37 (3 to 4 frames) and
     lands on the bead's spot at 30.37, on the drop sound.
   - It is a flat splash for one frame and half spread the next. From 30.46 the drawn bead holds through the grip and
     the dissolve.
3. **The 6.35 dissolve (issue 3)** is now 2 frames on the eye registration (`vA.XDS` in `build_motion_v4.py`). It was 8.
   One mostly-S1-02a frame still shows a faint second jaw. A hard cut would remove even that.
4. **The grip (issue 4)** is a hard swap from ga to gb at 30.75, with no ghost fingers.
5. **Tear 1 (issue 5)** is 1.4x the size with a larger highlight. Path and speed are unchanged.

## Round 4 (2026-11-16): shot 9, the water settles LIGHTLY after her splash

Sourabh's two notes on this shot: first "after the splash it looks static", then on the first redraw "too much". That
first try (jc, jd, je) broke his reflection apart, and it is deleted. Both files were re-rendered under the same names,
and v4 stays at the top of `watch.html`. Neither file has a frozen stretch over 1 s.

- **Two light drawn frames after S1-05jb.** Each is a Codex image edit of jb in its own fresh chat
  (`anim/S1/settle/jobs-settle2.json`, originals in `board/work/S1-05jc2|jd2.png`):
  - jc2: the splash drops are settling (fewer, smaller), the rings only a little wider, and his reflection is the same
    as in jb;
  - jd2: the drops are gone, there are two or three faint rings, and his reflection is clear with a slight wobble.
- **Neither over-broke the reflection, so no redo was needed.** Checked at full size against jb: same boot, leg,
  skirt, gate and leaves, and no new objects (`anim/S1/settle/side-by-side2.png`).
- **Only the water comes from the drawings.** Above row 190 the frames use jb's own pixels, blended over 30 rows
  (`anim/S1/settle/S1-05jc2.png`, `S1-05jd2.png`).
- **Timing (`build_motion_v4.py`, `SHOT9`).** jb is fully in at 19.50 and holds 4 frames. jc2 comes in with a 2-frame
  soft join at 19.67 (fully in at 19.75) and holds 4 frames. jd2 comes in with a 2-frame join at 19.92 (fully in at
  20.00) and carries the shot through the 20.00 to 20.30 dissolve. The push continues, and the code rain and rings
  stay on top.
- **Checked every frame from 19.0 to 20.3 in both files** (`work/v4/check-24/6-shot9-settle.png`, `6b-shot9-boot.png`,
  `check-30/`).
