# Builder brief: final v9 (target: blind panel median above 7.5/10)

Do not call the advisor. Work in `final/` (new folder `final/v9/`, new `build_v9.py`; v7 and v8 files untouched).
Read in full first: `reviews/PANEL-v7-judge1/2/3.md`, `reviews/PANEL-v8-judge1/2/3.md`, `final/CHANGES-v7.md`,
`final/CHANGES-v8.md`, `final/v7-cues.md`, `final/MUSIC-PREVIEW.md`, and the CURRENT DECISIONS block at the top of
`STORY.md`. Load `reel-art`, `reel-expression`, `hand-action`, `continuity-check`, `sound-sfx-comedy`, `sound-mix`.
You may run up to 3 helper agents in herdr panes (advisor off, `--settings '{"advisorModel":""}'`); close them when done.

## Where we stand
v7 panel: 7.0 / 7.0 / 6.5. v8 (v7 + hair look B as an even coat on every face): 6.5 / 6.5 / 6.8. The even coat reads
as **stubble** in motion, so v8 went backwards. All six judges agree on the same four things (below). The core story
does not change: itchy cut hair on his face, he hopes the stern barber will dust it off, the barber picks up the brush
(the boy smiles), dusts his OWN forearm, puts it back in the same spot, the boy looks up at him and back at the brush,
eyes brimming (nothing falling). Song, sounds-only rule (scissors, brush, small foley, no room bed) stay.

## v9 changes (base = v7, not v8)
1. **Hair = loose cut hair, uneven clumps, same amount in every shot.** Go back to v7's drawn strokes, but fewer,
   bigger and darker: 5 to 7 visible clumps and strands (one across the nose bridge, one on the cheek, one on the upper
   lip edge, a few at the brow and lashes, one or two sticking out past the cheek outline), not a texture. They build
   with each snip in the opening and then stay in the SAME places, scaled per shot, so the wides show them as clearly
   as the closes (judge at 360 px). Fix the 0.7 s clump over the eye that reads as a spider or crack, and the 1.3 to
   1.4 s falling hairs that read as crack lines on the face.
2. **One physical itch action in the first 2 s** (replaces the half-lid "bored" look): a nose scrunch and wiggle into
   a near-sneeze, then a try at shaking his head that the barber's palm stops (drawn head-tilt frame and back, the
   hand presses; never a part warp), a small shoulder wriggle under the cape. Medium and cute, held at least 8 frames,
   cause first. Sourabh rejected big faces (v1), so physical, not grotesque.
3. **Hope made obvious, the wide trimmed.** Tighten 4.3 to 5.9 s (the near-still wide) to about 0.8 s, or replace
   part of it with one clear look brush > barber > brush ("please?"). Make the pickup smile a bit bigger (cheeks up,
   chin lifting, offering his face; eyes OPEN).
4. **The betrayal played in steps, on his face, big.** Across the three strokes his face changes: stroke 1 the smile
   still there, eyes following the brush, slight confusion; stroke 2 the smile freezes and slips; stroke 3 the jaw
   drops (a hit: a quick push-in, a small sound). Bring his face large on a phone: cut once to his face close between
   strokes, or reframe so his face is big. New faces are in-place feature edits of the existing held drawings (eyes,
   brows, mouth only), blind-checked. The strokes must still clearly run along the barber's own forearm.
5. **A second laugh at the end, and a shorter tail.** Trim the set-down, look up and look back by about 1 s in total
   (keep each readable). Then the topper: in the last shot the barber cuts on and one snip drops a fresh clump that
   lands right on his nose (clear fall 8 to 10 frames, a dry tick), his brimming eyes cross up at it, deadpan hold,
   hard cut to frame 0 (the loop). If you find a stronger topper that keeps the story (e.g. on stroke 3 the hair from
   the barber's arm showers onto the boy's face), you may use it instead; note why.
6. **The brush reads as a hair duster:** in the brush insert, a few cut hairs on its bristles or the counter around it.
7. Keep every technical fix from v5 to v7 (no two-head dissolves, brush above y 1500, kada LEFT, one brush, the brush
   never touches the boy, safe zones).

## Song and sound
New timing means re-placing the song by the same rules (`MUSIC-PREVIEW.md`): one contiguous stretch, soft start on a
phrase, natural fade at the end; land "aaja pyaare" on the pickup cut and "paas hamaare / kaahe ghabraaye" on the
strokes (shift the song's start point to match the new pickup frame). Add the snip, the push-in hit on stroke 3, the
tick on the topper landing. Make a clean no-music file for Edits and note the song start point.

## Check, then report
Full size and 360 px checks of every new or changed frame; Codex blind checks: opening frames ("what does the boy
feel and why?") until itchy/irritated by cut hair; the wide frame ("what is on his face?") until cut hair; the stroke
frames ("what does the barber brush, and how does the boy feel?"); the last shot ("what just happened to him?").
Run `reel-qa`-style technical checks (black frames, cuts, audio peaks, safe zones). Outputs:
`final/out/preview-sarjo-v9.mp4`, `final/out/final-v9-nomusic-clean.mp4`, sheet, `final/v9-cues.md` (same format as
`v7-cues.md`, for the judges), `final/CHANGES-v9.md`. Reply with one line. Time box about 2 hours.
