# Brief: rebuild the irritation opening as motion (ep 02 final v2)

Do not call the advisor. You build the opening of the final cut again. Work in `final/` (read `final/timing.json`,
the build/mix scripts there, `FINAL-BRIEF.md`). Load `reel-art`, `reel-expression`, `hand-action`, `hair-wind`
(falling hair motion), `continuity-check`, `sound-sfx-comedy`.

## Sourabh's notes on final v1 (2026-11-28)
- "Too much expression in the irritation part. The expression should be LIGHT." (The cross-eyed, puffed-cheek blow and
  big frown are too big here. The big faces belong later, at the pickup and the stunned moment.)
- "The transitions should be smooth" (no hard pops between face drawings).
- "Add in-betweens, motion design: when he moves the scissors, hair is falling on his face. Earlier there are a few
  hairs; after a few cuts the hair on his face keeps increasing; some fall on his lips, some near his eyes. That is
  the irritation." The irritation must BUILD.

## Design (about 5 to 6 s, replaces the current 4.3 s opening; everything after it stays as v1)
- ONE locked plate: the front close of the boy (S1-01 camera), the barber's left hand on his crown and the right hand
  with the scissors. A slow push in over the whole opening.
- The scissors snip 3 or 4 times (open, close: in-between drawings of the scissors hand only, hand-action method:
  in-place edits, tight mattes, the rest of the plate fixed). Each snip = a snip sound.
- After each snip, a few cut hairs FALL from the scissors down onto his face (code-drawn falling strands, slight
  drift and turn, matched to the drawn hair style), and STAY where they land. The face hair builds in 3 or 4 steps:
  start almost clean (a few strands), end at the approved clustered map (`betrayal-test/` master face). Build the
  steps by revealing the clusters of the final map one by one (masks of the full-hair face over the clean face), so
  the final state matches the betrayal shots exactly. Some strands land near his eye, one on his upper lip.
- His reactions, LIGHT and growing: frame 0 neutral, a small blink and nose twitch at the first hairs, a slight
  squint and lips pressed when they land near his eye, a tiny puff of air (small, not cheeks blown) when one lands on
  his lip, then his eyes slide toward the brush (the last beat, into the brush insert). Faces as in-place features
  edits of one face; change between faces inside a blink or with an 8 to 10 frame dissolve, never a pop.
- Then the brush insert as in v1, then the rest of v1 unchanged.
- Sound: room tone, 3 to 4 snips, a soft tick when hair lands, a small breath for the puff.

## Check before you report
Watch at phone size: does the irritation build (few hairs > more > on the eye and lip) and stay light and cute? No set
wobble, the plate fixed outside the mattes, hair never jumps between steps, the final face hair = the betrayal shots.
Blind check on a contact sheet ("describe what happens and how the boy feels, as a viewer"), record in `final/CHECK.md`.
Output `final/out/final-v2-music.mp4` and `final-v2-nomusic.mp4` (re-run the music mix with the new `music_in`).
Reply with one line. Time box about 60 minutes.
