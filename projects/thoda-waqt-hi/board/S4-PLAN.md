# Thoda Waqt, Scene 4 v2: the window time-lapse, MONTHS (about 7.25 s)

Director's plan v2 (dir4r, 2026-11-17), replacing v1 after Sourabh watched `anim/S4/S4-v1.mp4`: "it does not feel
like months passing", "it looks like only DAYS passed", "things outside should move much faster", "the text must
look cinematic". Research: `docs/research/timelapse-months-anime-2026-11-17.md`. Kept from v1 (approved): the S3-09
corner camera and its push, the empty room, the pixel lock (one NIGHT base, single relights, the glass mask, 2 px
rule), the plates `S0-window-night`, `S0-window-bloom`, `anim/S4/work/day.png`, `dusk.png`, `night2.png`, 24 fps,
dissolve handles in and out, no people, no part warps, no wind on cloth.

## The idea in one line

A night says "a day passed"; only SEASONS say "months". So the scene is four seasons through his window, counted by
the viewer, on top of a fast day/night time-lapse: MONSOON (green, rain) > CLEAR October (green, racing clouds) >
WINTER (bare branches, hazy sky, a quilt on his bed) > BLOOM (pink, the first warm morning). About 10 days flash
by, accelerating, then the picture lands and holds on the bloom, and the title lands with it.

This is Bengaluru's real calendar (research 8): Scene 1 is the monsoon; Tabebuia rosea sheds all its leaves in
November and December and blooms pink from January to April. Bare THEN bloom is what really happens, and it is
the clearest "months" picture we have.

## What changes, and where

