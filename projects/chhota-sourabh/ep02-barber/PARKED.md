# Ep 02 barber brush: PARKED (Sourabh, 2026-12-03)

His call: "it is hard to convey the feelings of what I wanted to show; maybe later." Not posted.

## The idea (his)
Copy of the Turkish barber reel (`reference/ref-reel.mp4`): cut hair on a 4-year-old's face (Chhota Sourabh, KC-6), he
hopes the stern barber (B, grey handlebar moustache) will dust it off with the neck brush; the barber dusts his OWN
forearm and puts it back; the boy looks up, back at the brush, eyes brimming. Silent, "Sar Jo Tera Chakraye" (Pyaasa)
from frame 0, only scissors and brush sounds. Last ending (approved 2026-11-28): a sneeze blows the hair onto the
barber's freshly dusted forearm, his smug face drops, he reaches for the brush again, loop.

## Where it stopped
Blind 3-judge panel (`QA-PANEL-TEMPLATE.md`, median), gate > 7.5: v7 7.0, v8 6.5, v9 7.0 (one judge 7.6), v10 7.0,
v11 6.8. Kept: `final/out/preview-sarjo-v9.mp4`, `preview-sarjo-v11.mp4` (+ clean no-music files, sheets, mixes);
judge reports `reviews/PANEL-v*-judge*.md`; briefs `V5..V11-BRIEF.md`; build scripts `final/build_v*.py`.

## Why it plateaued at 7 (what a restart must fix first)
1. **One boy, one face.** Frames came from different drawings and edits; judges saw "five different boys". Draw every
   boy shot from ONE master face before any motion.
2. **Hair must read as cut hair in motion.** Still-frame blind checks passed but video judges saw stubble or marks.
   Loose clumps that visibly fall and build; same amount in wides.
3. **The barber's arm** is drawn hairy, so "hair back on his arm" does not read: smooth arm, landed hair = the boy's dark
   clumps.
4. **The second laugh** (the sneeze) needs time and size: a thick cloud travelling 6 to 8 frames, 0.8 s holds.

## Deleted 2026-12-03
All rendered frame dumps (`render*`, `frames*`, `pre`, `frames-post`; rebuildable from the scripts), every superseded
MP4/WAV (step 1 v1-v3, betrayal tests, final v1-v8 and v10), `board/studio/versions`. 14 GB > 1.3 GB.
Media on HF: `MEDIA.json` here; `.venv-voice/bin/python scripts/media.py pull projects/chhota-sourabh/ep02-barber`.
