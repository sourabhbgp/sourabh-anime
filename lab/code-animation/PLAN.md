# Code animation lab (branch `lab/code-animation`)

**First goal (Sourabh, 2026-11-03):** rebuild our yellow-eyed hero in code, as close to the master face as we can,
then see how far he can move: speak, blink, move, wave, shake hands, walk. No ChatGPT frames.
Research: `docs/research/code-animation-threejs.md`. Read `.claude/skills/anime-motion/` first.

## Why this can work for him in particular

The master face (`brand/characters/lead/master-face-phase2.png`) is flat cel: clean dark outlines, flat colour, one
shadow tone, fixed hex colours (README). That style is made of shapes, so SVG paths can match it far better than a
soft painted look. Once built, every frame is the same boy, which ChatGPT cannot give.

## Where it can fail (say it now)

- Same face is the hard part: if the SVG face is off by a little, it is "another boy". Gate 1 is only that.
- Paper puppet: rigid parts sliding. Rigid pieces with hinge caps (leg-spec.md), soft parts (cheeks, hair, cloth)
  bend by mesh/morph, never slide.
- One view per rig: front rig cannot turn 90 degrees. A side walk needs a side rig drawn from the same sheet.
- Code-drawn hero will be crisp TV cel; he will not match painted ChatGPT rooms. Fine for this lab (plain or
  code-built backgrounds); a mixed reel is a later decision.

## Build: SVG character rig, animated with GSAP, rendered by HyperFrames

- Character = SVG parts in a bone tree (torso > neck > head > hair, brows, eyes, lids, mouth; shoulder > upper arm
  > forearm > hand). Colours from the README hexes. Outlines as separate stroke paths so line weight stays even.
- Faces: eye/lid/brow/mouth shapes as SVG paths morphed with GSAP MorphSVG (free). Mouths A, E, O, M (closed), F,
  rest; Rhubarb Lip Sync times them to a real ElevenLabs line (Chinku temp voice, no new credits).
- Motion: GSAP timelines on the bones, poses on twos, held keys, overlap and follow-through on hair and sleeves.
- Render: HyperFrames composition, 1080x1920, seek-driven (never rAF), strip + phone-size checks before he sees it.
- Three.js only if needed: room depth/camera later, or a 3D toon (VRM) benchmark if the side walk fails in SVG.

## Step 0: the character, split into small problems (each solved and checked alone)

| # | Small problem | Output | Check |
|---|---|---|---|
| 0a | Face shape | SVG outline of head, jaw, ears, neck traced from the master face | Overlay on master face, edges within a few px |
| 0b | Hair | Hair as 6 to 10 separate clumps (so each can sway) | Silhouette matches; gold eye never covered |
| 0c | Eyes | Gold right eye, brown left eye: white, iris, pupil, two shines, upper lid line, lashes | Side by side at phone size |
| 0d | Brows, nose, mouth | Separate paths (they will animate) | Same expression as the master |
| 0e | Colour and shadow | Flat fills from README hexes + one shadow shape per part | Colour pick vs master |
| 0f | Line art | Outline strokes with even weight | Looks hand-inked, not vector-thin |
| 0g | Body | Neck, shoulders, ringer tee (navy, mustard collar) | Fit per README |
| 0h | Rig | Parts grouped in a bone tree with pivot points | Rotating the head does not tear the neck |

Only after 0a to 0h pass does anything move.

## Ladder (one result at a time on a live page with a STATUS line)

| # | Step | Gate |
|---|---|---|
| 1 | **Face still**: SVG head + shoulders next to the master face | Sourabh: "same boy" at phone size |
| 2 | **Speaking**: blink, brows, 6 mouths, small head nod, lip sync one real line (~4 s) | Mouth reads, sync right, face stays on model |
| 3 | **Upper body**: half body front; breath, head tilt WITH shoulders, wave, hand to chin | No rubber arms, hands look like hands (zoom at 2x) |
| 4 | **Handshake**: 3/4 view arm reaching out, hand grip (needs a 3/4 rig) | Hand reads at phone size |
| 5 | **Walk**: side rig from the same sheet, walk cycle per leg-spec.md, camera follows | Feels like anime walking, not a cutout |
| 6 | **Mini scene**: 8 to 10 s, he walks in, stops, says one line, waves | "This moves better than our reels" |

Step 1 decides everything: if the face does not pass in 2 to 3 rounds, we switch the identity to 3D toon (VRM)
instead of polishing SVG forever.

## Folders

- `lab/code-animation/hero/` the rig (parts, bones, colours), one source for every test
- `lab/code-animation/tests/NN-name/` one folder per step (HTML, NOTES.md)
- renders stay local (gitignored); code and notes committed on this branch only