| Layer | Monsoon | October | Winter | Bloom (landing) |
|---|---|---|---|---|
| Tree in the glass | dark wet green | bright green | BARE grey branches, a few dry brown leaves | full PINK bloom |
| Sky (glass mask) | heavy slate grey, low clouds streaking | deep blue, white cumulus racing, two layers | pale hazy blue-white, thin wisps, morning mist | warm first-sun gold to soft blue |
| Glass | rain streaks and drops (S3's rain) | dry | dry | dry |
| Sun on the room | none (overcast; soft grey brightening only) | the grille sun patch sweeps the sheet then the wall each day, high and short | LOW sun: the patch is longer, warmer, reaches deeper (across the floor and the whole bed) each day | warm patch on the wall, creeping at real speed |
| Bed | made, sheet | made, sheet | a thick maroon razai spread over the made bed | sheet again (the razai is put away) |
| Night | rain night (S3-09's glass) | `S0-window-night` | winter night (code night of the winter plate) | `night2.png` (the bloom tree at night) |

**The room changes that only happen over months:** the razai (winter comes and goes, in the middle of the frame, on
the bed where he cried) and the sun's angle (winter sun lower, the patch reaches deeper). Dropped: a plant growing on
the shelf (the shelf is at the far left edge and leaves the frame during the push), a wall calendar (a new prop no
viewer saw in Scene 3).

## Camera (kept)

The S3-09 corner camera: starts on the exact S3-09 frame (1.00 at t = -0.35), ONE constant push to 1.20, centre
(50%, 50%) to (55%, 41.7%), log zoom, eased only under the two dissolves. Same move, stretched to the new clock
(about 2.8% a second). A locked frame where only the light, sky and season move is the time-lapse grammar; a slow
motion-control push on top is normal. Desk foreground 15% darker in all day states (a grade), so the window is
always the brightest thing.

## The clock (24 fps; t = 0 is the centre of the in-dissolve, 7.25 the centre of the out-dissolve)

A "cycle" is one day: night > dawn pink > day > gold > dusk violet > night, a smooth curve (never on/off). Fast
cycles are 9 frames (2.67 a second, under the 3-a-second flash limit). The picture gets a time shutter: every
frame is the average of 3 sub-frames at 1/3-frame steps of the cycle phase (sky, shafts and grade), so clouds
become streaks and day/night becomes a pulse, not a strobe. In the 9-frame cycles the night only reaches 70% of
full night darkness; the slower cycles go fully dark.

| Frames | t (s) | Segment | Cycles | What happens |
|---|---|---|---|---|
| -8 to 8 | -0.35 to 0.33 | JOIN IN | | S3-12 (the stall at dusk) dissolves into the room on a grey MONSOON day, rain on the glass |
| 8 to 18 | 0.33 to 0.75 | MONSOON, real speed | 0 | rain runs down the glass at normal speed, the room grey and still: the last real moment |
| 18 to 38 | 0.75 to 1.58 | MONSOON, ramp | 2 (11 f, 9 f) | time starts: grey clouds streak right to left, rain smears into streaks, a rain night (S3-09's glass), a grey day, a rain night |
| 38 to 65 | 1.58 to 2.71 | OCTOBER | 3 x 9 f | the rain stops in the first dawn (glass dries, crossfade 38 to 44); blue sky, cumulus racing in two layers; each day the grille patch sweeps the sheet then the wall; in the last cycle the tree thins and yellows (green > bare crossfade 56 to 66) and a few dry leaves fall past the glass |
| 65 to 92 | 2.71 to 3.83 | WINTER | 3 x 9 f | bare branches, hazy pale sky, mist at each dawn; the razai appears in the first night (crossfade at the darkest frames, 68 to 71); the low sun patch sweeps longer and warmer across floor, bed and wall |
| 92 to 120 | 3.83 to 5.00 | LANDING | 2 (12 f, 16 f) | time slows: one winter day; then the last night is `night2` (the bare > bloom glass and razai > sheet both crossfade in its dusk, 106 to 112, out of the dim); out of that night the first warm sun |
| 120 to 166 | 5.00 to 6.92 | BLOOM MORNING, real speed | 0 | held: the tree in full pink bloom, first warm sun, the bed made, a few petals drift down outside, the wall patch creeps; the title |
| 166 to 182 | 6.92 to 7.58 | JOIN OUT | | dissolve into Scene 5's first frame |

Ten days in about 4.3 s, four seasons, then a 1.9 s clean landing. Total 7.25 s between dissolve centres (v1:
6.0 s; Scene 5 starts 1.25 s later).

**Cycle detail (code):** per frame a phase in [0, 1) along the day curve drives (a) the plate weights: that season's
day plate, its dusk (October uses `dusk.png`; the others a dusk grade of their day plate), its night plate;
(b) the sky layers in the glass mask; (c) the sun patch position; (d) the sound gates. Crossfades only between
registered states of one plate, so nothing doubles. Season changes (rain off, leaves off, razai on and off, bloom on)
are slow crossfades (6 frames) placed at dawn or in the darkest frames, never at noon.

**Clouds:** two layers inside the real-sky part of the glass mask, both right to left (as v1): far layer about 300
px a second, near layer about 750 px a second, horizontal motion blur 20 to 40 px from the time shutter (streaks).
Monsoon: grey, dense, fast. October: white cumulus. Winter: thin wisps, slower, plus a soft mist fill at dawn.
Night: dark cloud silhouettes faintly against the sky glow. Landing: slow to real speed (about 10 px a second).

**Sun patch (code, light only, never a moved part of a drawing):** the grille pattern the NIGHT plate draws on the
right wall, as bright panes, per surface with its own mask and perspective: the floor below the bed (winter only),
the sheet, the wall. Each day it enters low on the sheet and climbs the wall, stretching taller, pale gold to
orange, then fades at dusk; the time shutter smears it into a sweeping band. October: high sun, the patch short and
near the window. Winter: lower sun, the patch longer and deeper into the room. Screen blend, soft edges 4 to 6 px.

**Falling leaves and petals (code sprites, glass mask only):** 6 to 10 small dry brown leaves in the last October
cycle; 4 to 6 pink petals drifting slowly in the bloom hold. Small, far, behind the grille pixels.

## New images (2, a third only if needed)

All made by the reel-art rules from the approved plates, registered to the NIGHT base (2 px rule), each a region
edit (everything outside the region stays the source's own pixels):

| Id | State | Made from | Region |
|---|---|---|---|
| `S4-02a` | MONSOON DAY | `anim/S4/work/day.png` | glass only: overcast slate sky, the tree darker and wet green, rain streaks and drops on the glass |
| `S4-02b` | WINTER DAY | `anim/S4/work/day.png` | glass: the same tree bare (grey branches, a few dry brown leaves), pale hazy winter sky, soft low sun; bed: a thick maroon razai spread over the made bed, folded back under the pillow (pillow and frame unchanged) |
| `S4-02c` (only if the code night of `S4-02b` fails the check) | WINTER NIGHT | `S0-window-night` | glass: the bare tree at night; bed: the same razai, night colours |

The room grade for monsoon (cool grey) and the warm low winter sun on the room are code grades, not drawings.
Monsoon night = the NIGHT base with S3-09's own rain glass pasted in the glass mask. Winter night first tries a code
night (blue night grade of `S4-02b`, glass darkened, the NIGHT plate's streetlight glow and wall grille pattern
screened in): it only shows for 3 or 4 frames at a time. Characters and places: no new character; the razai is a
prop on an approved place; both new plates go to Sourabh in Studio before the build (the hard rule).

## The title (Sourabh allowed Devanagari for this card, 2026-11-17)

**Decision: both lines, Hindi first.** The audience is Hindi; a Devanagari line in a real book-serif face is what
makes it a film title, not a sticker. The small English line under it is a design element as much as a translation
(classic bilingual title card), and it carries the viewers who read Latin more easily than Devanagari. The Latin
Hinglish "Kuch mahine baad" is dropped (three versions of one phrase is too many). Push back noted for Sourabh:
Hindi only would be cleaner; we keep English because the v1 Latin line was there for exactly those viewers.

- **Line 1 (Devanagari):** कुछ महीने बाद
- **Line 2 (English):** A FEW MONTHS LATER
- **Font:** Tiro Devanagari Hindi (Tiro Typeworks, SIL OFL, Google Fonts), Regular, for both lines (its own
  Latin). Why: a calligraphic book serif with gentle thick/thin contrast reads quiet and literary, like a film title.
  Rejected: Rozha One (poster weight, loud, festival energy), Yatra One and Kalam (brush and handwriting, casual),
  Baloo 2 (v1, rounded, read as a sticker), Martel and Noto Serif (correct but plain). If Sourabh's reference
  (instagram.com/p/Dfg-8dyEfTr image 4, not viewable here) is a different face, swap the font only; layout and
  animation stay.
- **Size:** line 1 at 96 px on the 1080 width (about 560 to 640 px wide); line 2 at 28 px caps, tracking 0.32 em,
  22 px below line 1's baseline area. Both centred across.
- **Colour:** warm off-white #F4EFE6; line 1 at 96%, line 2 at 72%. Shadow 0 2 px 14 px black 50% plus a soft
  0 0 30 px black 25%. Behind both, an invisible scrim: a soft elliptical darken (about 900 x 320 px, 18% at the
  centre, feathered to 0), so the title holds on the bright morning without a box.
- **Where:** screen-fixed (does not ride the push), just under the window sill as in v1: line 1 centre y 1290 of
  1920, line 2 centre y about 1368. Inside the safe zone (y 230 to 1500). The eye stays at the window.
- **When:** only on the settled picture, never over the strobe. Line 1 in 4.95 to 5.40 (opacity 0 to 1, ease-out
  cubic; Gaussian blur 10 to 0 px; rise 14 px to 0). Line 2 follows 0.20 s later, 5.15 to 5.60 (opacity and blur 6
  to 0, no rise). Hold: both drift up 6 px in total over the hold, nothing else. Fully readable: line 1 5.40 to 7.20
  (1.8 s), line 2 5.60 to 7.20. Out 7.20 to 7.55 together (opacity to 0, blur 0 to 6 px) inside the out-dissolve.
- **Build note (important):** PIL here has no raqm, so `ImageDraw.text` breaks Devanagari (matras and the conjunct
  in the first word fall apart). Render the two lines once as a transparent PNG with correct shaping (headless Chrome:
  an HTML page with the OFL font file, 2x size, transparent background), check it by eye against the Google Fonts
  specimen, then do opacity, blur and rise on that PNG in the builder. Never type Devanagari in the terminal; keep the
  words in a UTF-8 file (`anim/S4/title.txt`).

## Sound (the time-lapse sound)

- **Music:** Simple Duet continues exactly where Scene 3 left it (source = t + 35.44), -16 vs speech from the end of
  the in-dissolve, not cut, not re-edited. Its phrase end (source 0:39, t 3.56) falls in the winter run; its quiet dip
  sits under the landing and the title. At 7.25 the source is 42.69 s (for Scene 5).
- **The swell:** one soft rising swell from 0.75 (time starts) to 4.95 (the landing): code-made band-passed noise and
  air rising (centre 300 Hz to 3 kHz), from inaudible to about 8 dB under the music, accelerating with the cycles,
  then it opens and stops in about 0.25 s on the first warm sun, so the landing is a release into near quiet. Never a
  cartoon whoosh; free, made in code (no ElevenLabs).
- **Ambience strobes with the days:** a day bed (birds, far traffic) and a night bed (crickets) cross-gated by the same
  day phase as the picture, smoothed (about 80 ms), so they pulse day and night under the swell. Season layers on top:
  rain hiss and one far low thunder roll (no lightning picture) in the monsoon, fading as the rain stops at 1.6; a dry
  wind and leaf rustle at the leaf fall (2.3 to 2.9); thinner, cooler winter air.
- **Landing:** the swell stops; one koel call at about 5.1 (koels call in Bengaluru's Feb to Mar, the bloom season),
  soft morning birds, room air. Quiet under the title.
- **Out:** the stall bed of Scene 5 (kettle, street) leads the picture by 2 to 4 frames into the out-dissolve.
- **No ticks:** there is no clock in the room; a sourceless ticking clock is a cliche and fights the music.

## Joins

| Join | Type, why | Subject spot, out > in | What carries it |
|---|---|---|---|
| S3-12 > S4 | dissolve 0.7 s: time passes | the stall bulb (49%, 50%) > the bright window (48%, 36%): the eye moves up only | the music continues mid-phrase; the stall bed hands to the rain; rain in both worlds (S3 is the monsoon); the push starts under it |
| S4 > Scene 5 | dissolve 0.7 s: time | the bright bloom window (about 52%, 34%) > Scene 5's opening, camera W, the stall bulb (49%, 50%) | the stall sound leads by 2 to 4 frames; warm morning into warm bulb |

- S3-12's tail: as v1 (it rests for the last 0.35 s; to fix fully, end Scene 3's pull-back at 1.01).
- Hand-off to Scene 5: S4 now ends on the warm bloom MORNING, not night 2; Scene 5 opens on the stall in the evening
  (the dissolve itself is the time jump). Check the joined sequence, not only the spots.

## Join audit and checks

- Picture changes: 2 dissolves and the time-lapse, all on registered plates of one camera: geometry never doubles.
  The time-lapse is deliberately fast; the rule "one change per 2.5 s" is for cuts and pose swaps, not for light on
  one plate. Clean real-speed time: 0.42 s at the start (the last real rain), 1.9 s at the landing.
- **Flash check (must pass):** no more than 3 light/dark alternations a second over more than a quarter of the frame
  (9-frame cycles = 2.67, nights capped at 70% in them). Measure mean luminance per frame and count; run flicker_scan.
- Something moves after every join: rain (in), clouds and light (throughout), petals and the creeping patch (landing).
- At phone size the viewer must be able to say what the seasons were: show Sourabh a contact sheet of one noon frame
  per segment (rain, October, bare, bloom) next to the MP4.
- No crawling plate, no warps, no cloth motion; the razai never pops at noon.

## Drawings in use

| Id | State | Source |
|---|---|---|
| `S0-window-night` | October night; base of all | approved |
| `anim/S4/work/day.png` | October day; source of `S4-02a/b` | approved plate |
| `anim/S4/work/dusk.png` | October dusk | approved plate |
| `S3-09` (glass region only) | monsoon rain night | approved frame |
| `S4-02a` | monsoon day | NEW |
| `S4-02b` | winter day (bare tree, razai) | NEW |
| `S4-02c` | winter night | NEW only if the code night fails |
| `anim/S4/work/night2.png` | the last night (bloom in the dark) | approved plate |
| `S0-window-bloom` | the landing, bloom morning | approved |

Stale: `board/DETAILS.md` "Scene 4" still describes v1 (push 1.06, text 60%, the five-state order); update it when
v2 is built.
