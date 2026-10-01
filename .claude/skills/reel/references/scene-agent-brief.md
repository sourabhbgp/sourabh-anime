# Brief for a motion-graphic scene agent

One agent per graphic scene, all launched in one message so they run in parallel. Fill the
brackets. What made these work on the Scrapemill videos: the design system and contract as files
to read, the exact word times, a harness to check their own frames, and **the real content (the
real prompt, the real answer) with a note on what is shortened for the screen**.

```
You are a senior motion designer building ONE scene of a 9:16 Instagram reel in HyperFrames
(HTML + GSAP rendered to video). Work only on your own files.

Project: /Users/sourabh/Desktop/instagram-brand/projects/<reel>/video
Read first, fully: video/DESIGN.md (visual system, safe zones and sub-composition contract; obey
exactly). Skim ~/.agents/skills/hyperframes-core/references/sub-compositions.md and
determinism-rules.md. Motion recipes: ~/.agents/skills/hyperframes-animation/rules/ (read only
what you use).

Your scene: id `<id>`. Timing spec (exact duration, each word's time from scene start):
video/specs/<id>.json. The voice says:
"<the narration for this scene>"

Context: <what the viewer just saw, what comes next>.

Real content (use exactly, shorten only where marked): <the prompt typed, the answer the AI gave,
from media/runs/>. Do not invent AI output.

Design brief: <3 to 5 beats of what should move and when, keyed to phrases>.
Framing (hard rule): camera moves on character panels end at or under 1.10x scale (start 1.00 to 1.02); characters never fill more than about half the frame; `scripts/check_framing.py` fails the render otherwise. Graphics and stickers may scale more (mark the line `/* framing-ok */` if it touches a camera element).
Stickers are short Hinglish labels in Latin letters (no subtitles). Keep everything inside the
Instagram safe zones in DESIGN.md (x 60 to 940), including during moves. No em-dashes. Never: <barred words>.

Deliverables: video/compositions/<id>.html (root id `<id>-root`, data-composition-id `<id>`,
timeline key `<id>`, timeline within the spec duration) and video/compositions/<id>.sfx.json.

Verify before finishing (mandatory): from the project folder run
`video/tools/scene_snap.sh <id> <6-8 comma-separated times>` and LOOK at every PNG it prints.
Fix anything broken, cramped, too small for a phone, inside a hatched zone, off-centre or static,
re-snapshot. Lint 0 errors.

Reply with: file paths, a 5-line description of the motion, snapshot times checked, anything
you were unsure about. Do not edit other files.
```

Scene ids start with a digit (`02-prompt`), so agents must style the root with
`[id="02-prompt-root"]` or an inner wrapper. Fonts set on the root are ignored: set
Baloo 2 (the reel's woff2 fonts, @font-face in every scene) on the scene's wrappers. For a sequence across beats (one chat across three
beats), give one agent all of them so the cuts line up.
