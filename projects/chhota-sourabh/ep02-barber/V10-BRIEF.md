# Builder brief: final v10 (target: blind panel median above 7.5/10)

Do not call the advisor. Base = v9. Work in `final/` (new `final/v10/`, new `build_v10.py`; earlier versions untouched).
Read in full first: `reviews/PANEL-v9-judge1/2/3.md`, `final/CHANGES-v9.md`, `final/v9-cues.md`, `V9-BRIEF.md`,
`final/MUSIC-PREVIEW.md`, the CURRENT DECISIONS block at the top of `STORY.md`. Load `reel-art`, `reel-expression`,
`hand-action`, `continuity-check`, `sound-sfx-comedy`, `sound-mix`. Up to 3 helper agents in herdr panes (advisor off,
`--settings '{"advisorModel":""}'`); close them when done.

## Where we stand
v9 panel: 7.6 / 7.0 / 7.0 (median 7.0; v7 was 7.0, v8 6.5). The steps worked. All three say the same thing: the ending
lands as "aww", not a second laugh, and the barber is "furniture" at the punchline. Core story unchanged, song and
sounds-only rule unchanged. Fix in this order (1 is a plain error and the cheapest gain).

## v10 changes
1. **Hair missing on the pickup smile (shot A, about 6.5 to 7.4 s).** The smile drawing has a clean face. Put the same
   clump map on it, every frame of A. Then check EVERY face frame of the reel for the same map (a strip of one frame
   per face state at 360 px); no shot may look already cleaned.
2. **The barber reacts to his own arm during the strokes (shot B).** While the boy's face falls, the barber enjoys it:
   eyes half closed, a tiny satisfied look at his forearm, or a small proud nod / a puff of breath on the arm on
   stroke 3. He stays stern toward the boy and never looks at him. In-place feature edits of the barber's face only.
3. **One swept hair lands on the boy in shot B.** Of the specks flying off the forearm, make one drift onto the boy's
   face (or nose) on stroke 2 or 3; he flinches (a blink). The brush itself still never touches the boy.
4. **Bigger reaction faces in B.** His face is about a quarter of the frame width there: reframe or cut once to his face
   close so stroke 1's confusion and the jaw drop read at phone size; hold the jaw-drop face a bit longer (about 0.3 s
   more), closer.
5. **The ending: a real second laugh that pays off the sneeze.** Trim one of C/D/E (about 0.5 s). In the last shot the
   fresh clump falls slower (about 0.5 s, his eyes follow it down), lands on his nose tip, his pupils clearly pull in
   to the nose tip (a true cross-eyed deadpan, readable at 360 px), one nose twitch, then the near-sneeze face from the
   opening starts building (nostrils flare, eyes squeeze) and HARD CUT to frame 0 on the inhale (the loop opens on his
   face; no sneeze shown). Brimming eyes stay through the cross-eye.
6. **Tighten the middle (3.1 to 5.8 s) and keep the itch alive.** Brush insert a few frames shorter, with one cut hair
   dropping onto the counter (it moves). Fix the continuity: the brush insert background must match the wide (the same
   wall/counter, not an open shutter and street). In the wide/stare give him one small nose twitch. The "please?" glance
   up at the barber must read at phone size: a close of it, or cut it and go brush > close stare.
7. **Clumps read as hair, not marks:** finer strands with loose tapered ends and a light rim, especially the one on the
   nose bridge; the brow clump must not read as a bushy eyebrow. Still visible clumps (not a coat, not stubble).
8. Small: the barber's flat hand resting on the cape at the boy's lap (about 5.8 and 10.5 s) looks odd: move it to his
   crown/shoulder or out of frame. The opening scissors visibly open and close on each snip. Stroke 2's brush sound
   level matched to strokes 1 and 3. Remove the two faint crease lines over the closed eyes on the sneeze drawing.
9. Keep every technical fix (no two-head dissolves, brush above y 1500, kada LEFT, one brush, safe zones).

## Song and sound
Re-place the song for the new timing by the same rules: one contiguous stretch, the reel opens on "Sar jo tera
chakraaye", "aaja pyaare" on the pickup, "paas hamaare" on stroke 1, "kaahe ghabraaye" on stroke 3, natural fade at the
end. Add a small whoosh for the slow clump fall, a tick on its landing, a nasal inhale on the sneeze build that the
hard cut chops. Clean no-music file for Edits with the song start point noted.

## Check, then report
Full size and 360 px checks of every new or changed frame. Codex blind checks: the smile frame ("is his face clean or
covered?"), stroke frames ("what does the barber do and how does each feel?"), the last shot ("what happens and what is
about to happen?"). Technical checks as in v9. Outputs: `final/out/preview-sarjo-v10.mp4`,
`final/out/final-v10-nomusic-clean.mp4`, sheet, `final/v10-cues.md` (same format), `final/CHANGES-v10.md`.
Reply with one line. Time box about 90 minutes.
