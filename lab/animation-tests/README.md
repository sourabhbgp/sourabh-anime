# Animation tests (session six, 2026-09-28)

Can our cartoon characters talk, blink, gesture and walk with free tools, rendered in our own
HyperFrames pipeline? Summary and research: `docs/research/animation/README.md`. Not finalized: no method passed. (Lip flap was later adopted, 2026-09-30: see `lab/lip-flap/`.)

All clips use one Chinku line (`voice/line.txt`, romanized in `voice/line-roman.txt`), made with
`tools/eleven_timed.py` (ElevenLabs `with-timestamps`, eleven_v3 works: per-character timings).

## Clips (`clips/`)

| Clip | What it tests | How |
|---|---|---|
| `1-scene-lipsync-eleven-hybrid.mp4` | Animate a finished reel-one panel (no new art) | Head layer cut from the painting, drawn mouths over a skin patch, eyelid blinks, nods, push-in |
| `1-scene-lipsync-rhubarb-hybrid.mp4` | Same, mouth timing from Rhubarb instead | Only the cue source differs |
| `2-parts-puppet-talk.mp4` | Cut-out puppet from a ChatGPT parts sheet | Head, torso, arms, legs as layers; "stop" hand gesture swap, phone arm, breathing, nods, blinks, lip sync |
| `3-walk-and-talk.mp4` | Side-view walk with lip sync | Walk parts sheet (thigh, shin+foot, arms per side), knee bends, foot planted on the floor, room scrolls behind |

`clips/old/` holds the first lip-sync try (Sourabh: "does not match"). Measured cause: the painted
grin was the rest mouth (looked open in pauses) and most speech got the thin shape. Fix: the mouth
opening follows loudness per frame; the letter timings only pick the shape (round, closed, wide),
held on twos, one frame ahead of the sound. Mouth-vs-audio correlation went 0.53 to 0.68.

## Pipeline pieces (`tools/`)

- `eleven_timed.py`: one line with character timings.
- `visemes.py`: mouth cues from ElevenLabs timings (Hindi letter table, as code points) or Rhubarb
  (`tools/Rhubarb-Lip-Sync-1.14.0-macOS`, gitignored, runs under Rosetta), plus the loudness hybrid.
- `cut_parts.py`: parts sheet on flat magenta to transparent PNGs (despill, contact sheet).
- `build_talk.py`: fills a clip's `template.tpl` with mouths and cues, writes `index.html`.

## Art (`art/`, local only: art, clip assets and MP4s are gitignored)

ChatGPT chat "Create Character Sheet" (brand/characters/README.md link). Prompts that worked: a
"cut-out PUPPET PARTS SHEET ... flat solid pure magenta background (#FF00FF) ... nothing touching",
front view and side-view walk parts, and a flat side-on living-room background (16:9).

## Not tested

LivePortrait + JoyVASA and paid tools: not tested. Sourabh rejected all three approaches above (2026-09-28).
Godot walk: skipped, the GSAP walk works with rigid parts.
