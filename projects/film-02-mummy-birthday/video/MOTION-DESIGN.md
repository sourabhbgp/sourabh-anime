# Film 02 motion design plan: fluid and alive, without decorating the feeling

Independent motion designer, 2026-11-14. Read only: whystorio code, our rough-v1, the director plan, the three
block builders. Nothing was built. Every choice below is a proposal for Sourabh.

## 0. Four things to know before reading

1. **The brief's engine is not what built rough-v1.** `video/lib/engine.py` + `comp.tpl.html` (HyperFrames) were not
   used. NOTES-A, B and C say all 72 cuts were drawn by three separate numpy + PIL scripts piped to ffmpeg:
   `video/cuts/H1/build_A.py`, `video/cuts/_B/render_b.py` + `cuts_b.py`, `video/cuts/S6-01/build_C.py`. Each has its
   own camera (`camera`, `shoot`, `view`) and its own kit (steam, dust, glow), on 1672x941 drawings resampled once to
   1920x1080. So every recipe here is written as a **whole-layer numpy operation** (screen, multiply, blur, composite
   through a matte), a pure function of the frame number, and the first build job is **one shared module** the three
   scripts import. The same recipes map 1:1 to divs if a cut is ever built in `engine.py`.
2. **Planned against `audio/timeline.json` v5 (189.67 s, 77 cuts), not the rough.** v5 landed while this was
   written: the QA trims are in, S2-03 and S5-15 are dropped, S3-02 is split into S3-02, S3-02b and S3-02c, and
   S2-06 to S2-10 (not in rough-v1) are in. Still open from `render/QA-rough1.md`: the redraws, the replaced S4-01
   and the rebuilt S6-04. All timings below are **seconds from the cut start (t=)**, taken from v5, and each is
   tied to a `sound_events` or line time. Where a t= is paired with a named sound or word, **the sound wins** if
   the audio is conformed again. Motion work starts only after the fix round's drawings land (mattes are made per
   drawing).
3. **Parallax: the brief and Sourabh's own pilot note collide, and the note wins.** The brief asks for 2 to 4 depth
   planes cut from the plate. On 2026-11-13 (S1-06 pilot) Sourabh rejected a background sliding behind a wide: "looks
   like house is moving forward". So: **two planes only, and only where the director's row already names a soft
   foreground object** between lens and subject (his feet, a shoulder, the helmet, a door frame). Every wide without
   one stays a single flat plate with a slow move. I checked every candidate against the current drawings
   (3.2): **5 cuts get a plane** (plus our own arch layer in S5-01); the other 71 stay flat.
4. **Restraint is part of the plan.** rough-v1 was judged 5/10: "you are doing too much", "sometimes very lengthy".
   Motion design cannot fix length or faces; the QA trims and redraws come first. Here every row names the feeling it
   serves, the peaks (S1-08, S4-04, S5-10, S6-06, S6-07, S7-09, S7-12) get **nothing added**, and the cuts that
   ANIMATION-PASS already animates get no second layer of motion on top. The biggest gains are moves the director
   wrote and the builders skipped: NOTES-B says S4-03 has "no rack focus (one plate)" and S4-05 has no sliding
   window-bar shadows.

Where I push back on the brief: bokeh, rain on glass and light leaks "at many places" are not used at many places
(recipes are given, most are marked "not used in film 02"); heat shimmer as a displacement would be a warp of part of
a still, so it is replaced by an overlay; a "breath" by scaling a cut-out figure is not done (wave 2: cutout reads as
paper), breath stays a drawn KEY.

---

## 1. What whystorio does (20 techniques, each with where it lives)

Paths are under `~/Desktop/whystorio/pipeline/remotion/src/` unless they start with `videos/` or `research/`.
whystorio renders at 30 fps; we are at 24 (their 18 frames = 0.6 s = our 14).

