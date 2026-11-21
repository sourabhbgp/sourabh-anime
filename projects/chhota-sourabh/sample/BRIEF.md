# Builder brief: Chhota Sourabh 12-15 s HTML animation sample

Do not call the advisor. You are the builder. Goal: show Sourabh **how much motion we can get from code** (HTML + GSAP,
rendered with HyperFrames) on top of a few flat chibi drawings, so he can judge quality and limits. Short, polished,
alive every second ("everything moves" is a house rule; a still frame under sound is a failure).

Read first: `~/.agents/skills/hyperframes/` (SKILL.md and what it points to for compositions, GSAP and render),
`docs/PIPELINE.md` (render command). Work only inside `projects/chhota-sourabh/sample/`. Do not touch other projects.

## Assets (all in `art/`, flat chibi, thick dark-brown outlines; cut-outs are true RGBA)
- `bg-living.png` 941x1672: empty living room, kitchen doorway on the right, calm top third.
- Kid (992x~1586 RGBA, same scale and framing): `kid-scold-open.png` (finger up, mouth open), `kid-scold-closed.png`
  (finger up, mouth closed), `kid-scold-blink.png` (finger up, eyes closed), `kid-scold-down.png` (pointing down at
  the teddy, mouth open), `kid-caught.png` (looks over shoulder to the right, shocked), `kid-grin.png` (sheepish grin,
  hands behind back).
- `teddy.png` 1254x1254 RGBA: teddy on a blue stool, faces right.
- `mummy-peek.png`, `mummy-smile.png` 940x1672 RGBA: Mummy full body (hand over mouth laughing; then fond smile, hand
  on hip). She should appear IN the kitchen doorway: clip her with a mask to the doorway opening so she reads as
  standing inside/behind the door frame, smaller than the kid (she is further back).

## The beat (about 13 s, 1080x1920, 30 fps)
0.0 Text line pops in, top third, in Latin Hinglish, rounded bold font, white with dark outline or on a soft pill:
    **"Jab Mummy ki daant yaad ho jaaye"**. Room visible, slow camera push the whole time (scale 1.0 to ~1.08).
0.3 Kid (left-centre, ~40 % of frame height, feet on the floor line) faces the teddy (left). Scolding: alternate
    scold-open / scold-closed for a mouth flap (~8 swaps a second while "speaking"), switch to scold-down and back for
    finger wags, small body bob and squash-stretch on each wag, one blink (swap to blink for 3 frames).
    A comic speech bubble pops with his lines, one after another: "Kitni baar bola hai!" then "Ek baar mein sunte kyun nahi?"
    Teddy does a tiny guilty wobble.
~6.5 A little "?" or "!" pop near the doorway; Mummy slides into the doorway (mummy-peek), small whoosh.
~7.3 Kid hard-swaps to kid-caught with a small jump (squash on landing), sweat-drop pop drawn in SVG/CSS (not on his
    face, beside his head), quick camera punch-in towards the two of them, the teddy tips over sideways (rotate on its
    stool corner) with a soft pop.
~9.5 Kid swaps to kid-grin, little side-to-side sway, rosy "hehe"; Mummy swaps to mummy-smile.
~11 Second text line replaces the first: **"Bilkul Mummy pe gaya hai"**. Small hearts or sparkles float, then a soft
    ease-out hold to ~13 s.
Exact timing is yours; keep it snappy and readable at phone size. Small parallax: background moves a little slower
than the characters during the camera moves.

## Sound
A light playful instrumental bed (free, CC BY or CC0: search the repo first, e.g. `brand/music/`, other projects'
media; if you download one, note title, author, licence and URL in `CREDITS.md`). SFX from
`~/.agents/skills/media-use/audio/assets/sfx/` (pop, whoosh, sparkle, impact). No voice. Mix around -14 LUFS, music
ducked a little under the bubble pops.

## Deliver
- `out/sample-v1.mp4` (render with HyperFrames, high quality), plus 6 frame grabs `out/frames/*.png` at key moments.
- `NOTES.md`: what code did vs what drawings did, what was hard, what looked fake, honest limits you noticed, and
  how long each step took.
Check your own render frame by frame before you stop (kid never jumps position between pose swaps except on purpose,
Mummy only inside the doorway, nothing cut off, text readable, no blank or frozen moments). Fix and re-render once if
needed, then stop.
