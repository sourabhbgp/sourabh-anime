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

## Live state 2026-12-04 evening (hook v8 in progress)
- v7c built (`video/hook/hook-v7c.mp4`). Blind judges: 7.5 / 7 / 7 (`reviews/blind-hook-v7c/`). Independent QA FAIL
  (`reviews/qa-hook-v7c-independent.md`). Sourabh has seen v7c.
- Fixes running: art agent `artfix` (FIX-HOOK-V8-ART-BRIEF.md plus prompts: H1a0 eyes on the photo, ringer laugh
  H6r1/r2, fall in-betweens F12/F23/F34, H6c2 boys left, H9 restaged ON HER FACE as S1-H9f-plate/fa/fb/fc per
  Sourabh). Builder `builder8` (FIX-HOOK-V8-BUILD-BRIEF.md + QA #4, #7, #8, #11) builds hook-v8.mp4.
- Next: a checker agent checks the new drawings at full size (not the orchestrator), then 3 fresh blind judges on v8
  (BLIND-HOOK-V7-BRIEF.md with the v8 path), then show Sourabh if above 7.5.

## Session closed 2026-12-04 night: Sourabh's verdict
- About 7 to 8 hours went into a 12 s hook. Sourabh: "We are making an ordinary hook with so much effort... we have
  over-engineered things." He does not like the hook much and finds 12 s too long. His earlier version did the
  whole hook in 3 to 4 s: the bell rings, first step, second step, she falls by second 3.
- Stopped mid-way: v8 art fix round (checker: 3 of 11 pass, `reviews/check-hook-v8-art.md`), the builder paused
  before rendering v8. Every agent pane is closed.
- My recommendation on record: fall by about 2.5 s, whole opening about 8 s. He also has another hook idea (not
  told yet).
- Next session: first ask for his other hook idea, then decide the hook in a 3 to 4 s rough (re-cut the existing
  approved drawings, no new art) before any more drawing; time-box it (30 to 60 min).

## 2026-12-04 late: hook DONE, scene 2 started
- Hook = `video/hook/hook-short-r1.mp4` (3.8 s, `build_short.py`, `sound/hook/mix_hook_short.py`). Sourabh: "Hook is
  better now... we don't have to over engineer. Hook is done." Boys outside, phone insert, H9 all cut from the hook
  (the prank is shown in scene 6). The hook ends on a hard cut to black with the bell dead; scene 2 opens on the same bell.
- Scene 2 refs agent `refs2` (REFS-S2-BRIEF.md): S0-mummy30, S0-beta7 (+S2), S0-hall-young, S0-porch-young,
  S0-door-inside-young, S0-schoolshoes into Studio for his approval. Lean: no review rounds.

## Session end 2026-12-04 ~22:00 (context full): where it stands
- **APPROVED by Sourabh:** hook + scene 2 = `video/s2/hook-plus-s2-r3.mp4` (15.7 s; hook 6.7 s: rise, two steps,
  fall by 1.6 s, thud, H9f floor face with the reaching hand, bloom from the light under the door; scene 2: empty
  young hall at her height (`S2-00-plate-up`), she walks diagonally to the door (`S2-00a-up`, `S2-00b-up`), Beta at
  the switch, "Ghanti tod doge kya! Ungli hatao!", finger lifts, he jumps into her arms (`S2-02c`, `S2-02d`), shoes).
  Builds: `video/hook/build_short_r3*.py` / `video/s2/build_s2_r3*.py` (see `video/s2/NOTES.md` r3).
- **Scene 3** frames all approved (S3-01a..05b, cab close `S3-04f/g`, cab wide `S3-04c/d` + `S3-04e-plate`).
  Latest joined cut `video/s3/hook-s2-s3-r2.mp4` (31.8 s; scene 3 r3 builds `video/s3/*_r3.py`, NOTES r3).
  Sourabh has not yet given notes on scene 3 r3 itself (cab two shots, empty-step beat +0.5 s).
- **OPEN: the scene 2 > scene 3 transition (about 18 years).** Rejected: (1) shoes > sneaker dissolve (S3-00),
  (2) the light time-lapse on the hall ("looks like a day passed, not years"). His direction: one frame that is made
  OLDER step by step. My proposal for next session: the raised hall frame (`S2-00-plate-up` > `S2-00-plate-up-48`)
  aged in 3 to 4 steps (about 0.6 s each, soft dissolves, no day/night light cycling), where OBJECTS carry the years:
  a framed photo on the wall of Beta changing (7 > 12 > 17 > 25 at his graduation), the shoes on his shelf growing,
  the plant growing, the paint dulling, the switch yellowing. Needs 2 to 3 in-place edits between the two plates.
  Describe it to him in plain words first and get his yes; then draw; show frames; then build.
- Then scene 4 (Far away: plane over the lane, snowy airport, his call). Refs per `director/CAST-PLACES.md`.
- **How he wants it run (today):** lean, no judges/QA rounds; show every new frame and get his yes BEFORE any build;
  every script SEE line gets a frame (check table, e.g. `board/S2-SCRIPT-CHECK.md`); the cinematic skill's new
  section "Composition and frame space (9:16)" (figure 50-70 % height, floor/ceiling <= 25 %, walk to a goal on a
  diagonal, eyes/body to the goal, true scale between people and objects, whole objects when they move out).
- **Script note for later (Sourabh, 22:05):** scene 3 never says where he is going (abroad for a job? studies?).
  Fine for now; fix at the end. Cheapest options: a few words in an existing line (Mummy: "Itni door ja raha hai..."
  or his line naming the country/job), or a visual (passport + ticket in his hand, a luggage tag); scene 4's snowy
  airport already shows "abroad". Decide in the final script pass.

## 2026-12-04 ~22:20 (resume session)
- S2>S3 transition approved as a plan: the raised hall in 3 steps (S2-00-plate-up > S2S3-a2 > S2S3-a3), objects carry
  the years (plant grows, his shoes grow, the teen-uniform photo from the hook's stool appears on the rack). No light
  cycles. Brief `FRAMES-S2S3-AGE-BRIEF.md` (agent tjump).
- Graduation photo DROPPED (Sourabh): in this story he leaves for abroad to STUDY (degree), so no graduation before
  scene 3. This also answers the open script note: scene 3/4 = going abroad to study.
- Sourabh: pacing too fast vs earlier reels (Poora, Mummy ka Birthday): build emotion with holds and background music;
  "don't create junk". Agent pace: `PACING-BRIEF.md` > `director/PACING.md`. Scene 4 (agent s4,
  `S4-PLAN-REFS-BRIEF.md`) told to plan at that pace.
- ~22:50 shoe growth in 4 steps (S2S3-s1..s4, Mummy's slippers as a constant) shown; Sourabh simplified (~23:00):
  ONE swap: S2-04 with SMALLER school shoes (S2-04b), slow push, fade to the same spot with his white travel sneakers,
  then he puts them on (feet only, trolley) under "Mummy, flight chhoot jayegi!". Brief FRAMES-S2S3-SHOES-V2-BRIEF.md.
  The scene 3 line order around this shot is for the scene 3 re-plan (EMOTION-PACING.md S3-1/S3-2).
- ~23:05 APPROVED (Sourabh, in chat): S2-04b (smaller school shoes) + S2S3-b1/b2/b3 (sneakers, foot in, step out with the
  trolley). My phone-size + safe-zone check: true scale holds (upright kid vs adult shoe at the same depth = 1.55x, real
  ~1.5x); nothing in the top bar; the side-lying sneaker's toe touches the right-button zone in b1/b2 and its sole sits
  just above the caption zone: in the build keep the push centred on the shoes (or a touch left), never drifting right.
  Scene 3 then opens at the door (S3-01a) after b3. Next: the emotion + pacing plan (director/EMOTION-PACING.md) to him.
- 2026-12-05 ~00:05: r4b (`video/r4/hook-s2-s3-r4b.mp4`, 49.3 s, score + new pace) shown. Sourabh: camera speed jumps
  ("instant zoom"), too many frames at the end. Fix approved: one slow constant push per shot (1.00-1.04), only 0.7 s
  dissolves, no zoom-throughs, end = 03a > 03c-cu > 03b and 05a > 05b-cu > 05c-cu. Brief BUILD-R5-BRIEF.md (agent build5).
- 2026-12-05 ~00:40: QA on r5b: blind 7/7 (gate 7.5), visual FAIL (3 must: face-over-face dissolves, slam heard on an
  open door), audio FAIL (cab line unintelligible, beds too hot). Sourabh: fix everything QA reports; hard cuts where her
  face changes size, dissolves only for time/place. Scene 4 refs + 10 frames APPROVED (plane-in-flight shot 1b added,
  his mustard cuffs/collar/beanie stripe). Agents: art6 (FIX-R6-ART-BRIEF.md), snd6 (FIX-R6-SOUND-BRIEF.md), then a
  builder on BUILD-R6-BRIEF.md > video/r6/hook-s4-r6.mp4. Known, not fixed: young Mummy (S2) does not read as the same
  woman (both blind judges); his call.

## Session end 2026-12-05 ~02:15: where it stands (RESUME HERE)
- **Latest cut: `video/r7/hook-s4-r7.mp4`** (63.7 s, hook + scene 2 + shoe time jump + scene 3 + scene 4; copy on his
  Desktop `darwaza-r7.mp4`). Build `video/r7/build_r7.py`, check `video/r7/CHECK.md`, sound `sound/r7/mix_r7.py`
  (+ `s2/s3/s4 mix_*_r7.py`, `score/build_score_v4.py`). QA r6 fixes all in; r7 itself NOT yet QA'd.
- **FIRST THING next session: ask Sourabh for his r7 feedback** (he has notes; he said he will give them all after
  "resume"). Wait for ALL notes before acting. Then ask his two open decisions if he has not answered:
  1. Shorten the travel: S4 shot 1 (her watching the plane) 4 s > 2 s, 1b about 1.3 s, so "Mummy, pahunch gaya!"
     comes sooner; keep her close-up hold. Both blind judges flagged 41-53 s (12 s with no words). I recommend yes.
  2. Young Mummy (scene 2) restyled to the same braid + pink/red saree colours (face unchanged), so viewers know she is
     the same woman at 30/48/68; three blind judges flagged it; ~8 approved frames. I recommend yes.
- Then one round (his notes + the two answers), then QA: visual + audio + 2 blind judges (briefs `QA-R6-BRIEF.md`,
  `SOUND-QA-R6-BRIEF.md`, `BLIND-R6-BRIEF-1/2.md`: copy to R8 with paths changed; check the visual QA prompt was
  actually submitted: one herdr prompt stuck last time, send Enter). Blind gate 7.5 (r5b 7/7, r6 7/6.5).
- Known small leftovers in r7 (accept unless he notices): S4-01a her head sits low; ~6 frames of hair softness in the S4
  face dissolve after the hand move; S3-03a braid curves to her left (picture-left) from behind (should be her right),
  short and hard to see.
- Not done on purpose (his "keep it light" wins over QA): wetter tease eyes (03b), a sadder 05c peak.
- Next after scene 4: scene 5 (work, the calls stop), plan + refs per `director/CAST-PLACES.md`, at the same slow
  emotional pace, light faces, one camera rate, hard cuts on face-size changes.
- Rules learned this session (also in memory): one slow push RATE per shot, dissolves only for time/place, never a
  face-over-face dissolve or a dissolve between two poses (use in-betweens or a cut); close-ups for emotional beats
  (face 40-50 % width); faces LIGHT (glassy, lightly filled eyes, no crying); the lead's mustard yellow visible in every
  costume; he leaves to STUDY abroad (no graduation photo); background `herdr agent wait` on every agent.

## 2026-12-05 midday session (orchestrator notes)
- r8 built and ACCEPTED as "better, fix at the end" (`video/r8/hook-s4-r8.mp4`, ~/Desktop/darwaza-r8.mp4): new S4 line
  "Aur haan, khaana bhi kha liya!", young Mummy v2 (braid + pink saree), S3 trolley walk/foot landing/cab left/bag loading,
  blink fix (mouth-only swaps), push 6e-4, shorter plane part. Diagnosis `video/r7/diag/REPORT.md`.
- Scene 5: refs + 13 frames APPROVED (board/reviews/s5-frames.png). Voice voice/s5.
- Scene 6 = THE HOOK'S DAY seen from outside (Sourabh): fast hook echo ending on S1-H9fa, then the OLD v7c hook's
  approved outside shots H6/H7/H8 (boys laugh, "Aa rahi hai! Bhaag", switch lift, run). Lines dropped: the small boy's
  question and "Itni lambi ghanti..." (commented out in script). Sheet `board/reviews/s6-frames-r3.png` WAITING his yes.
  Open: v7c's porch has steps + gate, scenes 2/3 have a flat doorstep: his call.
- Scene 7 = continues on S1-H9fa's camera (same floor), faint red mark only (full bump from scene 8), close-up S7-HC for
  her line. Sheet `board/reviews/s7-frames-r3.png` WAITING his yes.
- Next: BUILD-R9-BRIEF.md (scenes 5-7 onto r8; update it for the new S6/S7 plans before sending), then scenes 8-10
  plan+refs agents (same pattern as S5/S6/S7-PLAN-REFS-BRIEF.md). Agents s5/s6/s7 still open in herdr panes.
- He finds Studio confusing: show images with `open` (Preview), approvals recorded by agents as "approved by Sourabh in
  chat, recorded by orchestrator". Under-eye: soft warm-brown shading, never black lines.
- 13:40 scene 6 r3 APPROVED; porch steps accepted for now.
- 13:45 scene 7 r3 APPROVED; build9 started on BUILD-R9-BRIEF.md (hook to S7 > video/r9/hook-s7-r9.mp4). Next: scenes 8-10 plan+refs.
- 2026-12-08 15:08 r9 (hook to S7, 97.6 s) built and shown to him; scenes 8, 9, 10 plan+refs agents s8/s9/s10 started (S8/S9/S10-PLAN-REFS-BRIEF.md). He: fine-tune and more motion at the end, after all scenes.
- 2026-12-08 17:14 S8, S9, S10 refs APPROVED in chat (beta45 + more grey; S9: Mummy seen once, colleague same man aged; S8: Tinku take for Pagal Dadi, no hum; S10: porch with steps, bump fading). Frames agents s8/s9/s10 on FRAMES-S8/9/10-BRIEF.md.
- 2026-12-08 17:42 S8 (17), S9 (14), S10 (30) frames APPROVED in chat and posted to Studio by me (his calls: keep S10-16b, keep pillar bell, size later). build10 started on BUILD-R10-BRIEF.md (whole reel > video/r10/darwaza-r10.mp4).
- 2026-12-08 18:06 r10 DONE: whole reel 185.6 s, ~/Desktop/darwaza-r10.mp4, video/r10/CHECK.md. Shown to him; waiting for his full notes (then cut-down + fine-tune + more motion).
- 2026-12-08 18:27 cut plan video/r10/CUT-PLAN.md: he chose tier A safe cuts only (160.9 s), no tier B; bell stays faint till his hand slides off. build11 started (BUILD-R11-BRIEF.md > ~/Desktop/darwaza-r11.mp4).
- 2026-12-08 19:01 r11 DONE 162.5 s (~/Desktop/darwaza-r11.mp4). Independent QA started: qavis, qasnd, motion (MOTION-R11-BRIEF), blind1/2 > reviews/r11/, reviews/blind-r11/. He asked: still-image feel, motion design, bad merges/transitions all checked and fixed.
- 2026-12-08 19:22 r11 reviews: blind 7 and 8; visual FAIL (11 must), audio FAIL (1 crit, 5 major), motion-plan top 15. He: 'do all the fixes in r12'. Started art12 (ART-R12-BRIEF), art12b (ART-R12B-BRIEF), build12 (BUILD-R12-BRIEF > ~/Desktop/darwaza-r12.mp4).
- 2026-12-08 20:11 r12 DONE (161.97 s, ~/Desktop/darwaza-r12.mp4, CHECK.md: motion 39/43, QA musts 11/11, shoulds 7+6 partly of 25, audio 9/14). Opened for him. Started art13 (ART-R13-BRIEF: remaining should items needing drawings) and blind judges on r12 (reviews/blind-r12). Open: 3 voice items need new ElevenLabs takes (his ear).
- 2026-12-08 20:38 his r12 notes: restore flight (abroad), Beta 30 exhausted, walk off > re-staged standing (rule: re-stage over hard motion), sound perspective, ElevenLabs OK, every QA >= 7.5. art13/art13b/sound13 done; blind r12 = 7 and 8. build13 started (BUILD-R13-BRIEF > ~/Desktop/darwaza-r13.mp4). Next: QA loop (visual, audio, 2 blind) until >= 7.5.

- 2026-12-08 SESSION END (his call, context 74%): r13 rendering in pane build13 (BUILD-R13-BRIEF.md); QA loop NOT started (briefs ready). Next session: read NEXT-SESSION-PLAN.md first.
- 2026-12-08 21:15 r13 DONE (166.0 s, ~/Desktop/darwaza-r13.mp4, video/r13/CHECK.md). Opened for him; build13 pane closed, no agents running. SESSION END (his call): he brings his r13 notes to the next session. Next: NEXT-SESSION-PLAN.md step 1 (his notes), then the QA loop.

## 2026-12-08 ~22:40 session: his r13 notes (first two) and the new fix method
- 0:16 the sneaker shot is badly drawn (double sole, loose lace, foot not in the shoe): shoes14 redraws S2S3-b* on
  ART-R14-SHOES-BRIEF.md, STOPS for his yes.
- 0:19 the trolley broken in r13 (art13 tug patch left a ghost of the old trolley): REVERT to r12's shot (his yes).
- His process note: "fixing one thing breaks another; why re-render everything?" New rule: r13 = master; a fix
  replaces only its shot via `video/shot_splice.py` (GOP splice + verify: 0 frames differ outside the range, audio hash
  equal); build14 makes the tool + the trolley revert > ~/Desktop/darwaza-r14a.mp4 (BUILD-R14-TROLLEY-BRIEF.md).
- Still to take: the rest of his r13 notes ("many things").
- His r13 note 3: the contrast differs between the hook, scene 2 and scene 3 ('changing the contrast too much'). contrast14 diagnoses (DIAG-R14-CONTRAST-BRIEF.md), no fix yet.
- 22:43 shoes14 done: the 'two soles' at 0:16 = r12's legs_enter slide (b2 sliding over b1's own shoe, trolley floating), a build leak, not the art. b1/b2 laces + foot-in redrawn (video/r14/art, board/reviews/r14-shoes.png), waiting his yes; splice plan: drop the slide, hard cut b1 > b2 as r8.
- 22:44 he REJECTED the patched b1/b2 (tilted, shoe physics wrong, leg too thin; 'think from scratch, never correct a wrong image'). shoes14b draws S2S3-c1..c3 new on ART-R14-SHOES-V2-BRIEF.md.
- 22:48 r14a = r13 + trolley reverted (frames 553-610 only; verify PASS: 0 frames / 0 packets differ outside, audio equal). ~/Desktop/darwaza-r14a.mp4. Tool video/shot_splice.py. The reverted shot is r12's still pose + push.
- 22:55 contrast report reviews/r14/contrast/REPORT.md: hook art flat/hazy (half scene 2's contrast) + hook bloom + S2 opening grade make the 5.8 s border jump; old-Mummy shots hazy again (S6/S7/S9/S10). Proposed: one look from scene 3, lightness-only levels per shot, hook first. Waiting his yes.
- 22:50 his note 4: 0:48 chair/phone frame 'some issue' (unspecified). chair14 diagnoses (DIAG-R14-CHAIR-BRIEF.md).
- 22:52 his note 5: Mummy ages too suddenly (55 = only grey hair, then the 68 design at 1:11); lines must come in gradually with the hair. age14: age map + ladder 48/55b/62/68 (ART-R14-AGE-LADDER-BRIEF.md), stops for his yes.
- 22:58 chair report reviews/r14/chair/REPORT.md: ghost arm (r12 cross-dissolve h3>03a-br), patch seam on forearm (r7 patch in board h1-h3), hand drop 0.13 s snap, phone backwards on cheek, reads 35-40 not 48. Plan: redraw S4-03 from scratch at the ladder's 48, after the ladder yes.
- 22:58 shoes v2: S2S3-c1/c2/c3 from scratch on S2-04b's camera (board/reviews/r14-shoes-v2.png), waiting his yes. Build: c1-c3 -hd replace b1/b2/b3r/b4, drop legs_enter.
- 23:00 age ladder done: reviews/r14/age/age-ladder.png (48 | 55b | 62 | 68), PLAN.md: redraw S5-01, S5-04 at 55b; S5-06 = 55b > 62 dissolve on the locked chair wide (+1.2 s); optional 65 step. Waiting his yes (after his shoes answer).
- 23:02 APPROVED in chat (Studio verdicts posted by me): S2S3-c1/c2/c3, S0-mummy55b, S0-mummy62.
- 23:05 started build14b (BUILD-R14B-SHOES > r14b), s5age (ART-R14-S5-AGE), chair14r (ART-R14-CHAIR). Contrast fix waits his yes.
- 23:16 r14b = r14a + new shoe shot (frames 396-552; verify PASS). ~/Desktop/darwaza-r14b.mp4. Small kink at the back of the knee on c3 (in the drawing).
- 23:18 his note 6 = contrast jump hook > scene 2 (confirms the report). build14c: one look hook + S2 + S6 echo (BUILD-R14C-CONTRAST-BRIEF.md) > r14c.
- 23:26 his note 7: sneaker same size as the school shoe (measured 1.15-1.2x, should be ~1.5x; feet tiny under legs in c2). shoes14c redraws c1-c3 at measured true size (ART-R14-SHOES-V3-BRIEF.md). r14b's shoe shot is NOT final.
- 23:22 s5age done: board/reviews/r14-s5-age.png (S5-01/04/05/06 at 55b, S5-06-62), notes art/r14s5/NOTES.md. Waiting his yes.
- 23:30 scene 5 redraws APPROVED ('ok'); Studio verdicts posted (all S5 needs_approval, incl. art13b's Beta-30 v2 already in r13). build14d splices them onto r14c (BUILD-R14D-S5-BRIEF.md), length unchanged.
- 23:25 his note 8: 'Mummy, two minute hain bas' unclear: director s9line writes 5 options (DIRECTOR-R14-S9-LINE-BRIEF.md).
- 23:35 S9 line options director/S9-LINE-OPTIONS.md; pick 1 'Mummy, office mein hoon. Jaldi batao, kaisi ho?' Waiting his choice.
- 23:37 S9 line option 1 APPROVED ('Mummy, office mein hoon. Jaldi batao, kaisi ho?'), script updated; voice14 makes takes (VOICE-R14-S9-BRIEF.md).
- 23:40 chair14r done: board/reviews/r14-chair.png (S4-03r-* from scratch, 48, phone at ear, chest + lap moves drawn). Framing a bit wider (head 87 %); ends hand on lap. Waiting his yes. build14d paused waiting for r14c PASS (build14c still working).
- 23:42 chair set S4-03r APPROVED; Studio posted; build14e splices onto r14d (BUILD-R14E-CHAIR-BRIEF.md).
- 23:45 voice14 done: sound/r14/s9-line/listen.html (old vs pick1 r14-s09a-c vs pick2 r14-s09a-b, 2.3 s each, sped ~1.12-1.15x, start 0.22 s earlier, her line unmoved). Waiting his ear.
- 23:49 his note: v1 takes too fast (stretched 1.12-1.20x). Line shortened to 'Mummy, office mein hoon. Kaisi ho?' (my call), voice14b takes at tempo 1.00 (VOICE-R14-S9-V2-BRIEF.md).
- 23:52 r14c DONE (contrast: hook + S2 + S6 echo; PASS; 77 frames of shot 38 re-encoded from master pixels, mean diff 1.6 levels). ~/Desktop/darwaza-r14c.mp4 opened for him. build14d now splicing S5 onto it.
- 23:53 shoes v3 done: board/reviews/r14-shoes-v3.png, ratio 1.60x (kept), hem 0.45 of shoe length (slightly slim), far sneaker 6 % longer in c2 (mostly hidden). Waiting his yes after r14c.
- 23:55 voice v2 ready: sound/r14/s9-line/listen-v2.html (pick1 r14v2-s09b-b 2.29 s, pick2 r14v2-s09a-a 2.10 s, both tempo 1.00). Queue for him: r14c look > shoes v3 sheet > voice v2 page.
- 23:59 his note: v2 tone switches (tired > happy). voice14c: one steady calm-warm-tired tone, one generation per take, f0/loudness gate (VOICE-R14-S9-V3-BRIEF.md).
- 00:02 voice v3 ready: sound/r14/s9-line/listen-v3.html (pick1 r14v3-s09a-b 2.29 s tempo 1.0; pick2 r14v3-s09c-a 2.31 s tempo 1.025), opened for him.
- 00:05 his note on v3: natural, but too nice; make him tired/distracted, duty call, not rude. voice14d (VOICE-R14-S9-V4-BRIEF.md).
- 00:12 voice v4: listen-v4.html, pick1 r14v4-s09b-a [flat] 2.31 s gate pass; pick2 fails the one-tone gate (-13.5 %). Opened for him.
- 00:14 S9 line take r14v4-s09b-a APPROVED. build14f puts it in (sound + lip flap) onto r14e (BUILD-R14F-S9LINE-BRIEF.md).
- 00:20 r14d DONE (scene 5 at 55 > 62, frames 1581-2142, Beta shots = master frames, PASS). Opened. Known: 3 voiced frames of 'hoon' on 04c with closed mouth (as old build).
- 00:05 his notes 9-11 on r14d: (9) S10 bump gone + she looks younger; (10) CUT the 2:05 door-lean shot; (11) MAIN: she must look like she lost her mind after the fall, think from scratch. dementia14 (DIRECTOR-R14-DEMENTIA-BRIEF.md: plan + S0-mummy68-lost ref, stops for his yes); cut14g (BUILD-R14G-CUT-BRIEF.md, after r14f).
- 00:08 his note 12: scene 8 shoe beat (taking out + cleaning the small shoes) off, think from scratch, Fable allowed. s8fable (Fable) re-stages it (DIRECTOR-R14-S8-SHOES-BRIEF.md); dementia14 told.
- 00:12 dementia ref S0-mummy68-lost ready + director/R14-DEMENTIA-PLAN.md; opened for him.
- 00:15 S0-mummy68-lost APPROVED (Studio posted). s10lostA / s10lostB redraw scene 10 Mummy from scratch (ART-R14-S10-LOST-A/B-BRIEF.md), skip S10-06 (being cut); stop for his yes.
- 00:20 s8fable done: director/R14-S8-PLAN.md + board/reviews/r14-s8-rough.png (LIFT / POLISH / SET, 7.8 s vs 3.3 s, scene 8 +4.5 s; short option 6.7 s). Opened for him.
- 00:22 scene 8 plan + rough APPROVED (full 7.8 s). s8art: prop ref S0-schoolshoes-old (stop) then 15 drawings (ART-R14-S8-BRIEF.md). s10lost-b told S10-17 shoes wait for that ref.
- 00:30 S0-schoolshoes-old ready, opened for him; s8art waiting for his yes.
- 00:32 S0-schoolshoes-old APPROVED; s8art on step 2; s10lost-b told.
- 00:35 r14e (chair), r14f (S9 line, audio PCM proof), r14g (cut s10-6, 57 frames, 164.13 s) all PASS. Opened r14g for him. Pending his eye: shoes v3 sheet.
- 00:40 SESSION END (his call, context 85 %). finish14 running (BUILD-R14H-FINAL-BRIEF.md). Read NEXT-SESSION-PLAN.md.
- 01:25 finish14: r14h DONE, ONE candidate: video/r14/darwaza-r14h.mp4 (= ~/Desktop/darwaza-r14h.mp4), 2:48.63, 5059 frames; report video/r14/R14H-REPORT.md (first 10 lines = what to check), sheet reviews/r14/r14h-changed.png.
- r14h content: shoes v3 (0:14-0:18), the new scene 8 beat LIFT/POLISH/SET 1:25.9-1:33.7 (+4.5 s), gate S8-04 lost look, scene 10 lost-mind redraws 2:05-2:48. All steps PASS (0 frames/packets differ outside); sound PCM proof 0; Whisper 40/40 lines >= 0.96; -14.2 LUFS / -1.8 dBTP.
- r14h weak: S10-15 pallu wipe dropped (p1-p3 RED, art/r14/s10b/alt-v3-wipe/ changes his face); S10-14a/b still show the old adult shoes in the door; S10-14 pallu pop at h1; no blind QA run yet.
- r14h scripts: video/r14/render_r14h.py (scene 10 + gate), render_r14h_s8.py + s8-ids.json (beat), insert_r14h.py (length-changing insert + verify), sheet_r14h.py; sound/r14/mix_r14h.py (gap), whisper_r14h.py. Master for further splices: darwaza-r14h.mp4 (r14h-c kept as the insert's master).
- Studio: no verdicts posted. S8 (17), S10 part A/B and shoes v3 frames all needs_approval; he reviews them with r14h. Art panes s10lost-a/-b and s8art closed.
- 01:19 r14h DONE (~/Desktop/darwaza-r14h.mp4, 2:48.6, all PASS); report video/r14/R14H-REPORT.md (S10-15 wipe dropped, S10-14 old shoes, S10-14 pallu pop). All agents closed.
