---
name: reel-expression
description: Use when a reel panel shows a face or an emotional body pose: writing the face recipe and ChatGPT wording for any face panel or face sheet before drawing, reviewing a batch of frames for expression (does the feeling read at phone size), or when a face reads wrong (tired instead of hopeful, cheerful or angry instead of careless, smirk instead of apology), looks the wrong age, shows tears where none are allowed, shows a stroke wrongly, has a head too big after a paste, repeats the same face across beats, or mismatches the other character's drawing style.
---

# Reel expression (faces and bodies that read)

One job: the intended feeling must read on a phone in under a second. Our failures on reel eight (`TEST.md`) were all
faces that were "fine" at full size to an agent that was also checking hands, props and continuity. This skill does
faces only. Research and sources: `REFERENCE.md`. Image packing, uploads and the proportion rule live in `reel-art`;
framing and angles in `reel-direction`; render QA in `reel-qa`. Do not restate them, apply them.

**Principles.** Thought first, then face, then body (Ed Hooks). Brows carry the feeling, the mouth carries the volume,
the lids carry the energy. One feeling, one gaze, one hand action per panel. Small and held beats big. Face matches the
voice take's intensity (listen first). Words for ChatGPT are body parts, never labels ("sad" draws tears).

## Mode A: brief (before any face is drawn)

Write one row per face panel, keyed by cut id, in the board's face plan (e.g. `board/reviews/expressions-<scene>.md`):

| Cut | Thought (one line) | Feeling, intensity 1-3 | Recipe row | Master face to attach | Voice take | ChatGPT wording |
|---|---|---|---|---|---|---|

- Check the arc first: neighbouring cuts that need different feelings get different recipes (no copy-paste face).
- Attach the approved master face that is closest (e.g. `refs/MUMMY-ILL-MASTER-faces.png` cell 1 to 8), never a panel
  with the old or wrong face (`reel-art` uploads rule).
- Pack faces 6 to 8 per sheet (`reel-art`), but every new emotional beat is a full panel, not a head patch; a change
  inside a held shot is a feature paste on the locked base (below).
- One face reference for every shot of a character, e.g. reel eight Mummy = `board/chatgpt/s8-final/S8-06-face.png`;
  only size, angle, light and expression change PROVEN (2026-11-09: the older Scene 1 face looked "very odd").
- Append the guards to every prompt: **tears line** as the face plan says: either the tears wanted (rows below) or "eyes dry, no tears,
  no wet streaks or shine on the cheeks" (unstated, ChatGPT adds tears to sad faces on its own), the **age line** and, for a stroke, the **stroke line**.

## Changes inside a shot (reel eight, 2026-11-09; detail in `REFERENCE.md` section 7)

- **Head locked, features only:** head, hair and body stay one base drawing per shot; only the eyes, brows and mouth
  region is pasted (registered, 6 to 10 frame dissolves), plus natural blinks and about 2 s holds per feeling. Whole-head
  in-between swaps popped "like a bulb blinking" (Scene 1 v2, 5/10). PROVEN
- **No drawn startles:** a squeeze blink plus shoulder jolt never looked smooth; she lowers her eyes into hurt instead.
  Do not propose a startle unless he asks. PROVEN (Scene 1 v3.2)
- **A hopeful smile on a sick mother stays tiny:** any more reads "a little happy" in a sad beat. PROVEN

## Emotion recipe table

Brows = inner ends unless said. "Lids" = upper lid. PROVEN = caught or approved by Sourabh; GUESS = research only.

