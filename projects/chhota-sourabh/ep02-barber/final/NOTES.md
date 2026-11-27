# Ep 02 final v1 (no music), 2026-11-28

**Output:** `out/final-v1-nomusic.mp4` (1080x1920, 30 fps, 14.47 s, -21 LUFS room + foley, no music), sheet
`out/final-v1-sheet.jpg`, timing `timing.json` (every shot, every SFX, `music_in` = frame 187 = 6.233 s, the first
brush stroke landing on the barber's arm). Loops: the last frame (S1-08r2) hard-cuts to S1-01a.
Rebuild: `regfaces.py` (uv + opencv) -> `build.py` -> `mix.py` (.venv-parler python) -> ffmpeg (betrayal-test command,
`render/f%04d.png` + `out/mix-nomusic.wav`).

| s | shot |
|---|---|
| 0.00-3.50 | S1-01a tuft falls / 01b cross-eyed at the nose bunch / 01c blow / 01d lips sealed / 01e eyes slide; hard cuts, one push 1.10 -> 1.30 across them |
| 3.50-4.30 | S1-02 the brush, push |
| 4.30-11.60 | betrayal test v2 frames unchanged (pickup, 3 strokes, set-down on the frame-0 spot, look up, look back) |
| 11.60-12.93 | S1-08r1 eyes filled with water, push |
| 12.93-14.47 | S1-08r2 hurt look at the barber, push; the barber snips on |

**Face hair:** all 7 boy frames redone to the test's clustered master (`../betrayal-test/v2/draw2/H-FA-happy.png`):
1:1 face crops (`crops.json`) -> Codex in-place edits with the master as image 2 (`jobs-hair.json`) -> registered back
(scale 0.80-0.82, 640-1190 inliers) with a feathered ellipse. 01d's sealed lips were drawn with a fan of lines above
the lip that read as a moustache: one more edit (`jobs-01d.json`) made them a pressed line. 8 Codex images (quota 24%).
Edited frames in `frames/`; `board/frames/` untouched. No seams at full size.

**Sound:** room + fan beds (loop-crossfaded), snips on 01a/01b/01d/01e, the blow on 01c, then the test's pickup, 3
strokes + hair ticks, set-down + bounce at their contact frames, one soft snip in 08r2. Same sources and levels as
`../betrayal-test/mix2.py` and `../step1/mix.py` (CC0, `../step1/SOUNDS.md`).

**Blind check** (Codex, sheet, no context):
> A little boy squirms and makes worried faces as a stern-looking barber trims his messy hair. He spots a fluffy brush
> and looks excited, but watches in shock as the barber uses it to dust his own arm. The barber puts the now
> hair-covered brush back, and the disappointed boy looks up at him before the haircut resumes.
> The main ambiguity is the boy's expectation: was he hoping the brush was for him? The brush's resemblance to an ice
> cream also briefly suggests a different joke.

**Open:** "the brush was for his face" is implied, not shown (the face hair irritation sets it up; a viewer who knows
barber shops gets it). The brush reads a bit like an ice cream at sheet size. Kada: on the hand that holds his head
(01a-e) and the hand at his ear (08r1/r2), same hand as the test's left wrist. S1-01a/b/c/e and 08 keep the board's
amber/brown eye pair (in the board frames themselves).

# v2 (2026-11-28): the irritation opening rebuilt as motion (`IRRITATION-BRIEF.md`)

**Output:** `out/final-v2-nomusic.mp4`, `out/final-v2-music.mp4` (16.83 s; opening 5.87 s instead of 3.5 s, the rest is
v1 frame for frame), sheet `out/final-v2-sheet.jpg`, checks `CHECK.md`. `music_in` = frame 258 = 8.600 s.
Rebuild: `open/reg.py`, `open/build_open.py` (uv + opencv + scipy) -> `build.py` -> `mix.py` (.venv-parler) ->
ffmpeg (same command) -> `mix_music.py` (.venv-voice).

**His notes:** expression too big, transitions not smooth, wanted the hair falling and building. So: one locked plate
(board S1-01a), one push 1.10 -> 1.30, nothing cuts until the brush insert.

| frame (30 fps) | what |
|---|---|
| 0 | clean neutral face, two lone strands |
| 8, 42, 77, 112 | the blades close (half, open, half, closed drawings; snip sound); cut hair drops from the blades |
| 25, 42 | first hairs on the forehead and cheek: two small blinks with a nose twitch |
| 74 to 82 | more on the cheek and chin: lips press (8 frame dissolve), a blink at 81 |
| 106 | hair beside the nose under his eye and between the eyes: a blink that opens into a slight squint |
| 135, 141 to 157 | one hair lands across his upper lip; tiny "o" puff, the hair lifts off and drops to the cape |
| 158 | a blink that opens with his eyes on the brush; hold to 175, cut to S1-02 |

**Method (hand-action + features-only):** 10 Codex images (quota still 24%). `N-clean` (neutral face, hair removed,
edit of the S1-01a face crop) -> `N-full` (the test master's clusters drawn onto it) + face edits of `N-clean`
(`F-half`, `F-blink2`, `F-squint`, `F-puff`, `F-side`) + scissors `SC-half`, `SC-open` (edits of the plate crop). All
registered to the plate within 0.2 px. Layers: plate + clean face -> eyes/brows, nose, mouth mattes (only where an
edit differs) -> hair matte (N-full darker than N-clean on skin) split into 28 cells, each cell revealed when its
falling lock lands -> scissors mattes. Falling locks are code-drawn in output space (2 to 4 near-parallel hairs,
drift, turn, settle on the cell's own direction); 11 more miss the face and stay on the cape.

**Calls I made:** the brief asks for a hair on his upper lip AND a final map equal to the betrayal shots (nothing on
the lip), so the puff blows it off. Eyes keep the character's amber / brown pair. The first blink drawing came out as
a happy arc; redrawn as a low lash line (`F-blink2`), the arc one deleted.

**Open:** v1's S1-01a..e frames, crops and `draw/H-S1-01*` are no longer used by `build.py` (not deleted yet). The
reel loops from the hurt look back to a clean face.

# v3 (2026-11-28): a held look at the brush before the pickup (`../FINAL-V3-BRIEF.md`)

**Output:** `out/final-v3-nomusic.mp4` (1080x1920, 30 fps, 19.23 s, -21.7 LUFS, peak -1.1 dBFS), sheet
`out/final-v3-sheet.jpg`, joins `look/v3-joins.jpg`. No music mix (waiting for his song pick). `music_in` = frame 330 =
11.000 s (was 258). Everything after 6.667 s moved +72 frames (2.4 s); `timing.json` rebuilt by `build.py`.
Rebuild: `regfaces_v3.py` (uv + opencv) -> `build.py` -> `mix.py` (.venv-parler) -> ffmpeg (same command).

| s | shot |
|---|---|
| 6.667-8.267 | NEW `frames/S1-03Wr1.png`: wide from the counter, brush big centre-front, he stares down at it, the barber cuts on; 8 frame dissolve in from the S1-02 insert; slow push 1.03 -> 1.17 toward the brush and his face; two soft snips |
| 8.267-9.067 | NEW `frames/S1-03r1.png`: close "from the brush", eyes on it, scissors at the top; 5 frame soft dissolve in; push 1.04 -> 1.11; one soft snip. It also hides the barber's move from behind the chair to the counter before the pickup wide (no wide-to-wide jump) |
| 9.067- | betrayal, 08r1, 08r2 as v2 |

**Art (4 Codex images, quota 25%):** 1:1 face crops (`crops-v3.json`) -> hair edit to the clustered master
(H-FA-happy as image 2, `jobs-v3.json`) -> same chat, edit_last: quiet hope (level relaxed brows, eye sparkle, faint
blush, no smile, lip clean; `jobs-v3-hope.json`) -> registered back with a feathered ellipse (scale 0.82, 350 and 533
inliers). Changes stay inside the face box (diff checked), no seams at full size. `board/frames/` untouched.

**Blind check (Codex, no context):** single stills: "looking down at the big shaving brush ... quiet, slightly uneasy"
(wide), "wide-eyed, slightly nervous" (close). In sequence (`look/v3-beat.jpg`: irritation end, insert, wide, close,
pickup): "the boy watches the brush with curiosity and anticipation, seeming eager for the barber to use it to dust off
the itchy hair clippings." The hope reads in context; alone the face is closer to uneasy (the first hair-only edit read
"slightly worried"; one hope edit moved it a little).

# v4 (2026-11-28): much more cut hair on his face (`../MORE-HAIR-BRIEF.md`)

**Output:** `out/final-v4-nomusic.mp4` (1080x1920, 30 fps, 19.23 s, -21.7 LUFS, peak -1.2 dBFS), sheet
`out/final-v4-sheet.jpg`. Same shots, same timing as v3 (`music_in` 330); only the hair-landing ticks in the opening
moved with the new landings (snips, puff, pickup, strokes, set-down unchanged). Checks: `CHECK.md` (v4 section).
Rebuild (from `ep02-barber/`): `final/v4/regfaces4.py` (uv + opencv + scipy) -> `HAIR=v4 betrayal-test/build2.py`
(.venv-parler) -> `HAIR=v4 final/open/build_open.py` (uv) -> `HAIR=v4 final/build.py` -> `final/mix.py` -> ffmpeg (same
command, `out/final-v4-nomusic.mp4`). Without `HAIR=v4` every script still builds v3.

**Master:** `v4/draw/M-dense-c.png` (= `open/draw/N-dense.png`), an in-place edit of the opening's N-full face: about
2.5x the hair (14,789 hair px on the opening plate vs 6,126), as clusters with bare skin between: big clump on the
picture-left cheek, a new clump of the same size on the picture-right cheek, forehead cluster under the fringe plus a
small one on the left, bunches on both sides of the nose, chin cluster (chin only), strands across the picture-right
brow and in its upper lashes, loose strays; nothing on the upper lip. First two tries (whole face furry, beard on the
jaw) and a third (goatee spot) deleted. 15 Codex images in all, quota still 25%.

**Every face from the brush insert on** (03W wide, 03 close, FA, FA-happy, FA-sad, FB-happy, FB-stun, FC-down, FD-up,
08r1, 08r2): in-place edits of the current hair crops with the master as image 2 (`v4/jobs-faces.json`), then pasted
hair only: registered to the current crop (0.34-0.56 px), the edit's pixels taken only where they are darker than
the current face, inside the face ellipse, never on the current head hair (large dark areas protected), skin tone
matched. So eyes, mouths, blush, tears and the fringe stay the current pixels. A whole-ellipse paste (v1-v3 method)
changed FA's head-hair outline and left a ghost; dropped. Betrayal face mattes also take the added-hair alpha (thin
strands the diff matte would open away).

**Opening:** the build-up ends at the dense map (69 cells, 4 snips kept). Each clump grows over the snips (cells
nearest a clump's centre land first): snip 1 forehead + left cheek start (2,848 px), snip 2 most clumps (8,484),
snip 3 the eye/nose bunch before the squint (10,968), snip 4 a big wave on both cheeks, chin, left nose (14,789).
Locks fall in a cascade (up to 10 frames after a snip). Cape: 34 locks land and stay (was 11). Hair is on skin only:
pieces of the master's eye whites sat over the moving irises in the glance, so the lash strands are not in the
opening (they are in every later face).
