# Keyframes and in-betweens: the method (research 2026-11-02)

Limits: ChatGPT drawings, no video models or flow, fixed plates, 30 fps. Applied in
`projects/everyday-ai-totli-zabaan-hi/hook-test/KEYS-PLAN.md`.

## The method in plain words

The key animator draws the story poses (keys), adds breakdowns that say HOW the move travels (arc, which part
leads), and writes a timing chart on each key: where every in-between sits and how long each is held. In-betweeners
trace the keys and fill the steps, middle first (Clip Studio). Fluid comes from close spacing on an arc with eases,
not drawing count: anime runs on twos or threes, holds a lot, and spends drawings only on the action (ANN, Animation
Obsessive).

## Vocabulary

| Term | Meaning |
|---|---|
| Layout | Frame, camera, plate, start/end positions |
| Key (genga) | Story pose: start, end, the moment that matters |
| Extreme | Furthest point of a move |
| Breakdown (passing position) | Drawing between keys that sets the arc and which part leads |
| In-between (douga; act: nakawari) | Filler drawings placed by the chart |
| Timing chart / timesheet | In-between positions; drawing per frame |
| Spacing | Distance between consecutive drawings. Close = slow, wide = fast |
| Slow in / slow out (ease) | In-betweens bunched near a key: soft start or stop |
| Favouring | Breakdown placed nearer one key, not halfway |
| On ones / twos / threes | Drawing held 1 / 2 / 3 frames: at 30 fps 30 / 15 / 10 drawings a second (anime: 12 and 8 at 24 fps) |
| Hold | Drawing kept on screen; long holds against short sharp moves (Naked Rabbit) |
| Arc | Curved path; the breakdown sits on it |
| Anticipation | Small opposite move before the action |
| Follow-through / overlap | Loose parts arrive late and settle; parts start at different times |
| Smear | One stretched drawing for a very fast move |
| Cel / layer | Moving part on its own layer over a still plate |

In-betweens per move (The Illusion of Life, via fullfrontal.moe): 0 huge hit, 1 brick hit, 2 twitch, 3 dodge,
4 crisp order. Slow moves get more, eased. Small acting: a blink closes and opens in equal frames (Disney);
lip flap is 3 to 4 mouths timed to audio over a held body (ANN: talk scenes on fours or more).

## How close consecutive drawings must be

No source gives a number. Principle: if the moving part in drawing N+1 does not overlap itself in N, the eye sees a
substitution, not motion, unless the move is fast enough for a smear. Our working thresholds (1080 px wide):
- slow or emotional beats: the part moves at most 2 to 3 % of frame width (20 to 30 px) per drawing on twos;
- normal moves: at most about half the part's width per drawing, so silhouettes overlap;
- fast flicks: wider is fine for 1 to 2 drawings, with a smear or the cut on the action.

Why ours jump (measured): consecutive insert keys S1-04 to S1-06 change 11.7 to 19.0 % of all pixels each, with the
hand shape changing and lines boiling (separate ChatGPT edits). Mummy singles: 3 to 5 %; the blink 0.22 %. Raw
slide-out grid cells: 4 to 10 % each, much of it background drift that alignment removes.

## Pipeline for us

1. **Layout.** Fix the plate (without the moving part), one crop box (`crop.json`), the arc, the leading part.
2. **Keys.** Clean ChatGPT edits of the master: start, end, a middle key for big moves, an anticipation key where a
   move starts with force, one breakdown favouring the eased end. Middle drawings may be rougher (his words).
3. **Timing chart.** Before any in-between, write frames per drawing at 30 fps (`K1 2, b1 2, K2 3 ...`) and where the
   ease bunches. This sets the count.
4. **In-betweens with ChatGPT**, one image per sheet, 4x2 cells (8) or 2x2 (4):
   - upload the start and end key crops (same box) and the plate crop; for big moves the middle key too;
   - say: "N frames in order, left to right, top row then bottom; same camera, crop and background in every cell;
     only the hand moves", then one line per cell from the chart ("cell 2: one sixth of the way, fingertips still
     touching"), the arc, and what never changes (rail, clip, lamp);
   - onion-skin guide (untested): plate with both keys ghosted at 30 % and numbered dots on the arc, made in code,
     uploaded as the spacing chart;
   - tiny parts (thumb, eyes, mouth corner): edit the previous drawing ("change only the thumb"), keep only the diff
     mask; at most 3 chained edits from one parent;
   - gap too wide: ask for its middle drawing first, then each side (nakawari order).
5. **Align and assemble.** Cut cells, upscale (Real-ESRGAN x4 anime), ECC-affine register each cell to its key on
   non-moving features (moving part masked), fit the part's scale and position between the keys, grade, paste ONLY
   the feathered moving region over the one fixed plate. This is a cel, the allowed exception to reel-art's "never
   paste a character locally" (that rule is for placing whole characters). Camera moves run on ones over plate plus
   patch; drawings on twos or threes (Naked Rabbit: character on 2s over background on 1s).
6. **QA, every consecutive pair:** pixels outside the moving mask identical; centroid shift and mask overlap within
   the thresholds; mask area change under about 15 % (catches a shape snap); no drawing under 2 frames except a
   smear; strip check at 2x on hands; watch at phone size.

## When AI drawings drift

Seen in our slide-out grid (`grid-slideout-04b1-04b3.png`): lamp, bottles, table edge and rail height shift between
cells; her hand snaps shape between cells 3 and 4.
- Background drift: ignore; only the moving region is used, registered on rail and clip.
- Part scale or position drift: refit between the two keys.
- Shape snap: reject; ask for 1 to 2 drawings between those two cells only (2x2 sheet, neighbours as keys).
- Detail drift (veins, folds) on a 2-frame middle drawing: accept; never on a hold.
- Wrong hand, finger count or side: reject.
- Still jumpy after one redo: fewer drawings, a hold and a quick move, cut on the action, or a camera move. Never
  flow or video models. Research agrees large moves are hard: interpolators fail on non-linear motion
  and dis-occlusion (ToonCrafter), lines break (AAAI 2025 TPS), occlusion needs layers (LayerInbetween); ChatGPT
  grids hold faces but drift in position and collapse by 36 frames (dev.to).

## Sources

- Clip Studio, Inbetweening basics: https://tips.clip-studio.com/en-us/articles/954
- Wikipedia, Inbetweening: https://en.wikipedia.org/wiki/Inbetweening
- Anime News Network, Shot on threes: https://AnimeNewsNetwork.com/encyclopedia/lexicon.php?id=61
- fullfrontal.moe, Timing and spacing: https://fullfrontal.moe/animation-fundamentals-timing-and-spacing/
- Naked Rabbit, Timing example (anime): https://www.nakedrabbit.com/timing-example-1-anime/
- Animation Obsessive, Don't call it limited animation: https://animationobsessive.substack.com/p/dont-call-it-limited-animation
- ToonCrafter (2024): https://arxiv.org/abs/2405.17933v1
- Thin-plate spline line in-betweening, AAAI 2025: https://mlanthology.org/aaai/2025/zhu2025aaai-thin/
- LayerInbetween: https://cislab.hkust-gz.edu.cn/media/documents/_SIGGRAPH_2026__LayerInbetween.pdf
- Generating keyframes with ChatGPT-4o: https://dev.to/_senhorbento/generating-keyframes-with-chatgpt-4o-3ejn
- Disney Research, eye blinks (not anime): https://la.disneyresearch.com/wp-content/uploads/Modeling-and-Animating-Eye-Blinks-Paper.pdf
- Ours: `head-turn-methods.md`, skill `anime-motion` (branch `youtube/01-intro`).