| # | Technique | Where |
|---|---|---|
| 1 | Every still sits under a keyframed camera in image space; zoom is interpolated geometrically (even push), the focus is clamped so the plate edge never shows | `scenes/ParallaxStill.tsx:22-36`; `scenes/kodak/p2/k2kit.tsx:52` (`camAt`), `:78` (`Plate`); `scenes/southsea/shared/kit.tsx:23` (`plateCam`); `scenes/kodak/p4/kit.tsx:37` (`keys`), `:70` |
| 2 | One slow editorial ease for everything, one fast ease-out for arrivals | `lib/motion.ts:4-9` (`bezier(0.45, 0, 0.2, 1)`, `bezier(0.16, 1, 0.3, 1)`, `prog`) |
| 3 | Depth parallax: nearer layers drift further against the camera and scale a touch more | `scenes/ParallaxStill.tsx:45-49` (`depth * 0.22` drift, `1 + depth * 0.04 * t` scale) |
| 4 | A foreground plane from ONE still: the same plate masked by a soft gradient, scaled a little more about the focus | `scenes/ParallaxStill.tsx:81-88` (`split`) |
| 5 | Overlays live in plate space and ride the camera (lights, rings, a TV picture), so nothing swims | `scenes/kodak/p2/k2kit.tsx:78-92` (children in plate px); `scenes/southsea/shared/kit.tsx:31-48` |
| 6 | Light pools: soft radial lights that brighten (screen) or darken (multiply), keyed to a spoken word | `scenes/kodak/p2/k2kit.tsx:95-110` (`Light`); used `scenes/kodak/p2/K2Open.tsx:69-70` (lamp comes on), `scenes/kodak/p2/K2Digital.tsx:199-201` (TV pulse, room darkens) |
| 7 | Screen flicker: a light whose strength steps or oscillates fast | `scenes/kodak/p2/K2Managers.tsx:118` (`0.35 + 0.15 * sin(T * 40)`); `scenes/kodak/p3/Plates.tsx:173` (12 steps per second) |
| 8 | A light blade that narrows and goes out (blurred beam on screen blend, a multiply shadow that closes, a vignette that tightens) | `scenes/kodak/p2/K2Close.tsx:141-175` (`K2Drawer`) |
| 9 | Focus pull: the plate blurred, snapping sharp on a word | `scenes/kodak/p2/k2kit.tsx:78` (`blur` prop); `scenes/kodak/p2/K2Close.tsx` `K2Plant` (9 px to 0 in 0.18 s) |
| 10 | Grade as story: drain to grey on a loss, memory in grey warming back to colour | `scenes/kodak/p4/kit.tsx:81-90` (keyed `grey`); `scenes/kodak/p3/Plates.tsx:172-174` (`K3Rochester`); `scenes/kodak/shared/util.tsx:23-36` (`drainColor`, `DrainFilter`) |
| 11 | Atmosphere: drifting fog bands, rising embers, a dust cloud that grows, fills and clears | `scenes/Overlays.tsx:173-202` (fog, embers); `scenes/kodak/p3/Plates.tsx:286-334` (`Dust`) |
| 12 | A shadow that creeps across the frame, or slides in and then becomes the wipe | `scenes/southsea/shared/kit.tsx:148-158` (`InkShadow`); `scenes/p2/P2Plates.tsx:159-178` (`StillShadow`) |
| 13 | Reveals through a mask: ink blots that swell, a top-down press, and "develop" (the darkest parts appear first) | `scenes/ParallaxStill.tsx:11-20`, `:37-40`; `scenes/kodak/shared/Develop.tsx:16-48` |
| 14 | Transitions that cover the whole frame at every moment (ink wipe, paper slide, push, leaf turn, plate pull, seal, iris), each with a fixed length centred on the cut | `transitions/presentations.tsx:17-87`; `scenes/southsea/shared/transitions.tsx:18-106`; `scenes/kodak/shared/ShutterWipe.tsx:59-106`; lengths `edit/plan.ts:6` |
| 15 | One finish over everything: paper grain, vignette, a slowly turning watermark, a tiny stepped registration jitter | `scenes/PaperStage.tsx:15-55`; `lib/motion.ts:11-15` (`jitter`) |
| 16 | Every event lands on a spoken word: animations are anchored to word times, pauses are inserted, music dips are planned | `edit/plan.ts:38-67` (pauses), `:70-95` (word anchors), `:160-165` (music dips); `scenes/kodak/p2/k2kit.tsx:27-41` (`wt`, `wordsFrom`) |
| 17 | Joins are continuous: the next part's frame 0 continues the last frame, and one function of time runs on both sides of a cut | `scenes/southsea/shared/README.md` (CourseLine `P1_END`, `p1EndZoom`; `P3EndPage`); `scenes/PaperStage.tsx:13-16` (`frameOffset`); `scenes/kodak/p3/Plates.tsx:288-289` (the dust keeps clearing across the cut) |
| 18 | Match cuts on a shape (a ring becomes the lens ring; the drawn camera matches the camera in the next plate) | `scenes/kodak/p2/K2Open.tsx:257`, `:355`; `scenes/kodak/p2/K2Close.tsx:1-10` |
| 19 | Object physics for graphics: spring stamps with overshoot, a damped pendulum tag, coins that fall and bounce, a near-object bob, an impact shudder, motion blur above a speed | `scenes/Overlays.tsx:24-48`, `:110-129`, `:267-285`; `scenes/ParallaxStill.tsx:59`; `scenes/kodak/p3/Plates.tsx:234`; `scenes/kodak/shared/TheRoll.tsx:6`, `:90`, `:373-397` |
| 20 | Pacing rule: a visual event every 2 to 3.5 s; one picture can hold 10 to 30 s if events keep landing on it; never fully static for more than about 3 s. And type that writes itself on (pen lines, handwriting, word-by-word quotes, chapter cards that grow from an object) | `research/style-study/STORYTELLING_RULES.md` (Pacing); `scenes/Overlays.tsx:88-172`; `videos/02-kodak/shared_components.md` sections 2 and 9 |

What actually makes it feel fluid is not any single effect. It is four habits: nothing is ever fully still (1, 15,
20); every change happens on a sound (16); light is animated as much as the camera (6, 7, 8, 10); and no cut starts
from zero (17, 18).

---

## 2. What fits an emotional 2D anime film, and what does not

| # | Fits? | Why |
|---|---|---|
| 1 camera in image space | Yes, already ours | All three builders do it (log-space smoothstep). Missing: multi-key moves, moves that never fully stop, and speed carried across a cut |
| 2 one ease | Yes | Take the slow in-out as the film's default. Drop the fast ease-out except for light arriving (a door opening) |
| 3, 4 parallax planes | Yes, tightly limited | Only 2 planes, only with a real soft foreground object (section 0, point 3). A front plane that only GROWS never opens a hole, so most cases need no new art |
| 5 overlays ride the camera | Yes | Already how our steam and glow work. Keep it a rule for every new overlay |
| 6 light pools | Yes, the main tool | "Warm light belongs to Mummy; his light is the blue monitor" (director). Pools let that rule move |
| 7 flicker | Yes, on his screens only | The game's flicker is his distraction. It must be able to STOP: that is the S7 turn |
| 8 light blade narrowing | Yes | A door closing on daylight (S2-04), a door opening (S3-01), the day dying on the table (S4-05) |
| 9 focus pull | Yes, slower | Ours takes 0.6 to 0.75 s, not 0.18 s: a look, not a snap. One per shot at most |
| 10 grade as story | Yes | Colour leaves on "Rakh do wahin"; grey memories in S7; colour returns on the plate |
| 11 atmosphere | Partly | Dust only inside a visible sun shaft, steam only from hot food. No fog, no embers, no dust at night |
| 12 creeping shadow | Yes, as real shadows | Her shadow leaving the door gap; window bars sliding over the table |
| 13 develop reveal | Yes, once | "Darkest parts first" is exactly night falling: S4-05 into S5-01. Ink blots and press reveals: no (print metaphors) |
| 14 full-cover transitions | The principle, not the wipes | No ink, paper, iris or seal wipes: they belong to a documentary. Keep "a transition hides its own seam" (the auto pass in S2-07 hides a pose swap) and "centred on the cut" |
| 15 one finish | Yes | Soft grain and vignette over all 77 cuts make three builders' frames one film. NO registration jitter: it is a camera shake by another name |
| 16 events on sounds | Yes, the biggest habit to copy | Our `timeline.json` already has 85 sound events and 21 line times. Every light and camera event below is tied to one |
| 17 continuous joins | Yes | H7 into S1-01 already is one move. Add: speed and direction carried over every soft cut, ramps (grade, light) that are functions of the film clock |
| 18 match cuts | Yes | The steel dome carries us from her kitchen to his desk (S5-13 to S5-14) and back in S7-11; S8-04 sits on S1-01's exact frame |
| 19 object physics | No | Spring overshoot, pendulums, bounces and bobs read as comic; shudders are camera shake. The only physics we keep is the hook's spoon, which is locked |
| 20 pacing rule | Partly | "Never fully static" yes. "An event every 2 to 3.5 s" no: emotional beats here want FEWER events and long holds (Sourabh, 2026-10-08). Stickers, labels, counters, handwriting: no (no info on screen). Type motion only on the title card |

