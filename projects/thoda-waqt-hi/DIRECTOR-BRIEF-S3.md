# Director brief: Thoda Waqt Scene 3 (passing days, uneven healing), story to sequences

You are the director (worker agent). Never call the advisor; if stuck, report and stop. Do not commit. Plan and write
files only; you do NOT generate images (an art agent draws from your plan). Load `reel-direction`, `reel-expression`,
`continuity-check`, `studio` first. Read `LEARNINGS.md` all, and `DIRECTOR-BRIEF-S2.md` (the same process; this brief
only lists what is different).

## The scene

`script.md` Scene 3 (Hindi and English), 1:07 to 1:47, about 40 s, six small beats on different days:
3A food (afternoon, Mother: "Eat a little, son" / him: "Okay, Mum. Leave it there"), 3B an old voice message
(night, alone, he stops it midway), 3C first tea-stall visit (friends; one slides a cup: "Keep coming. You don't have
to talk if you don't feel like it"), 3D a small smile (another day, same friends; smaller than the final laughter),
3E another difficult night (a memory returns, eyes fill, he bows his head and cries again; stay long enough),
3F back with his friends (quiet, but he keeps returning). His lines stay word for word; any change is a proposal.

Scene 2 ends on `board/frames/S2-16c.png` (his head on her shoulder, her hand on his head); Scene 3 dissolves from it.

## What is different from Scene 2 (plan it now)

1. **Time must read without words.** Each beat is a different day or time: make the light, the clothes and small set
   changes say it (afternoon sun / night lamp / day at the stall), with a clean join between beats (dissolves only
   where time passes; that is their meaning here).
2. **Characters and places to approve FIRST (Studio gate, mandatory):** list every new one, with a full note each,
   as ref slots in the refs cut `S0-REF` of `board/konte.json` with `"scenes": ["S3"]` (format `studio/CONTRACT.md`
   "Characters and places"). Expected: one or two FRIENDS (about 20 to 22, Bengaluru, clearly different from each
   other and from him; ordinary, warm; no names on screen), the TEA STALL (a real Bengaluru roadside tea stall:
   counter, glasses/cups, a bench, a small street; one style with the rest), its owner only if seen; him in day
   clothes for the passing days (the story may change his outfit: say what he wears per beat and why; keep his face
   and build = `refs/lead-s2-master.png` and `brand/characters/lead/body.png`); the bedroom at afternoon and at night
   (variants of the approved bedroom refs `board/frames/S0-bedroom*.png`, same room); props that carry a beat (the
   food plate, his phone and its voice-message screen: OUR OWN design, no real app UI, no name or number on it).
   Mother = the approved Scene 2 Mother (no new ref unless her clothes change).
3. **One master per character** (S2 lesson: the lead drifted for hours until one approved master was used), a written
   **camera map** per place like `board/S2-CAMERAS.md` (what is behind the characters per camera; nothing appears that
   the camera could not see), placement from a floor plan, natural crops, no symmetric poses.
4. **No near-duplicate frames** (he dropped S2-15 and S2-16d/e as "the same type"): every frame must show a new
   action or a new feeling. Fewer, longer shots; about 8 to 14 cuts for 40 s; inserts only when they carry an action.
5. **Feelings:** he is strong (holds it in; the 3E cry is real but quiet); Mother never adds guilt; the friends never
   lecture; the smile in 3D is small. Faces: plan each with the reel-expression recipe.

## Files

- `board/S3-PLAN.md` (the beats in plain lines, time per beat), `board/S3-SECTIONS.md` (one sequence image per beat
  or block, 4 to 9 panels, the panel list for the art agent), `board/S3-CAMERAS.md`, a Scene 3 section in
  `board/DETAILS.md` (floor plans: bedroom reused, tea stall new; light per beat; wardrobe per beat).
- The cuts in `board/konte-S3-full.json` (cuts `S3-..`, panels with `img: frames/S3-xx.png`). Add ONLY the ref slots
  to `board/konte.json` now; frame slots are added per batch later.

## Report

Under 12 lines: proposed story changes (if any), the refs to approve (names, one line each), cut and section count,
files written. Then stop. The orchestrator shows Sourabh the characters and places in plain words before any drawing.
