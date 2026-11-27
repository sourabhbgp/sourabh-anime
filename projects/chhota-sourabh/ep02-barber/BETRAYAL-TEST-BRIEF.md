# Test brief: the betrayal beat in motion (about 4 s), ep 02

Do not call the advisor. You build one short test clip. Sourabh: step 1 (stills + dissolves) failed: "people will not
even understand what this video is about". The joke is motion. This test decides whether the reel can work: if this
4 s does not read and make him laugh on its own, the project is parked. Time box: about 60 minutes, then show
whatever you have with an honest verdict.

Load skills: `hand-action` (follow its method: ONE locked plate, only the limb and brush change, tight mattes,
motion guide sheet, in-place edits), `reel-art`, `continuity-check`, `hair-wind` only if useful for falling hair.
Never animate faces with a video model; faces stay the held board drawings (cuts or a blink-time swap).

## Inputs
`board/frames/S1-04Wr1.png` (boy looks at the brush in front of him, barber cutting), `S1-04Wr2.png` (barber bent,
brush in his hand), `S1-05r1.png` (barber upright apart, dusting his OWN left forearm, boy stunned),
`S1-06r1.png` (stunned close). `step1/build.py`, `step1/timing.json`, `step1/mix.py` for sound. Story: `STORY.md`.

## The beat to animate (about 4 s)
1. (about 1.2 s, plate S1-04Wr2 or S1-04Wr1) the barber's hand goes to the brush on the counter in front of the boy and
   lifts it; the boy's face held (eyes wide, hope).
2. (about 2.2 s, plate S1-05r1) THREE clear strokes of the brush along the barber's own LEFT forearm, elbow to wrist,
   cut hair flying OFF the arm and falling to the floor with each stroke; the boy's face held stunned (mouth open).
   The strokes must read at phone size: big enough travel, a little speed blur or smear, hair bits visibly leaving.
3. (about 1 s) hard cut to S1-06r1, the stunned close, held with a tiny push.
Sound: 3 soft brush strokes synced on the contacts, a few hair-fall ticks, room tone; no music.

## Check before you show
Watch it at phone size (360 px wide) yourself: does a stranger see "he cleaned his OWN arm, not the boy's face"?
No set wobble outside the mattes, no doubled hands, the kada stays on the LEFT wrist, one brush, the brush never
touches the boy. Then a blind check: extract a contact sheet and ask Codex
(`codex exec -m gpt-6-astra -s read-only --skip-git-repo-check --ephemeral -i <sheet> -o <out> "Describe in two
lines what happens in this sequence, as a viewer would." </dev/null`). Put its answer in `betrayal-test/CHECK.md`.

## Output
`betrayal-test/out/betrayal-test.mp4` (1080x1920, 30 fps) and `betrayal-test/NOTES.md` (method, what reads, what does
not, honest verdict). Work only in `betrayal-test/`. Reply with one line.

## ADDENDUM from Sourabh (2026-11-28), the expression arc of this beat (follow it; it overrides "no smile" here)
1. The boy looks at the brush.
2. The barber picks up the brush: the boy thinks "okay, now it's time": a little HAPPY, relief and joy coming onto his
   face (now my face will be cleaned). A small real smile is right HERE.
3. The barber cleans his own hand/forearm with it and puts the brush back in the SAME place on the counter.
4. The boy looks at the barber, then looks back at the brush (the happiness gone).
So the test now runs: pickup (boy happy) > strokes on the barber's arm (boy's happiness drops to stunned) > the brush
put back in the same spot > boy looks up at the barber > boy looks back at the brush. About 6 to 7 s.
Also: MORE cut hair on the boy's face, clearly visible at phone size (thicker, more clippings on nose, cheeks,
forehead, chin; none on the upper lip as a moustache). Do it as in-place face edits on the plates you use.
New face states are in-place edits of the held drawings (features only); blind-check each face ("what does the boy
feel, what is he looking at").

## ADDENDUM 2 (Sourabh): everything BIGGER and more visible
"Make it more expressive: everything should be more visible to the audience." So, for a viewer on a phone:
- Faces pushed further (anime-level, still cute, still the same character): the happy moment clearly happy (cheeks
  up, bright eyes, small open smile), the stunned moment clearly stunned (eyes wide, small pupils, mouth dropped
  open), the look at the barber clearly a look UP at him (head tilts up), the look back at the brush clearly DOWN.
- More cut hair on his face: clearly hair at 360 px wide.
- Big readable actions: the brush strokes travel the full forearm, hair visibly flying off in clumps; the brush put
  back with a clear set-down.
- Framing: the boy's face and the action large in frame; push in on the face for each reaction.
