# Visual system: reels (version zero)

Carried over from the Scrapemill tutorial design system and re-laid for a 9:16 phone screen.
**The colours and fonts are placeholders** until the personal brand's own look is chosen
(`docs/STATE.md`, open questions). The safe zones, motion rules and contract are the part that
matters.

Every scene in `compositions/` follows this. The host (`index.html`) owns the background, the
burned-in captions, voice, music and sound effects. **Scenes own only what happens inside their
time window.**

## Canvas and safe zones

- **1080 x 1920.** The host paints the background; a scene's own full-bleed fill is optional and,
  if used, must be a child `position:absolute; inset:0` element, never on the root.
- **Instagram covers parts of the frame** with its own UI. Placeholder zones, to check against
  the current Reels spec before the first render:
  - top, y 0 to 220: account name, "Reels" header
  - bottom, y 1500 to 1920: caption text, audio line, username
  - right, x 940 to 1080, y 900 to 1500: like, comment, share buttons
- **Caption band, y 1290 to 1480:** host captions (`captionTop` 1300, 68px). Keep scene text out of it.
- **Main content lives in x 60 to 960, y 230 to 1280.** Fill it: empty dark space above the caption band is wasted on a phone. The grid cover (the part shown in the
  profile grid, a centred 3:4 or 1:1 crop) should read on its own: put the hook's key visual
  in the middle.

`tools/scene_snap.sh` hatches the caption band and the three UI zones on every frame it takes.

## Colour tokens (placeholder)

| token | hex | use |
|---|---|---|
| bg | `#0A1020` | canvas |
| panel | `#121A2E` | cards, chat bubbles |
| panel2 | `#182241` | raised cards, chips |
| line | `#24314F` | borders, dividers |
| ink | `#EAF0F8` | primary text |
| muted | `#93A6C4` | secondary text |
| gold | `#F2B33D` | THE accent. The one thing to look at |
| green | `#35D08A` | yes / good. Sparing |
| red | `#FF6B6B` | no / wrong. Sparing |

Never more than one accent focus on screen at a time.

## Type

A phone held at arm's length: everything is bigger than on YouTube.

- **Display:** `Montserrat`, weight 800, tight tracking (-0.02em). Big numbers 180 to 240px,
  headlines 80 to 110px.
- **Body and labels:** `Inter`, weight 500 to 700. Labels 40 to 48px, small print no smaller than
  32px. A chat bubble's text 40px or more.
- Tabular figures on every number that counts. Both fonts are bundled by HyperFrames.

## Words on screen

Captions carry every spoken word. **On-screen text shows keywords, numbers, and the prompt or
answer being demonstrated, never the spoken sentence again.** Two to six words per label. No
em-dashes, anywhere.

## Motion

- **Reels are faster than tutorials.** Something new every 1 to 2 seconds; nothing still for
  more than about 1.5 seconds.
- The first frame is already interesting: no fade in from black, no logo sting.
- Entrances: 0.35 to 0.6s, `power3.out` or `expo.out`, from y +40 to 80px and opacity 0, or scale
  0.9 to 1. Pops: `back.out(1.4)`. Stagger 0.06 to 0.12s.
- Exits: 0.25 to 0.4s, `power2.in`.
- After an element lands, give it a slow drift (1 to 3 percent scale or 10 to 24px) over the hold.
- Sync to the voice: an element lands **0.1 to 0.2s before** the word that names it.
- The last 0.4s of a scene is settled or exiting. Reels loop: the last frame should cut cleanly
  back to the first.

## Sub-composition contract (HyperFrames)

- File: `compositions/<scene-id>.html`. Everything (style, markup, script) inside `<template>`.
- Root: `<div id="<scene-id>-root" data-composition-id="<scene-id>" data-width="1080"
  data-height="1920">`, styled via `[id="<scene-id>-root"]` (ids start with a digit, so `#id`
  selectors fail). Prefix every other id with `<scene-id>-`. Set fonts on wrappers: a font on the
  root is ignored.
- One `gsap.timeline({ paused: true })`, built synchronously, registered at
  `window.__timelines["<scene-id>"]`. Use `fromTo`, not `from`. No `Math.random` (seed if needed),
  no `Date`, no `repeat: -1`, no CSS animations, no network assets. Animate only opacity,
  transforms, colours, border radius.
- Its timeline length must not exceed the spec's `duration`.

## Sound

Scenes contain no audio. List sound cues in `compositions/<scene-id>.sfx.json` as
`[{"t": 1.20, "name": "pop", "gain": 0.6}]`, times relative to the scene start. Names from the
bundled library only: `chime click-soft click error glitch-1 impact-bass-1 impact-bass-2 key-press
notification ping pop riser sparkle typing whoosh-cinematic whoosh-short whoosh`. The voice is
always on top.