---

## 3. Our toolkit: buildable recipes

All in one shared module, proposed `video/lib/motion.py`, imported by the three builders. Sizes are in **plate px**
on the 1672x941 drawing unless marked "screen" (1 plate px is about 1.15 screen px at zoom 1.0). `img` is the float
RGB plate before the camera; anything applied before the camera rides the camera for free. Positions written as
"(0.62, 0.40)" are fractions of the plate; the builder measures the real values on the final drawing.

**Rules every recipe keeps:** the drawn plate is never warped, rotated or skewed in part; a matte only selects where
a filter (blur, light, grade) applies, or which WHOLE copy is composited; our own overlay layers (light, shadow
bars, dust) may be moved and scaled freely because they are not part of the drawing; no shake, no jitter; every
value is a pure function of the frame.

### 3.1 Camera (CAM2): moves that never stop and never start from zero

- `cam_keys(f, keys)`: any number of keys `(frame, zoom, cx, cy)`, zoom in log space, ease = cubic bezier
  (0.45, 0, 0.2, 1) between keys (whystorio 1, 2).
- **Residual drift:** after the last key the camera keeps creeping at 0.25 % zoom per second in the same direction.
  No frame of the film is fully frozen, except the two marked dead-still moments (S3-04 after the tap, S7-09).
- **Entry and exit shape:** a shot that enters or leaves on a HARD cut uses a linear start or end (no ease), so it
  hits already moving. A shot joined by a dissolve eases both ends.
- **Carried speed:** across a soft cut the outgoing shot's last-second direction and screen speed (px per second)
  match the incoming shot's first second. Listed per transition in 4.10.
- Size of moves stays the director's: about 1.5 % per second, near-locked on peaks.

### 3.2 Planes (PLX): a foreground plane from one still

Used only where a real soft foreground object exists. Two methods:

- **PLX-G (growing plane, no new art).** Matte = the foreground object, hand painted or cut once, feathered 24 to
  32 px. The front plane is a whole copy of the plate through that matte, blurred 3 to 6 px (it is out of focus
  anyway), scaled from 1.00 up to 1.03 to 1.07 about the frame edge it touches, while the plate does its normal
  move. Because it only grows and is anchored on the edge, it never uncovers what is behind it: no hole, no clean
  plate. Limit: its inner edge may travel at most half the feather (12 to 16 px), else a double edge shows.
  This is whystorio 4 with a matte instead of a gradient.