| Emotion | Brows | Eyes, lids | Mouth | Head | Body, hands | Wrong reading, and the guard |
|---|---|---|---|---|---|---|
| Pleading | up hard, together | wide, on him, wet-free | open mid-word, lips working | lifted toward him | hand reaching, wrist weak | fear: no wide whites all round, no stretched mouth |
| Hurt | up, together | open, then drop away | closed, corners down, chin up | still, small | hand stops mid-move | anger or reproach: brows never DOWN, no hard stare; her hurt looks away (Mummy never adds guilt) |
| Holding back hurt | up, together, trembling | blinking, fixed on a point | lips pressed (AU24), chin pushed up (AU17) | slightly down | hands still, gripping | crying: dry eyes, mouth shut PROVEN (master 3) |
| Ashamed | up a little | down, lids heavy | lips pressed, no smile | down, turned aside | shoulders in, hand to chest or hidden | sad only: add gaze aversion + head down PROVEN (S1-08a) |
| Lost, unheard | lifted, slack | unfocused, past him | slightly open, slack | resting on pillow | arm limp | sleepy: eyes OPEN, iris fully visible PROVEN (master 2) |
| Exhausted, defeated | low, slack | half shut, dull | open, exhale | sunk back | everything limp | asleep: one eye line visible |
| Quiet crying | up, together | open, slowly welling, one small tear per eye | corners down, chin quiver | down | hand near face | sobbing: no squeezed eyes, mouth closed or small PROVEN (reel eight S4 cry) |
| Apologetic half smile | inner ends UP | lowered, not on him | lips pressed, ONE corner up a little | down, to good side | small, still | contempt (unilateral AU14): all three of brows up, lips pressed, eyes down PROVEN |
| Real small smile | relaxed | lower lid pushed up, eye crinkle (AU6) | both corners up, soft | level | open | polite: needs the eye crinkle |
| Hope (weak) | up, softly | open, eyes up to him, lids NOT heavy | closed, one corner lifting | lifted off pillow | hand starting to reach | tired: lids high, iris top visible PROVEN (S1-05c) |
| Careless, half-listening | level, slack | half-lowered but iris visible, on phone | loose, flat, may be open for a loud word | quarter turn to her | body angled to door, phone up | cheerful (smile, shut eyes) or angry (knit) PROVEN (S1-11b, S1-07) |
| Mildly irritated | slightly together | narrowed | pressed, one corner tight, sigh | tilted back | hand on hip | scolding: no point, no teeth |
| Impatient | level or one up | glance at door or phone | short exhale, pressed | turned away | weight on door-side foot, tapping | angry: brows not lowered hard |
| Guilt, realisation | up, together, rising | widening, frozen on the object | lips part, then press | stops mid-turn | hand stops, drops | fear or surprise: keep it small, no gasp |
| Silent tears | up | open, still, one wet line | closed, steady | still | still | sobbing: no squeeze, no mouth open |
| Sleeping peacefully | smooth, level | closed, lash line curved down | closed, soft | resting | loose | dead or ill: soft colour, a slight smile line |
| Surprised joy | up, both ends | wide, bright, lower lid up | open smile, teeth ok | lifts | hands up or to mouth | fear: the smile and cheek lift must show |

Mixed feelings (smile with sad eyes): the smile wins at phone size (a smiling mouth makes eyes read happy, research),
so keep the mouth SMALL and closed and push the sad brows harder than you think.

**Tears (reel 13, 2026-12-02).** Tears only where the story (or the copied reference) has them, never added to the
shots around them (S3-05/06 were set back to dry eyes). Crying = wet glistening eyes and tear lines ONLY: write "no red
rims, no red under the eyes, no blush" in every crying prompt and check for red before he sees it (it read as a rash).
**Forced smile with wet eyes** (the child hiding hurt from his blind mother, S3-04): the voice is light, the eyes tell
the truth. Tears fill the lower lids over about 1.5 s (fade from the dry plate to the wet one), the smile stays small
and closed, the eyes stay wet through it. PROVEN (approved 2026-12-02).

**The lead (yellow-eyed Sourabh).** Strong and honest: guilt is a flicker in the eyes and a small honest half smile.
Never cocky (smirk, chin up, one brow raised, leaning back) and never weak (bowed head, hunched shoulders, fidgeting
hands) PROVEN (2026-10-28).
**Hidden face.** Only by framing: head out of frame, from behind, an object in front. A shadowed, blurred or blank face
is a FAIL PROVEN (2026-10-27).

**Anime marks.** Sweat drops, blush lines, veins, sparkle highlights are comedy shorthand: never in a sad story. Fewer,
smaller eye highlights read serious and tired; big double highlights read young and cute (avoid on a sick mother).

## Stroke face (central facial palsy)

Lower face only, one side. Mouth corner lower and slack, the smile line (nasolabial fold) beside it flat while the other
shows, cheek hanging slightly, lips not quite closed at that corner (tiny dark gap). **Forehead, both brows and both
eyelids move normally and evenly**: a shut or drooping eye is Bell's palsy, not stroke PROVEN (r4). Voluntary or polite
smile lifts only the good side; a real felt smile may lift both. Body: the paralysed arm curled to the chest, always.
Paste: "the RIGHT side of her lower face is weak (picture-left when she faces us): right mouth corner sits lower and
slack, the smile line beside it is flat while the left one shows, right cheek hangs slightly, lips not quite closed at
the right corner; forehead and both eyebrows move normally, both eyes open the same, upper eyelids even; right arm curled
and still against her chest." If the droop does not read at phone size, exaggerate the MOUTH (deeper corner, darker gap),
never the eye.

## Age

