# Builder brief A: ep 02 v5 opening, the irritation must READ (agent `v5-open`, Opus)

Do not call the advisor. You are a worker: never start other agents. Work only in `final/open/`. The other
agents own `final/build.py` and `final/mix*.py`, so do not touch them. Load the `reel-expression`, `reel-art`,
`hand-action`, `hair-wind` and `continuity-check` skills.

## Read first
- `V5-PLAN.md` (the whole plan and the cue contract)
- `reviews/QA-V4-BLIND.md` (the independent visual QA: why the irritation fails)
- `final/NOTES.md`, sections v2 and v4 (how the opening is built)
- `final/open/build_open.py` (the opening renderer; v4 = `HAIR=v4`)
- `IRRITATION-BRIEF.md` (Sourabh's notes on v1)

## The problem in one line
A first-time viewer sees a calm kid getting dirt on his face for 5.9 s. Every reaction is a one-line change on a small
face (the puff is a 6 px dot mouth, the "blink-twitch" is half lids that read as sleepy). Nothing happens to any one
hair, and nothing builds to a peak.

## Hard limits (Sourabh, do not break them)
- **The faces stay LIGHT.** He rejected v1's big cross-eyes, blown-out cheeks and big frown: "The expression should be
  LIGHT." The target is between v1 and v4: a reaction a stranger SEES at 360 px wide, which is still a small, cute,
  held-in boy. No anger marks, no tears, no sweat drops, no full cross-eye, no cheeks blown past the face outline.
- **Smooth.** Change faces only inside a blink or with a 6 to 10 frame dissolve, never a pop. One locked plate, the
  same slow push.
- **The hair BUILDS and ends at LOTS** (the v4 `N-dense` map, so it still matches every shot after the opening). Never
  reduce the final amount.
- **The length stays 176 frames** (5.867 s): the rest of the reel and the music are timed to it.
- Keep: the amber eye at picture-left, hands under the cape, the barber's hand on the crown, no text.

## Design (a cause you can follow, and a reaction that grows)
The frames are a guide. Move them a few frames if the motion needs it, and write the real ones to the contract file.
1. **0 to ~36:** a clean, neutral face. Snip 1 at about 8. The first hairs land on the forehead and cheek. About 28: one
   FULL quick blink (closed lids, not half lids) and a nose scrunch you can see at phone size (wrinkle marks on the
   bridge, nostrils up), held about 6 frames.
2. **Snip 2 ~38, snip 3 ~62:** more hair. About 58: lips pressed into a small tight pout, corners a little down, brows
   a touch together. Hold it.
3. **Snip 4 ~84:** hair lands on the cheek near one eye. About 92: a small wince on that side (that eye squeezed a
   little more, the mouth pulled a little to that side), then back to the pout.
4. **THE GAG, snip 5 ~104:** one FEATURED lock (4 or 5 hairs, bolder than the others, easy to follow) drops slowly
   from the blades and lands on the TIP OF HIS NOSE at about 116 (featured tick).
   - About 120: his eyes go down and in to it. This is a LIGHT cross-look: both irises move toward the nose and down,
     not a full cross-eye.
   - About 126: the nose wrinkles (sniff).
   - Hold to about 136, so the viewer has time to see it.
5. **~138 to 146: he blows UP at it.** Lower lip pushed forward, a small round "o" clearly visible at 360 px (about
   twice the size of today's 6 px dot), cheeks only a little full. At about 142 the tuft hops off the nose, flips and
   falls away onto the cape by about 165.
6. **~150:** no relief: another clump lands on his cheek (featured tick), a snip (snip 6, ~148). Back to the pout, brows
   a touch lower. At about 158 the eyes slide to the brush (as now) and hold to 175.

The old upper-lip strand is replaced by the nose tuft: nothing ends on the upper lip.
Snips speed up (gaps of about 30, 24, 22, 20, 44 frames): the barber works faster, the hair keeps coming.

## Drawings
New Codex in-place edits of `draw/N-clean.png`, written the way the old `jobs-r2.json` faces were written (same keep
list, change only the named features): `F-scrunch`, `F-pout`, `F-wince`, `F-crosslook`, `F-blow` (new files; never
overwrite the old ones). Use `python3 scripts/codex_image.py --jobs ...` from the repo root and register them with
`reg.py`. Use the `reel-expression` face recipes. Each one says LIGHT and cute, and names exactly what moves.

Before a face goes in, check it at 360 px wide next to `N-clean`: if you cannot see the change, redraw it bigger. If
it looks like v1 (`final/draw/H-S1-01b.png`, `H-S1-01c.png`), redraw it smaller. Mouth and nose changes must sit
inside their mattes (extend `ZONES` if needed).

## Build
- Add a `HAIR=v5` path to `build_open.py`, keeping the v4 one (v5 = v4 hair + the new timeline, faces and nose tuft).
- Write the frames to `final/open/frames5/`.
- Write `final/open/timing-open5.json` with exactly the contract keys from `V5-PLAN.md`: `fps`, `frames`, `snips`,
  `ticks` (featured landings only, at most 5), `tuft_lands`, `sniff`, `blow`, `tuft_off`, `reactions`.
- Also write `checks5.json`: the plate is fixed outside the mattes, and the final face hair equals `N-dense`.

**Stretch, only if time is left:** the dense cheek clumps read as dirt or whiskers to blind viewers. Make the clump
EDGES read as loose clippings (ragged, single hairs sticking out) without reducing the amount.

## Check before you report
- Make a phone strip: every 4th frame at 360 px, written to `final/open/look/v5-strip.jpg`.
- Make a 1:1 crop of each new face.
- Ask yourself, as a stranger: when do I first know the hair bothers him? It must be by about 1.5 s, and it must keep
  growing.
- Run one Codex blind check on the strip ("describe what happens and how the boy feels; how big is his reaction:
  tiny, small, medium, big?"). You want "bothered/irritated" read early and the reaction "small to medium", never
  "big".
- Record the results in `final/open/V5-CHECK.md`.

Time box: about 90 minutes. Reply with one line (what was made, where it is, the blind read). Then stop.
