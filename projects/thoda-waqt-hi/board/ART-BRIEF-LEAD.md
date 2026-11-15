# Art brief: the lead's two refs (Thoda Waqt, step 1 Characters and places)

Follow `studio/CONTRACT.md`. Board: `projects/thoda-waqt-hi/board`. Load `reel-art` and `reel-expression` first.
Generate with `scripts/codex_image.py` (jobs file in `projects/thoda-waqt-hi/board/work/`, `"board"` set, `out` = the
slot, a one-line `note`, aspect 16:9, `--force` for S0-lead-wet because its slot holds an old version).

## The only references allowed (read `brand/characters/lead/README.md` first)
- `brand/characters/lead/master-face.png` (THE face, phase 2), `brand/characters/lead/faces/01.png` (front),
  `03.png` or `06.png` (three-quarter), `09.png` (back), `05.png` (head bowed), `body.png` (THE approved build and outfit).
- NEVER: anything in `lead-phase1-archive`, `projects/thoda-waqt-hi/refs/lead-sheet-C.png`, film 02 art, or the old
  S0-lead-wet frame (it was drawn from the wrong, younger lead).

## The lead
Phase 2 face exactly: reads 19 to 20, wider jaw (not a pointed V chin), messy spiky jet-black hair with one strand
between the eyes, gold eye = his right eye = LEFT of the picture, brown on the right. Average build, no muscle
definition, BUT shoulders a little broader than body-v3 (Sourabh: "his shoulders are a little thin"): a normal young
man's shoulder width, the tee sitting square on the shoulders, neck in proportion. Navy oversized ringer tee with
mustard collar and cuffs (sleeves just above the elbow), black shorts just above the knee, white flip-flops. No
birthmark, no symbols, no glow. Style: clean ink, flat cel colour, one shadow tone, like the face set.

## Two pictures (16:9 sheets, plain light neutral background, no text)
1. `S0-lead` "Him": dry. Full body front, three-quarter, back (same height, same scale), plus a large head-and-
   shoulders front close on the right. Calm neutral face with his small half smile.
2. `S0-lead-wet` "Him, soaked" (Scene 1 rain, Scene 2 next morning): the same sheet, everything soaked: tee dark
   and clinging a little at the shoulders, hair heavy and flattened by rain with wet strands, skin with a wet sheen,
   drips at the hem and fingers, flip-flops wet. Face quietly heartbroken (like faces/30). The close on the right: head
   bowed (like faces/05), the wet fringe falling over his eyes. No falling rain drawn, no tears needed.

Check each at full size before it counts: face is phase 2 (compare with master-face.png side by side), eyes on the
right sides, shoulders broader than body-v3, outfit, hands (five fingers). A failure: fix once with a fresh job from
the refs above only. Report: `node studio/cli.mjs agent projects/thoda-waqt-hi/board drawer-lead "<doing>"`.
Reply with one line when both have landed (and quota used_percent from the log). No em-dashes.