Age reads from face length, cheek volume, jaw and hair, not from wrinkle count. Too many lines = 60+; big eyes, tiny
nose, smooth round face = 25 to 35 PROVEN (reel eight, both rejected).
- **About 25:** round soft cheeks, defined jaw, big highlights, no lines.
- **About 45 (Mummy):** face a little longer and fuller at the jaw, soft cheeks, realistic (not anime-big) eyes, fine
  lines only at the eye corners and one soft smile line, a few grey strands at the temples, small bindi, dark circles if
  ill. Line: "about 45 to 48, round soft face, smooth forehead, only fine lines, realistic eye size".
- **About 65 (Nani):** longer thinner face, hollow under the cheekbone, loose neck skin, deeper folds, white hair.
- Ill is not old: show illness with pale skin, dark circles, dry lips, limp body, never with extra wrinkles PROVEN.

## Mode B: review (only when Sourabh asks; by default he approves frames himself, 2026-11-03)

You did not draw it. For every face, in order:
1. **Read the intent:** the face plan row, the line, the voice take.
2. **Full size:** brows, lids, iris, mouth corners, chin, the stroke side, tears or wet shine (zoom: wet marks vanish
   at phone size, so only this pass catches them).
3. **Phone size:** downscale each panel to 1/8 (1672 px tall to about 209):
   `python3 .claude/skills/reel-expression/scripts/face_check.py phone <out.png> <panels...>`. A face SHEET is tested
   per cell, at the size the face will have in its frame, never as a whole sheet. Name the feeling you see BEFORE
   re-reading the intent. Half-lowered lids read as closed at this size; a one-corner smile reads as a smirk; a faint
   droop vanishes. Tears must match the face plan: tears where it has none (or none where it has them) FAIL.
4. **Grade:** PASS (reads as intended at phone size), WEAK (reads at full size only, or reads as a neighbour emotion),
   FAIL (reads as another feeling, wrong age, tears not in the plan, wrong stroke, wrong style).
5. **Same person, same size:** compare with the approved master and with the same character in the cuts before and
   after. Measure in pixels: crown-to-chin and eye-to-chin within 10% of the neighbour cut; head about a third of shoulder
   width; a pasted head that turned more frontal or gained hair volume reads bigger even at the same height (WEAK).
   Measure with `face_check.py pair <out> <old> <new> x0,y0,x1,y1` (gridded crops), never by eye on a contact sheet.
   Same drawing style as the other characters (ink outline, flat cel) PROVEN (COLOUR sheet v1). The approved sheets set
   the allowed gap (Mummy more realistic than Beta is approved); judge against them, not an ideal.
6. **Arc:** read the scene's faces in order at phone size; two cuts with the same face where the feeling changes =
   WEAK (FAIL if neighbours). Also list which master cell each cut was made from: one cell reused for different beats
   is the usual cause (reel eight r11: cell 3 on 06Ra, 08b and 09M). Hope shrinks, hurt grows; no random smile in a sad run.
7. **Body:** the emotion's posture and the stroke arm must agree with the face.
8. **Fix wording:** for each WEAK or FAIL, the exact ChatGPT words (body parts, guards appended), which master cell to
   attach, and how they pack into one face sheet (6 to 8 cells, `reel-art`).

Report: `board/reviews/expressions-r<N>.md`, one line per face `cut | intent | what it reads as (phone) | grade | fix`,
then the packed fix sheets, then a verdict: READY or NOT READY (any FAIL).

## Common mistakes (all from reel eight)

| Mistake | Where | Guard |
|---|---|---|
| Mother about 15 years too old (gaunt, deep lines, wild grey) | frames-r11, Sourabh r8 | age block; ill is not old |
| Then 15 years too young and cartoon (big eyes) | S1-05b look test r10 | "realistic eye size", 45 to 48 line |
| Stroke drawn as a shut eye | r1 to r3 | stroke block: eyes even, lower face only |
| Droop too faint to read | r10 test, 13b | exaggerate the mouth corner, check at 1/8 |
| "Hopeful" read as tired | S1-05c r6 | hope: lids high, one corner lifting |
| Careless son read as cheerful or angry | S1-11b r4/r5, S1-07 r3 | careless row: iris visible, flat mouth, brows level |
| One-sided smile read as contempt | S1-09 / S1-13b | all three apology cues |
| Tears where the plan had none | S1-03a, S1-08a r3 | tears line in every prompt |
| Close face unreadable at phone size | S1-13b r3 | phone-size step before grading |
| Pasted heads 30 to 40% too big | round 11 patches | never whole heads: features only on a locked base |
| Head jumping between in-betweens | short S1 v2 | head locked, features only, blinks, 2 s holds |
| Same expression across different beats | face sheets reused | arc step |
| Painted face next to cel anime | COLOUR-mummy-sheet v1 | style check vs the other sheet |
