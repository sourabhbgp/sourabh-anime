# Art brief: the hope beat frames (ep 02), barber B picked

Do not call the advisor. Board = `projects/chhota-sourabh/ep02-barber/board`. Follow `studio/CONTRACT.md`. Load
`reel-art`, `reel-expression`, `continuity-check`, `hand-action`. Read `SHOTS.md` (S03 to S04W, S06, face plan H1 and
on), `STORY.md`, `DIRECTIONS.md` (the "Changes, hope beat" and "Clarity check" sections), `C4-STERN.md`.
Do NOT open `look-test/`.

## Sourabh's picks (2026-11-27)
- **Barber face = option B, "the grey handlebar"** (the middle face in `frames/S0-barber-face.png`): long hard face,
  deep frown lines, heavy-lidded narrow eyes looking down, big curled GREY handlebar moustache, grey hair slicked
  back. He LOOKS stern and scary to a small boy (that is why the boy stays silent) but is never cruel: just absorbed.
- Rules that stand: the brush NEVER touches the boy (finger gap); both irises point at the object where it is drawn
  in that frame; every barber hand connects through forearm and checked sleeve to his body; kada + red thread on the
  LEFT wrist only; the boy's hands stay under the cape; gold eye on picture-left when he faces us.

## Step 1: the plan text (small edits, you do them)
- In `REFS-NEEDED.md` and `SHOTS.md`: C4 = option B (describe him in words once, from the sheet).
- Add the **fear flicker** to S03W and its face rows: his eyes lift slowly up to the barber ("will you?"), he sees
  that stern face (S03G), and in S04W his eyes snap back down to the brush a little fast, brows up, lips sealed
  tighter, a tiny shrink of the shoulders: he would never dare ask THIS man. Then hope again, quieter. Keep it cute,
  not terrified. No em-dashes.

## Step 2: the barber's face ref
`frames/S0-barber-B.png` (add to `S0-REF` in konte.json, kind character, 16:9): option B only, cut from the sheet as
ref 1: front, three-quarter, and the S03G pose (low angle, eyes on the scissors tips, absorbed, snipping), in the
approved shirt with comb and napkin. Same anime style as the boy.

## Step 3: the frames
- Rewrite the S1 cuts in `board/konte.json` to the new shot list in `SHOTS.md`: remove S1-03a, S1-03b, S1-03c;
  add the new ids the director listed (S1-03h1, S1-03h2, S1-03w1, S1-03w2, S1-03g1, S1-04w1, S1-04w2, S1-06c), each
  with secs and its action as cut text, in story order. Delete the removed pngs from `frames/`.
- Draw the new frames. S1-03w1 / S1-03w2 / S1-04w1 / S1-04w2 / S1-07 are one camera (CAM B wide): make them as edits
  of one master wide so the set, chair and brush hold still between them. S1-03g1 is the barber's face from below with
  `frames/S0-shop-E.png` behind him and `frames/S0-barber-B.png` attached.
- Fix S1-04a to start with the brush where S1-03h1 has it, the barber's right hand at normal size connected to his
  sleeve, and a clear gap between the brush and the cape.
- Even out the hair map: on S1-01b, S1-01c, S1-01d, S1-01e remove the horizontal crease lines across the nose bridge
  (they read as wrinkles), clippings as separate short strands like S1-01a. Edit only that.

## Check, then report
Every new or changed frame at full size against the rules above and its SHOTS.md row; up to 2 tries per frame.
One `codex_image.py` job file at a time on this board, `--force` (refs approved in chat; Studio clicks are not
recorded). Append a "Hope beat" section to `board/BOARD-NOTES.md`. Reply with one line when done.
