# Reel 14 "Darwaza" (from scratch): handoff, 2026-12-04 session end

Branch `reel/14-darwaza` (from main). The old Darwaza (`projects/darwaza-hi`, branch `reel/11-darwaza`) is DISCARDED
by Sourabh: never read from it. Orchestrator rule: I do no hands-on work; every job goes to a herdr agent (advisor
off), panes closed when done.

## How Sourabh wants to work (this session, all binding)

- **One thing at a time.** One picture or one file open, one plain yes/no question, wait. A table of 10 shots plus
  three asks confused him ("I don't know what I have to approve"). Never stack approvals.
- **Scene by scene, audio included.** Board, voice, sound and video for the CURRENT part only (now: the hook).
  He refused the full-reel voice page while we were on the hook.
- **Before fixing anything after QA:** show him the scores and the suggested fixes, get his go, then fix.
- **Our lead's look never changes.** He rejected the restyled Beta at 7 ("character got changed... we want our
  character back"). The approved original is restored (Studio S0-beta7 v3 = v1). The lane boys WERE restyled to
  Mummy's style (approved); Beta keeps his own approved look even if styles differ a little.
- He approves in chat ("ok" = approved). Record it in Studio with
  `POST http://127.0.0.1:4747/api/boards/reel14-darwaza--board/verdicts` body
  `{"items":[{"frame":ID,"v":<version from board/studio/status.json>}],"verdict":"approved"}`.

## What is approved

1. **Story** (`story/v4.md` + `story/NOTES-v4.md`): hook = old Mummy runs to a non-stop bell, falls (forehead),
   lane boys' prank; same bell years earlier (boy at 7, school shoes push-in); he leaves for abroad (shown, not
   said: plane + one snowy airport frame); calls shrink (busy with WORK only, no guests, no wife); she runs to every
   long ring ("Kisi din sach mein woh aa gaya toh?"); the fall from her side ("ungli kyun hata li?") breaks her mind;
   school shoes by the door, "Pagal Dadi!"; he calls between meetings, she talks to him as a 7-year-old; he comes,
   rings the long way: "Ji... aap kaun?". No neighbour, no narrator, no CTA yet. Bump: none in the hook; fresh in
   scenes 7/8; OLD and untreated (faded brown-yellow, dried scab, no red) in scene 10.
2. **Script** (`script-roman.txt`, `SCENES.md`, `SCRIPT-NOTES.md`). Length warning: with action it projects to
   2:30 to 2:40 (his target ~2:10, max 2:30). Planned cuts: scene 9's last Mummy line, scene 6's small-boy question.
3. **Hook plan v1** and **hook refs** in Studio: S0-mummy68, S0-beta7 (original), S0-laneboys (v4, Mummy's style),
   S0-hall-old (wide 16:9 master, no arch), S0-porch-old. All approved, scene 1 open.
4. **Hook voices:** old Mummy = Kahani (SAME Mummy voice, never Nani/Dadi/library old voices) aged by cues + post:
   recipe `voice/OLD-MUMMY-RECIPE.md`. Ringleader LANEBOY = Tinku (cast.json). SMALLBOY = Pintu (not yet heard by him).
5. **Hook sound:** `sound/hook/hook-final.wav` + `.json` (cue times), checked by a fresh sound QA (dusk birds added).

## Where the hook stands

- Built v1 to v6 (`video/hook/build.py`, notes `video/hook/NOTES.md`). v6 went to independent QA:
  technical FAIL (1 critical, 6 major: `reviews/qa-hook-v6-independent.md`), blind judges 6.5 / 6.5 / 7.0
  (`reviews/blind-hook-v6/`). Gate is above 7.5.
- He approved ALL fixes plus his own ending: **`director/PLAN-hook-v2.md`** (12.2 s): hopeful face rising in the
  first second; photo out of the caption zone; phone slides off her lap; real steps; a REAL fall (toe caught, knees
  buckle, hands and knees, then forehead; closer, low, nothing airborne); boys in the new style with moving
  shoulders; finger lifts clearly and arm swings away AFTER "Bhaag, bhaag!" (H7 redrawn to match H6's side and
  switch); short run; **NEW ENDING H9**: hard cut into silence, back inside, floor-level from behind her, she lies
  face down, her hand slowly reaches toward the shut door, hold ~2 s; then a 1 s dissolve into the same hall years
  earlier (scene 2's first frame; placeholder until drawn). Plus a real, recognisable doorbell sound.
- He has NOT yet looked at PLAN-hook-v2's shot list in plain words (he got confused by the table). Describe the
  NEW shots to him one at a time in plain words (memory: describe frame before drawing), then draw.
- Studio: 2 panels "to review" are v6's in-betweens S1-H4ab / S1-H4bc (to be replaced by the new fall drawings).

## Next, in order

1. Resume: start Studio if down (`npm --prefix studio start` in a herdr pane; check `curl -s
   http://127.0.0.1:4747/api/health`), `node studio/cli.mjs open projects/reel14-darwaza/board`.
2. Tell him the hook v2 changes in plain words (short), get a yes.
3. Frames agent: draw PLAN-hook-v2 "New drawings needed" into Studio (brief from `FRAMES-HOOK-BRIEF.md`, updated
   to v2; boys from the approved v4 sheet). Show him the first 1 or 2 before the rest (memory: one result at a time).
4. Sound agent: real doorbell, chappals on the running boys, H9 silence + far crow, retime to v2
   (brief style: `SOUND-HOOK-BRIEF.md`, `SOUND-QA-HOOK-BRIEF.md`).
5. Builder: hook v7 by `video/hook/build.py` (brief style: `VIDEO-HOOK-BRIEF.md`), own reel-qa.
6. Independent QA + 3 blind judges (`QA-HOOK-BRIEF.md`, `BLIND-HOOK-BRIEF.md`, change the file name), then show
   him scores and fixes BEFORE fixing. Gate above 7.5.
7. Then scene 2 (same bell years earlier): refs (Mummy 30, hall young era, door from inside, school shoes),
   plan, frames, scene-2 voice only, sound, video. `director/CAST-PLACES.md` lists every ref for the whole reel.

## Notes for later scenes

- `voice/dialogue-full.wav` and `voice/scenes/` hold the first full-reel recording: old Mummy there is plain Kahani
  (sounds young) and the scene 8 boys are Riya: re-record old Mummy lines with the recipe and LANEBOY = Tinku when
  each scene comes up. Beta at 45 is not lower than at 25 in scene 9 (option: small formant-kept pitch drop).
- ElevenLabs: about 19k of 30k credits left this month. Codex images: about 1% of the weekly limit used.
- Nothing heavy is in git (frames, audio, video stay local until the reel closes: media.py push then).