- **PLX-C (clean plate, one art edit).** When the front plane must slide sideways faster than the room (we pass
  someone's shoulder), it uncovers the room. Then the room behind it is one in-place image edit ("same picture, the
  shoulder removed"), and the front plane slides over it by `(k - 1) x camera travel`, k = 1.6 to 2.2, never more
  than 40 px in a shot.
- **Three tests before any plane** (all must pass, on the final drawing): (1) the object is drawn soft or the
  director row calls it soft foreground; (2) it is cut by a frame edge; (3) it is free of the back plane: not part
  of a body that continues into the room, not resting on or touching anything behind it. A plane that fails (3)
  stretches a leg or slides a hand on a keyboard, which is a part-warp by another name.
- **Audit on the current drawings.** Pass: S1-03 (his head and phone, lower-left corner), S2-06 (mirror and helmet,
  left edge), S3-02 (his head and shoulder, right edge), S3-03 (her shoulder, left edge), S8-02 (his door leaf,
  right edge). Fail, so flat: S1-02 (the feet belong to a body that runs to mid frame), S3-01 (he stands full
  figure on the floor, drawn sharp), S5-03, S7-01 and S5-16 (seated, hands on the keys), S7-05 (the plate rests on
  the desk), S2-09 (no soft object at the bottom edge), S4-03 (her hand and the chair backs sit over the table: it
  gets the rack only). Re-run the tests if a redraw changes the staging.
- Check on every PLX cut: play it at 200 %; the room must not appear to move by itself. If it does, the plane goes.

### 3.3 Rack focus (RACK)

Two zones from one matte (front object, everything else). Precompute each zone at 5 gaussian blur levels (0, 1.5,
3, 5, 7 px) and blend neighbours, so a rack costs nothing per frame. A rack = front 0 to 6 px while the back goes 6
to 0 px (or the reverse), over 14 to 18 frames, slow in-out, started on a look or a sound, one per shot. A static
shallow focus (back held at 2 to 4 px) is allowed on close inserts.

### 3.4 Light pools (POOL) and screen light (SCRL)

- `pool(img, x, y, rx, ry, colour, amt, mode)`: a soft ellipse; screen blend `255 - (255 - img) * (1 - L * amt)` or
  multiply `img * (1 - L * amt)`. One function replaces the three `glow` kits.
- **Lamp breath:** `amt * (1 + 0.03 * sin(2 pi t / 6.4))`. Too slow to notice, enough to be alive.
- **Flame:** a small blue-white pool under the pot, strength stepped on twos, +/- 15 %.
- **Screen light (SCRL):** phone and monitor light on faces, hands and steel. Three behaviours:
  `breathe` (phone, +/- 3 %, 6 s); `flicker` (game: a new random level every 2 frames, +/- 8 %, plus a 4-frame
  flash at every gunfire time read from `sound_events`); `die` (screen off: the pool fades over 6 frames).
- A helper `ev(cut_id, 'gunfire')` returns the frames of matching sound events inside a cut, so light always lands
  on sound.

### 3.5 Door light (WEDGE)

Our own layer in plate space: a bright wedge of daylight on the floor from a door, a blurred polygon (blur 14 px),
warm white, screen 0.18 to 0.30, plus a matching soft multiply (0.06) on the far side so the room reads dimmer once
it is gone. The polygon's far edge is keyed with the door's drawn states: it narrows to nothing as the door shuts,
or sweeps out as it opens (fast ease-out, 14 frames). Optional: her shadow as a soft dark shape inside the wedge,
sliding out before it closes. This is whystorio 8 turned into a door.

### 3.6 Window light (SWEEP) and leaf shade (DAPPLE)

- **SWEEP (S4-05 only):** the window-bar shadow pattern as our own layer: parallel soft bands (blur 10 px, multiply
  0.35), masked to the table top, sliding 150 px (about 9 % of the frame width) and growing 12 % longer while the
  two drawn light states crossfade. The bands are our overlay, so sliding and scaling them is not a part-warp of
  the drawing.
- **DAPPLE:** soft leaf-shade blobs (60 to 120 px, blur 20 px, multiply 0.06 to 0.10) masked to the sun patches
  only, drifting +/- 8 px at 0.15 Hz. A tree outside the window is in the drawings. Test on S1-01 first: if it
  reads as flicker, it is dropped from every cut.

### 3.7 Bloom (BLOOM) and exposure (ADAPT)

- **BLOOM:** pixels brighter than 215, blurred 26 px, added on screen blend at 0.05 to 0.20. Sun through the
  window, silk highlights, the monitor. It is the film's warmth dial: 0.14 in S1, down to 0.05 by S3-05, 0 in S4-05,
  only on screens at night. This is our version of a light leak; no separate leak layer is used.
- **ADAPT:** exposure as a function of time when the eye changes place. Out into the sun: start +0.45 stop with
  bloom 0.30, settle in 14 frames. Into the dark: start at 0.35 brightness (the moonlit window kept brighter by a
  matte), lift to 1.0 over 36 frames.

### 3.8 Atmosphere (DUST, STEAM, HAZE)

- **DUST:** the existing kit, only inside a visible sun shaft, 8 to 14 motes, opacity 0.4. Never at night.
- **STEAM:** the existing kit on hot milk and nowhere else. S7-11 has none on purpose: the food is cold.
- **HAZE:** soft bright bands (30 px high, blur 12 px, screen 0.06) rising 10 px per second over the far road in
  S2-08, and a warm dust band after the auto in S2-07. An overlay, not a displacement.
- **Bokeh, rain on glass:** recipes exist (bokeh: 20 to 40 soft discs on screen blend drifting slowly behind a
  sharp subject; rain: drops as small bright crescents sliding down an overlay with a 2 px blurred copy of the
  plate behind the glass). **Not used in film 02:** the story has no rain and no night exterior with lights.

### 3.9 Fan (FAN)

The sound has a fan in S1-05, S1-08, S3-05, S4-02 and S6-02; the picture must not show still blades under it. From
an angle a fan is not a flat rotation, so the blades are never rotated. Instead a painted-over disc: an ellipse
matching the fan's sweep in perspective, filled with the ceiling colour at 0.8, plus a translucent blade-grey ring
(0.35) and three darker soft streaks whose position runs round the ellipse at 2.2 turns per second (her room at
night: 1.4). Built in code, no art edit. Only in cuts where the fan is in frame and bigger than about 60 px.

### 3.10 Grade (GRADE)

`grade(img, sat, warm, lift)` with values that can ramp on the FILM clock, not the cut clock, so a ramp continues
across cuts (whystorio 17). Memory look: grey 0.85, blacks lifted, vignette 0.40, edges softened 4 px outside a
centre ellipse, bloom 0.15.

### 3.11 Transitions

| Code | What | Length | Used for |
|---|---|---|---|
| CUT | hard cut; entry or exit linear (3.1) | 0 | action, shock, speech |
| XD | plain dissolve, centred on the cut, both shots moving the same way | 8 to 14 f | time passing only, and never between two shots that both show a face large |
| LUMA | the incoming shot's darkest parts arrive first (threshold on darkness, soft edge 0.35) | 20 f | night falling (S4-05 into S5-01) |
| BLEACH | out: exposure up to pale light in 4 to 5 f; in: down from the same pale light in 6 to 7 f. The two pictures never overlap | 10 to 12 f | sun (S2-05 into S2-10), entering memory (S7-05 into S7-06) |
| DARK | the cut hides in a darkness that belongs to the story (a light switch) | story | S6-01 into S6-02 |
| MATCH | same object, same screen position and size on both sides of a hard cut | 0 | the steel dome, the S1-01 and S8-04 frame |
| HIDE | a pose swap done behind something that covers the frame | 3 f | the auto in S2-07 |

XD and LUMA need frames from both cuts at once: each builder renders 12 extra "handle" frames before and after
(trivial, every frame is a function of f), and one assembly script composes them.

### 3.12 Motion-blurred pass (STREAK)

The auto as its own sprite (`S2-AUTO.png` exists), blurred along x once (box blur 90 px), crossing 2600 screen px
in 11 frames. No motion blur is ever applied to a drawn character (focus blur through a matte is RACK, 3.3).

### 3.13 The rewind, the clock, the title

- **Rewind (H6):** built and locked. No change proposed.
- **Clock (S8-01):** the second hand moves 6 degrees in 2 frames on each tick time and holds; no bounce. Lamp
  breath on the wall.
- **Title and end card (ending A):** after S8-04, the picture fades to black over 36 frames, the warm door last
  (its matte fades 12 frames later than the rest). On black: "Mummy ka Birthday" in warm cream, opacity 0 to 1 over
  20 frames while the letter spacing closes from 0.08 em to 0.04 em over 1.6 s; "Part 1" fades in 12 frames later,
  smaller. No bounce, no slide. Hold 2 s, then the YouTube end-screen layout with nothing baked into its slots.

### 3.14 Finish (FIN)

One pass over the assembled film: luminance grain (sigma 2.2 of 255, a new tile every 2 frames from 8 precomputed
tiles), vignette on multiply (0.14 by day, 0.24 at night, 0.40 in memories). No jitter. This is the cheapest thing
on the list and it touches every frame.

---

## 4. Per scene and cut

Columns: what moves already (ANIMATION-PASS and the builders), what motion design adds, the feeling it serves,
effort (E = shared code only, M = one matte to paint, A = one art edit). **TOP n** marks the ten biggest gains.
"Nothing added" is a decision, not a gap. FIN applies to every cut and is not repeated.

### 4.1 Hook (LOCKED: overlays only, inside the posted timing; each needs Sourabh's yes)

Night kitchen (`KITCHEN-N`): no sun dust, no dapple, no bloom.

| Cut | Already | Add | Serves | Effort |
|---|---|---|---|---|
| H1 | push, steam, lip flap, stir KEY | flame POOL under the pot (r 30, 0.10) | a warm working stove before the blow | E |
| H2 | faster push, face state | nothing | her face stopping is the only event | |
| H3a | near-locked, steam | flame POOL (r 90, 0.18); it and the steam are all that move | the stove goes on, her hand has stopped | E |
| H3b | spoon sprite, slow motion | nothing | the fall is the motion | |
| H3c | spoon drifts down | optional: a soft contact shadow under the spoon growing from 0 to 0.25 as it nears the tiles | weight | E |
| H4 | bounces, landed spoon | nothing (no jolt, no pulse) | the clang lands dry | |
| H5 | slow pull, faint steam | nothing | she is left alone in the quiet | |
| H6 | the rewind | nothing | locked | |
| H7 | start of the one move into S1-01 | BLOOM starts at 0.30 (out of H6's white wash) and falls to 0.14 across H7 and the first 1.0 s of S1-01 | the white of the rewind becomes morning sun | E |

### 4.2 S1 morning, the hall

| Cut | Already | Add | Serves | Effort |
|---|---|---|---|---|
| S1-01 | one pull and pan from the calendar, dust (QA: open on a close calendar insert) | BLOOM 0.14; DUST only in the window shaft; DAPPLE on the floor sun patches (test cut for DAPPLE). Flat plate, no planes | a bright living morning we now watch with dread | E, M |
| S1-02 **TOP 8** | drift right 4 %, door KEY, phone glow, dust | No plane (his feet belong to a body that runs to mid frame). RACK through two mattes: until the latch (t=1.7) his face sharp and her door at blur 3; on the latch, 14 f: door to 0, his face to 2.5; his feet stay as soft as drawn. BLOOM pulse on her silk 0.10 to 0.18 to 0.12 over 16 f as the door opens | the camera knows she is coming before he does | E, M x2 |
| S1-03 | rise, twirl GIF, lip flap | PLX-G on his soft head and phone (lower left): scale 1.00 to 1.03 from the corner. BLOOM 0.14 on the silk. Nothing else: the twirl owns the shot | she is the brightest thing in the house | M |
| S1-04 | drift along his body, phone glow, lip flap | SCRL `breathe` on his face (replaces the glow kit). Nothing else | he does not change | E |
| S1-05 | near-locked, smile to odd face | nothing (a blink belongs to FACE) | the smile has to last on screen | |
| S1-06 | drift left 3 %, purse KEY, dust | DUST in the shaft only. Flat plate | she still tries | E |
| S1-07 | push into his ear, game flicker | SCRL `flicker` on his cheek with flashes on the two game hits (t=0.35, t=1.10) | inside his bubble; her voice is outside it | E |
| S1-08 | near-locked, breath KEY | nothing. CAM2: in the last 1.0 s the faint drift bends toward screen left, handing the move to S2-01 | she decides not to ask | E |

### 4.3 S2 the door, the way to the temple and back

| Cut | Already | Add | Serves | Effort |
|---|---|---|---|---|
| S2-01 | pan left across the hall, dust | enters by XD 8 f from S1-08 (her walk is the ellipsis); DAPPLE on the patches the pan crosses; the pan ends in residual drift, not a stop | the camera crosses the room she just crossed | E |
| S2-02 | near-locked, eyes lift | nothing | one more chance, held | |
| S2-04 **TOP 3** | pull 1.08 to 1.00, door KEY (v5: 2.0 s) | WEDGE: daylight from the door gap on the tiles at frame left, screen 0.26; her shadow slides out of it t=0.0 to 0.4; the wedge narrows with the door states and is gone on the click (t=0.5); then a soft multiply 0.06 on the door side over 10 f. The pull runs through and past it. DUST in the window shaft keeps going | she is gone; the bright room and him alone in it | E, M |
| S2-06 **TOP 9** | rack and slow push (director: two layers; v5: 2.0 s) | ADAPT out: +0.45 stop and bloom 0.30 settling in 14 f. RACK: the scooter mirror and helmet (left) sharp and the gate at blur 5; from t=0.4 over 16 f the helmet goes to blur 7 and she comes sharp; no rack back on her glance. PLX-G: helmet plane scale 1.00 to 1.05 from the left edge under the push 1.00 to 1.04. DAPPLE on the wall 0.08 | the ride she wanted; out into the heat alone | E, M |
| S2-07 | her 2 states, auto sprite, camera still | STREAK: the auto crosses in 11 f, centred on the loudest point of the pass sound (about t=0.5); HIDE: her arm state swaps during the 3 f the auto covers her; then HAZE: a warm dust band, screen 0.12 fading over 20 f. Her saree does not flutter | the world does not stop for her either | E |
| S2-08 | slow drift back, walk GIF | HAZE bands over the far road only (replaces the displacement shimmer in the director row); DAPPLE 0.10 where she walks under the tree shade; BLOOM 0.16 | heat and effort | E, M |
| S2-09 | tilt up with her, step GIF | flat plate (no soft object at the bottom edge). The tilt ends at the same upward screen speed S2-05 starts with (about 55 px per second) | the climb | E |
| S2-05 | tilt up to the bell, bell swing KEY | carried tilt from S2-09; BLOOM on the brass rises 0.12 to 0.24 to 0.12 over 10 f on the ring (t=1.1). Exit: BLEACH out over the last 5 f | the one calm moment of her day | E |
| S2-10 | near-locked, hand-to-hair GIF, smile FACE | enters by BLEACH in (7 f) under the bell's tail. BLOOM lifts 0.08 to 0.12 over 20 f from t=2.6, when her theme returns on the smile | the brave face goes back on | E |

### 4.4 S3 the sweets

| Cut | Already | Add | Serves | Effort |
|---|---|---|---|---|
| S3-01 **TOP 10** | push toward the door, door KEY, her 2 steps (v5: 2.2 s, the latch is at t=0.1) | CUT in on her reach. WEDGE opening: on the latch (t=0.1) daylight sweeps across the floor toward him over 14 f (fast ease-out) and stops short of his feet. ADAPT: the doorway alone starts at bloom 0.35 and settles to 0.15 over 14 f as she steps in (t=0.8). No plane and no blur on him (he stands full figure, sharp) | she brings the light back in; it does not reach him | E, M x2 |
| S3-02 | drift onto her face, lip flap (v5: 2.5 s, "Lo beta, mandir ka prasad") | PLX-G: his soft head and shoulder at the right edge, blur 3, scale 1.00 to 1.04 from that edge. Only if that does not read as passing him: PLX-C, the shoulder sliding out to the right 34 px more than the room (k = 1.9), which needs one clean plate | we go past him to her joy | M (A only for PLX-C) |
| S3-02b | new in v5 (1.5 s): him laughing on his call, her line running on over him | flat plate; DUST in the window shaft beside him; CUT in and out; a drift that continues S3-02's direction | he does not hear her | E |
| S3-02c | new in v5 (2.0 s): her closer, "...bhi laayi hoon", lip flap | nothing but the move (a slow push); BLOOM 0.10 | her joy, one last second of it | E |
| S3-03 | push, lip flap | PLX-G on her soft shoulder (left): scale 1.00 to 1.03. GRADE ramp on the film clock starts at t=1.55 (when the music turns on "Rakh do wahin"): saturation 1.00 to 0.94 and warmth down 3 % over 2.8 s, BLOOM 0.10 to 0.05; it runs on through S3-04 into S3-05 | the colour of her morning starts to leave on his words | E, M |
| S3-04 | settle 1.03 to 1.00, box KEY | the settle lands exactly on the tap frame (t=0.75) with an ease-out, then DEAD STILL for the rest of the cut (one of two allowed stills). A soft contact shadow under the box grows to 0.25 over the last 6 f before the tap. No dust puff | the dismissal lands, dry | E |
| S3-05 | pull 1.45 to 1.00 (v5: 3.0 s) | FAN turning once it enters the frame; DUST in the far window shaft near him; GRADE settles at 0.94; the pull has opened the room by the time his far laugh lands (t=1.5). Her face stays sharp the whole pull (no rack) | the distance he sent her opens up | E |

### 4.5 S4 the wishes

| Cut | Already | Add | Serves | Effort |
|---|---|---|---|---|
| S4-01 | cards sliding up softly | pending QA (replaced by the phone in her hand). On the new shot: each card arrives over 10 f on a soft in-out; static shallow focus, the room behind the phone at blur 3 | everyone remembered | E |
| S4-02 | push, smile state | SCRL on her face: `breathe`, with a +4 % step each time a card lands if cards land in this shot; FAN if in frame | a small real smile, lit by the phone and not by him | E |
| S4-03 **TOP 2** | tilt up from the phone to him, screen off at t=2.2 (v5: 3.0 s) | RACK (director's, skipped): her head, shoulder, hand and phone are the front zone. The shot opens with the phone sharp and the hall at blur 6; from t=0.1 over 18 f: front to blur 6, him sharp, finishing inside his far laugh (t=0.74 to 1.24). No scaled plane (3.2). SCRL `die` at t=2.2: the screen and its cool spill on her hair edge fade over 6 f | the phone wished her; her son did not | E, M |
| S4-04 | near-locked | nothing. Exit: XD 24 f into the table (as built) | the smile goes out | |
| S4-05 **TOP 1** | time dissolve in, two light states, drift 4 %, dust (v5: 4.0 s) | SWEEP (director's, skipped): t=0 to 1.0 the dissolve in; t=1.0 to 2.5, while state A crossfades to the orange state B, the window-bar shadow layer slides 150 px across the table top and grows 12 % longer on the same eased ramp (36 f); t=2.5 to 4.0 the hold. DUST appears only in the orange shaft after the turn (10 motes, 0.4) and drifts at 0.6 speed. BLOOM is 0 here. The drift never stops; it and the dust are all that move in the hold | the day dies on the table and nobody came | E, M |

### 4.6 S5 the scold (night)

| Cut | Already | Add | Serves | Effort |
|---|---|---|---|---|
| S5-01 **TOP 4** | push 1.00 to 1.05, steam (v5: 2.0 s) | enters by LUMA 20 f from the orange table: the night kitchen's darks arrive first. Push through the arch: our own dark arch silhouette layer (both sides and the top, blur 6) scales 1.10 to 1.35 and is out of frame by t=1.0 while the plate pushes. Flame POOL only if the hook gets it. No dust, no bloom | night has fallen; we are back where the film began, and now we know | E, A (arch layer, or drawn in code) |
| S5-02 | H1 drawing, push, steam, lip flap | flame POOL exactly as H1, only if the hook gets it | the same hope as the hook | E |
| S5-03 | drift right over his shoulder, our game | flat plate (his hands are on the keys). SCRL `flicker` on his edge and the desk with flashes on the gunfire (t=0.50, 0.72, 1.98) | his world is loud and bright; her voice is tiny in it | E |
| S5-04 | push, lip flap | SCRL `flicker` on his face. Linear entry (he is already shouting) | careless anger | E |
| S5-05 | near-locked, face states, steam | nothing | her face stops | |
| S5-06 | near-locked, steam (v5: kept at 1.0 s) | flame POOL as H3a, only if the hook gets it | the stove goes on, her hand has stopped | E |
| S5-07 | hook drawings | nothing | the payoff plays exactly as the hook | |
| S5-08 | hook drawings | nothing (same optional contact shadow as H3c, only if the hook gets it) | | |
| S5-09 | hook drawings | nothing | | |
| S5-10 | near-locked, breath KEY | nothing. The faint steam is the only other motion | she holds it in | |
| S5-11 | push, hand KEY, beep pulse | SCRL: the keyboard and screen light keep cycling while the hand is still; the beep pulse at t=0.6 stays | half a second where he almost notices | E |
| S5-12 | drift right 5 %, steam, stir KEY | flame POOL only if the hook gets it. Flat plate. The director row's "window going blue" is out of date (it is already night): no light change | she still cooks for him | E |
| S5-13 | push, cover KEY | the push ends with the dome at the screen position and size S5-14 starts with (MATCH) | her care, covered | E |
| S5-14 | push, hands KEY | CUT in as a MATCH on the dome (within 40 screen px); the steel goes from kitchen white to his blue. SCRL `flicker` on the dome and his forearm, with a flash on any gunfire event inside the cut | her care carried into his noise; he does not move | E |
| S5-16 | push 1.00 to 1.09 on her, lip flap | flat plate. Static shallow focus: him and his chair at blur 2.5 through a matte (the director wrote him soft; he is drawn sharp). Two lights that never mix: a steady warm POOL behind her in the doorway (r 260, 0.10, lamp breath) and SCRL `flicker` only on his side of the frame. Exit: XD 14 f into S6-01 | she still cares; his light never touches her | E, M |

### 4.7 S6 her room

| Cut | Already | Add | Serves | Effort |
|---|---|---|---|---|
| S6-01 | push, switch KEY, two light states | on the click (t=1.2) the 3 f light change as built. Over the last 6 f the frame sinks to 0.35 (DARK): the switch is the transition | she ends her own day | E |
| S6-02 **TOP 5** | pull 1.06 to 1.00 (v5: 2.0 s) | ADAPT into the dark: starts at 0.35 with only the moonlit window readable, lifts to 1.0 over 30 f so the room and her small shape come out of the dark. FAN at 1.4 turns per second. The warm line under the door is steady. Optional, drop if it distracts: one faint light pass across the wall from the window as the far scooter goes by (t=1.0, screen 0.05, 1.0 s) | alone in a big dark room | E, M |
| S6-03 | push, face states, phone glow | SCRL `breathe` on her face (replaces the kit). Nothing else | hope, then nothing new | E |
| S6-04 | push onto the photo | pending QA (rebuild with the whole photo and card in the phone). On the new shot: static shallow focus, the room at blur 3 behind the phone | the son he used to be | E |
| S6-05 | push, thumb KEY | nothing | her thumb on his small face | |
| S6-06 | near-locked | nothing. Phone light per QA fault 19 (moon only, or `die` with the click inside the shot) | she holds it back | |
| S6-07 | pull 1.08 to 1.00 over the whole cut | FAN only. No dust, no light pass, no dissolve out. Exit: CUT, linear, into the loudest frame of the film | we leave her alone | E |

### 4.8 S7 his room

The light tells this scene: the game's flicker is on everything until "ELIMINATED", then it stops for good.

| Cut | Already | Add | Serves | Effort |
|---|---|---|---|---|
| S7-01 | push, our game, muzzle flashes | CUT in on a flash frame (gunfire at t=0.05); the push starts at full speed (linear first 12 f). Flat plate. SCRL `flicker` on the room; BLOOM 0.20 on the monitor only | his world slams in | E |
| S7-02 | push, blue flicker | SCRL `flicker`; optional cool pool from the lower edge from t=0.96 when the phone lights | inside the game | E |
| S7-03 | push, tap KEY, our phone screen | SCRL `flicker` goes on over the dome and the desk | the plate is right there | E |
| S7-04 | near-locked, face state (QA: redraw as shock) | the camera stops; SCRL `flicker` and the flashes keep hitting his still face. Nothing else | the world keeps going; he has stopped | E |
| S7-05 **TOP 6** | drift left, headphones GIF, our game dying | SCRL arc: hit flash at t=1.55; on "ELIMINATED" (t=1.95) the monitor light on him, the room and the steel dome goes steady, falls to 60 % and turns red-grey over 12 f; flicker is 0 from here to the end of the film. Flat plate. Last 8 f: saturation 1.0 to 0.6, then BLEACH out 4 f | the noise dies; the plate was there all along | E |
| S7-06 **TOP 7** | held plate, grey, push | BLEACH in 6 f; memory GRADE (3.10); the push 1.04 to 1.08 starts on the first echo word (t=0.28), not before | he hears his own day | E |
| S7-07 | held plate, grey, push | CUT in; the push starts on the word (t=0.18); same memory look | the sweets | E |
| S7-08 | held plate, push (QA: same grey as the others, lip flap) | CUT in; push 1.04 to 1.10, linear from the first frame; same memory look | his own voice, harsh | E |
| S7-09 | near-locked, grey | CUT in 0.2 s before the clang. DEAD STILL (the second allowed still). No pulse, no bloom change | the clang, alone | |
| S7-10 | pan from his face to the plate | CUT in, then the grade returns from grey 0.6 to full colour over 14 f on his own picture (a grade move, not a dissolve). Light steady | back in the room; his eyes find the plate | E |
| S7-11 | cover KEY, push onto the katli | framing registered to S5-13's last frame (MATCH: the dome in the same place and size). A steady warm desk-lamp POOL on the thali (r 300, 0.08): the only warm light in his room. No steam | she saved it for him, and it has gone cold | E |
| S7-12 | near-locked, swallow | nothing | we stay on the one who feels it | |
| S7-13 | pull 1.07 to 1.00, hands GIF | nothing. Exit: XD 12 f centred on the cut, so the first tick (t=0.25 of S8-01) lands as the clock comes clear | alone with it | E |

### 4.9 S8 one hour left

| Cut | Already | Add | Serves | Effort |
|---|---|---|---|---|
| S8-01 | push on the dial, second hand | second hand steps in 2 f on each tick; lamp breath POOL on the wall | the time left is running | E |
| S8-02 | push toward her door, lamp breath | PLX-G: his door leaf (dark, at the right edge, in the drawing), scale 1.00 to 1.06 from that edge under the plate's 1.00 to 1.08: we leave his room. Her door's warmth steady. No dust | the only warm place in the house | E, M |
| S8-03 | push 1.00 to 1.09, blink | the warm touch on his door-side cheek as a POOL growing 0.04 to 0.09, complete as the narrator's line ends (t=1.7), then held. Static shallow focus: his blue room behind him 2 to 4 px over the push. No flicker | her warmth reaches him; he knows | E, M |
| S8-04 | very slow pull 1.04 to 1.00 | crop registered to S1-01's last frame (MATCH across the whole film). Lamp breath. Then the fade and title (3.13) | the same room, twelve hours later | E |

### 4.10 The scene transitions

| Join | How | Why |
|---|---|---|
| H6 into H7 into S1-01 | the rewind's white wash becomes BLOOM that settles over the first 1.8 s; H7 and S1-01 stay one move | the rewind lands in sunlight, not on a cut |
| S1 into S2 (S1-08 into S2-01) | S1-08's drift bends left in its last second; XD 8 f; S2-01's pan continues left at the same screen speed | her look leads to him, the camera keeps going to the door |
| S2-04 into S2-06 | CUT on the door click; S2-06 opens over-exposed and settles (ADAPT) | stepping out into late-morning sun |
| The struggle (S2-06, 07, 08, 09, 05, 10) | straight cuts, 2 to 2.5 s each, each shot's motion handed on: rack and push; the auto pass; drift back; tilt up, carried into the bell's tilt; BLEACH through the sun into S2-10 | one continuous trip, quick, and then stillness at her own door |
| S2-10 into S3-01 | CUT on her reach; the latch at t=0.1 of S3-01 opens the WEDGE | a match on action: outside hand, inside door |
| S3-03 to S3-05 | the GRADE ramp starts with the music's turn and runs across both cuts; the box lands in a dead-still frame | sound and colour turn together |
| S4-04 into S4-05 | XD 24 f (as built), then the SWEEP light turn | time passing over the untouched box |
| S4-05 into S5-01 | LUMA 20 f, then the push through the arch | night falls; the kitchen comes out of the dark |
| S5-13 into S5-14 | MATCH on the steel dome, light white to blue | the thali carries us from her room to his |
| S5-16 into S6-01 | XD 14 f; the warm doorway behind her becomes her lamp-lit room | later that night |
| S6-01 into S6-02 | DARK (the switch), then ADAPT | the ellipsis to the bed, as the director wrote it |
| S6-07 into S7-01 | CUT, nothing softened: the pull is still moving, the next frame is a muzzle flash at full speed | the film's one deliberate jolt |
| S7-05 into S7-06, memories, S7-09 into S7-10 | BLEACH in; hard cuts on the echo voices; hard cut before the clang; colour returns as a grade | memory arrives soft, the clang cuts, the room comes back |
| S7-13 into S8-01 | XD 12 f centred on the cut | the ellipsis to 11:05 |
| S8-04 into the title | fade 36 f, her warm door last | the last warm thing |

Dissolve check (two different face drawings never dissolve): S1-08 into S2-01 is a face into a wide with her back
to us; S4-04 into S4-05 a face into a table; S5-16 into S6-01 a face into a wide back view; S7-13 into S8-01 a
hidden face into a clock; S4-05 into S5-01 has no face. The two joins that WOULD put face on face (S2-05 into
S2-10, S7-05 into S7-06) use BLEACH, where the pictures never overlap.

---

## 5. Effort and build order

**What this plan cannot fix:** length and wrong faces. The QA trims and redraws are worth more than everything
above. Motion work starts when the fix round's drawings are final.

### Shared code (once, all cuts)

| Job | What | Size |
|---|---|---|
| 1 | `video/lib/motion.py`: bezier ease, `cam_keys` with residual drift and linear entry or exit, cached blur levels, `pool`, `grade`, `bloom`, `adapt`, `ev()` for sound events. The three builders import it and keep their own cameras | small |
| 2 | SCRL behaviours (`breathe`, `flicker`, `die`) replacing the three glow kits | small |
| 3 | WEDGE, SWEEP, DAPPLE, HAZE, FAN, STREAK as overlay functions | medium |
| 4 | Plane compositor (PLX-G, PLX-C) and RACK from a matte file | small |
| 5 | Handles (12 f before and after each cut) and one assembly script that does XD, LUMA and FIN, replacing the plain concat | medium |
| 6 | Title and end card | small |

### Per-cut work

- **Mattes (hand-painted grey PNGs, about 10 minutes each): about 17, on 15 cuts.** S1-01 (sun patches), S1-02
  (two), S1-03, S2-04, S2-06, S2-08, S3-01 (two), S3-02, S3-03, S4-03, S4-05 (table top), S5-16, S6-02 (window),
  S8-02, S8-03.
- **Art edits: 0 to 2.** A clean plate behind his shoulder in S3-02 only if PLX-C is needed; the arch silhouette
  for S5-01 if code-drawn does not look right.
- **Code-only cuts (no matte, no art): about 44.** About 18 cuts get nothing at all.

### Order

1. Job 1, then **S4-05** alone (SWEEP + dust + drift). It is the director's own unbuilt instruction, needs one
   matte, and is the old reel's best-remembered image. Show Sourabh old against new, side by side, and wait for
   his notes before going on.
2. **S4-03** (RACK). Same reason: specified, skipped, one matte.
3. Job 2 and the **S7 light arc** (S7-01 to S7-05, then steady to the end): all code, driven by sound events.
4. The door and the dark: **S2-04, S3-01, S2-06, S6-02** (WEDGE, ADAPT).
5. Job 5 and the transitions: **S4-05 into S5-01**, the **memory entry (S7-06)**, the four dissolves.
6. The five planes (S1-03, S2-06, S3-02, S3-03, S8-02), PLX-G only; S3-02's clean plate only if PLX-G fails there.
7. FIN over the whole film, the title card, then the hook overlays if Sourabh says yes to touching the hook.

### Checks on every motion cut (before Sourabh sees it)

- At 200 %, frame by frame: the room does not move by itself under a plane; no double edge at a matte; no matte
  edge visible in a rack.
- With the sound: every light and camera event sits on its sound event or word.
- Rules: no part of a drawing warped, rotated or skewed; no shake; nothing comic in a sad beat; no two faces
  dissolving; no text or sticker added.
- The feeling test: play the cut with the motion off and on. If the feeling is not clearer with it on, it comes off.
