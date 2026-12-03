# Builder brief: final v5, make the irritation read (target: independent blind QA above 7.5/10)

Do not call the advisor. Work in `final/`. Read `reviews/QA-V4-BLIND.md`, `reviews/QA-V4-CODEX-BLIND.md`,
`reviews/QA-V4-TECH.md` in full first. Load `reel-art`, `reel-expression`, `hand-action`, `hair-wind`,
`continuity-check`, `sound-sfx-comedy`, `sound-mix`.

## Goal
Sourabh: an independent blind QA must score the reel above 7.5/10, and the core story must not change (itchy cut hair
on his face; he hopes the stern barber will dust it off with the brush; the barber dusts his OWN arm and puts it
back; the boy is let down, eyes full of water). Everything from the brush insert onward stays as v4 (it reads), except
the technical fixes below. The OPENING is the problem: blind viewers saw "a calm kid", "bored, tired", not itchy.

## His constraints on the opening (both are true)
- v1's opening (big cross-eyes, balloon cheeks, big frown) was "too much expression".
- v4's opening (tiny twitches, half lids) reads as nothing.
So: PHYSICAL itch reactions at medium size, not big emotional faces. Each reaction readable at 360 px wide and held
at least 8 frames, cause first, then reaction.

## The new opening (about 4 s, then the brush insert)
1. Start with some loose hair already on his face (no slow fill-up from zero).
2. The barber causes it: the scissors alternate open/closed drawings on each snip; his left hand nudges the boy's head
   on a snip (a drawn alternate head-tilt frame, or a small whole-frame camera nudge; never a cut-out part warp).
3. Cause > reaction beats, escalating, snips speeding up (about 1.1 s apart down to about 0.6 s):
   a. a clear tuft falls and lands on his nose tip (tick): nose scrunch with wrinkles + a sniff;
   b. a strand lands at his eye/lashes: a squint and a small head jerk;
   c. under the cape his hand pushes and wriggles toward his face and cannot get out (the cape bulges and shifts,
      drawn frames), shoulders hunch;
   d. a small "pff" blow (lips pushed, not balloon cheeks): one strand visibly flies off, the rest stay;
   e. lips pressed, a defeated little exhale, his eyes slide to picture-left (the brush) > cut to the brush insert.
4. Hair: fewer, bigger LOOSE strands (thin curved lines with a light rim sitting ON the skin: across the nose bridge,
   in the lower lashes, one on the lip, one or two sticking out past the cheek outline), not dense dark hatching that
   reads as dirt or a beard. Thin the hatched cheek/chin patches by about half in EVERY face from the brush onward too,
   keep "lots of hair" as visible strands. Same map everywhere after the opening.
5. Camera: a slow push from the current framing to a tighter face on the blow, then the cut to the brush.
6. Sound: no room bed; snips (speeding up), a tick on the landings that matter, a nasal sniff, a soft "pff", an exhale.
   Free/CC0 foley only. The song (private preview) re-placed by the same musical rules as `final/MUSIC-PREVIEW.md`
   (bar lines, smooth fade-in, the lines landing as before, the ending fade); keep a no-music clean file for Edits.

## Technical fixes from QA-V4-TECH
- Hard cuts (or 3-frame dissolves) at the insert-to-wide and wide-to-close joins (no two heads, no ghost brush).
- Safe zone: lift or rescale the shots so the brush head sits above y 1500 (03W wide, 03c close).
- Keep the pickup smile (Sourabh asked for it; it overrides the old "no smile" line).

## Check, then report
Every changed frame at full size and at 360 px; blind-check the opening faces with Codex ("what does the boy feel and
why?") and fix until it says itchy/irritated by the hair. Output `final/out/final-v5-nomusic-clean.mp4`,
`final/out/preview-sarjo-v5.mp4`, sheet, notes in `final/CHANGES-v5.md`. Reply with one line. Time box about 75 min.
