# Reel 13 "Poora" (burnt tiffin): HANDOFF, CLOSED 2026-12-02

**CLOSED: POSTED directly (not a trial) to @sourabh.anime on 2026-12-02 evening.** Nothing left to build. Where
everything is:
- **Posted file:** `media/final/poora-final.mp4` (2:09.5, -14.7 LUFS, true peak -1.7 dBTP), made from the approved
  `media/view/FULL-v5.mp4` = `media/half1/HALF1-v5.mp4` (Scenes 1 to 3) + `s456anim/out/s456-step2-v4.mp4` (Scenes 4
  to 6), audio from the `media/full/` mix. Music "At Rest" (Kevin MacLeod, CC BY 4.0).
- **Cover:** A, `cover/cover-A.png` ("Roz tiffin jal kyun jaata hai?"; he switched from C at posting time).
  **Caption:** `CAPTION.md` (its notes still mention cover C; A went out).
- **Decisions:** `S456-DECISIONS.md` (Scenes 4 to 6, ending, cover, post), `S3-PLAN.md` (Scene 3 retime, tears, touch),
  `qa/PART2-SOURABH-NOTES.md` (the ending), this file (Scenes 1 and 2, the 10 steps, cast, Studio).
- **Learnings:** `LEARNINGS.md` (folded into the reel, reel-art, hand-action, reel-expression, sound-mix and
  reel-script skills). Image throttle debug: `DEBUG-IMAGES.md`.
- **Build:** per scene `s1anim/`, `s2anim/`, `s3anim/`, `s456anim/` (`build.py`, `shots/*/seq.json`), sound
  `sound/*/build_*.py`, joins `media/half1/join_half1.py`, motion design `motionfx.py`; voices `voice/` (cast keys
  `LEADKID`, `BULLY`, `KIDTWO`, and Maa = `MUMMY`, in `brand/voice/cast.json`); frames `board/frames/`; reference `ref/`.
- **Left:** the 24 h analytics read (reel-analytics), the YouTube Shorts twin if wanted, the delete list
  (`CLOSE-DELETE-LIST.md`, his yes first), then `scripts/media.py push`/`free` and the merge into `main`.

---
Below: the working handoff as it stood during the build.


**State 2026-12-02 (evening): FULL REEL v5 APPROVED by Sourabh (`media/view/FULL-v5.mp4`, 2:09.5). Left: music score (options agent running, `music/options.html`), caption with the music credit, post directly with cover C (`cover/cover-C.png`). Decisions: `S456-DECISIONS.md`.**

**Earlier (noon):** Scene 1 FINAL = `s1anim/out/s1-step2-v4.mp4`; day-two transition (1 s, empty classroom + bell, `s1anim/day2_transition.py`); Scene 2 FINAL = `s2anim/out/s2-step2-v1.mp4` (joined `s2anim/out/s1s2-v1.mp4`, approved by Sourabh; open issues listed in `s2anim/out/V1-REPORT.md` only if he asks for fine tuning). Scene 3: frames, voices (QA set), lines approved; sound and step 2 in progress (`S3-PLAN.md`, `s3anim/`). Scenes 4 to 6: planners writing `S4-PLAN.md`..`S6-PLAN.md`. Sourabh: orchestrator only, run agents in parallel, faster without losing quality.**
Branch `reel/13-story-copy`, worktree `~/Desktop/sourabh-anime-reel13`. Run everything from the worktree root.

## What this reel is
An Indian copy of the reference reel `ref/dl/ref.mp4` (Instagram DgNvJnrOWoM, 2:31): a boy's mother is going blind,
so his tiffin comes burnt; he is mocked; she learns to cook blind; the last tiffin is perfect; he cries. Beat table:
`ref/ANALYSIS.md`. **Sourabh's rule (2026-12-01): COPY THE REFERENCE FRAME BY FRAME**: same shots, order, timing,
staging and expressions, made Indian (parathas and aloo eaten by hand, our cast, a poor Indian school and home).
Lines = the reference's lines in plain Hindi. The director's restructured plan (`director/PLAN.md`) is SUPERSEDED for
structure; use it only for Indian details. Maa is NOT shown until home (her cloudy eyes are the reveal).

## Locked (approved by Sourabh)
- **Cast and look:** our own family in the Thoda Waqt anime style, POOR, dim and matte. The boy = our lead at ~11
  (gold RIGHT eye on the picture LEFT, worn hand-me-down uniform). Maa = the Thoda Waqt mother (pink saree, maroon
  blouse, plait, cloudy eyes, burn mark on right wrist). Bully, KID2, classmates: new faces in our style.
- **Character and place sheets:** `board/frames/S0-*.png`, shown in Studio on port 4748 (see Studio below).
  Approved: boy, maa, bully, kid2, class, tiffins, class-desk, kitchen-counter. NOT yet approved (approve per scene
  before drawing that scene): boy-wet, maa-dawn, kitchen-tools, class-corner, class-top, class-window, kitchen-wide,
  kitchen-stove, kitchen-sun. Scene 2 needs at least class-corner (the high wide) and maybe class-window: show them
  to him first.
- **Voices** (`brand/voice/cast.json`): `LEADKID` = Adik M (sad, low, holding back tears: his pick "take c";
  a cheerful read sounds happy and is wrong), `BULLY` = Bittu (calm smug). KID2 is NOT cast yet (audition first,
  like `voice/options.html`). Laughs and crowds are free SFX (Freesound CC0), never ElevenLabs.
- **Scene 1 FINAL = `s1anim/out/s1-step2-v4.mp4`** (28.0 s, ref 0:00 to 0:28). Frames `board/frames/S1-*.png`,
  drawn motion `s1anim/shots/0*/` (seq.json per shot), audio `media/s1/S1-mix.wav` (built by `sound/s1/build_s1.py`,
  -14.4 LUFS; music is a PLACEHOLDER "At Rest" by Kevin MacLeod CC BY, real score decided for the whole reel later).

## Scene 2 = reference 0:27.9 to 0:54.3 (day 2, the public shaming)
Reference cuts: 27.9, 30.1, 32.83, 35.1, 43.17, 47.43, 54.1 (white flash 54.1 to 54.4, then home).
| Cut | Ref time | What the reference shows | Line (ref, to put in Hindi) |
|---|---|---|---|
| 1 | 27.9-30.1 | the same close lid-lift shot, now the whole tiffin black | none |
| 2 | 30.1-32.83 | two-shot at the desks, the bully again | "Did your mom pack you burnt food again?" |
| 3 | 32.83-35.1 | over the boy's shoulder: KID2 stands, points, shouts | "Guys, look at his lunch! It's burnt!" |
| 4 | 35.1-43.17 | high wide: the whole class turns and stares at him | none (8 s) |
| 5 | 43.17-47.43 | close: he eats the burnt bite anyway, heavy half-open eyes looking down (one a bit more open), then eyes close as he shuts the lid with both hands | none |
| 6 | 47.43-54.1 | profile at the barred window, rain outside, holding back | none (7 s) |
| 7 | 54.1-54.4 | white flash | (a sung line in the score) |
Verify these against the reference frames before planning (look at `ref/sheet_05.jpg` to `sheet_10.jpg`).
Day 2 food: black all through (tiffins sheet cells 4 and 5). Hindi lines are a proposal until he approves them on the
scene page, e.g. BULLY "Aaj phir jala hua khaana laaya?", KID2 "Oye, sab dekho! Iska khaana jala hua hai!".

## The steps (exactly as Scene 1)
1. **Reference frames:** for each cut, `ffmpeg -ss <t> -i ref/dl/ref.mp4 -frames:v 1 -vf crop=1080:608:0:654
   ref/copy/r<t>.png`, then crop to 1080x555 (drops the woman's face box) as `ref/copy/c<t>.png` (see Scene 1's).
2. **Refs approved:** the S0 sheets that scene uses must be approved in Studio (he can say it in chat; record it with
   the verdicts API as done for Scene 1). Never draw a scene frame on an unapproved sheet.
3. **Board cuts:** add `S2-0x` cuts to `board/konte.json` (format: Scene 1's cuts).
4. **Draw:** a jobs file like `art/s1/jobs-copy-s1.json`: the reference frame FIRST, then at most 4 sheets (Codex
   takes max 5 refs; pack sheets into one montage like `art/s1/ref-kids.png`). Prompt: copy camera, composition,
   staging, poses, expressions; vertical 9:16; our cast; poor; no chopsticks. `python3 scripts/codex_image.py --jobs
   ... --max-parallel 6`.
5. **Check before he sees anything:** a pair sheet (reference left, ours right) and my own line-by-line check of every
   frame against the reference AND the plan: who is in frame, eye-lines, hands at full size, gold eye side, no added
   smiles, nothing shiny or modern, continuity of props (the lid lies flat LEFT of the tiffin, no backpack straps,
   food state carries over), character at most about half the frame with the room visible.
6. **Scene page in Chrome:** `scene2.html` like `scene1.html` (reference frame, our frame, the line, per shot). He
   approves frames there or in Studio.
7. **Voices:** cast KID2 (audition page), record lines in the approved tones, one take each; he picks by ear.
8. **Sound:** a worker with a brief like `S1-SOUND-BRIEF.md` (reference timing, ambience, SFX, music placeholder at
   the reference level) builds `media/s2/S2-mix.wav` via `sound/s2/build_s2.py`. Then a stills-plus-sound preview
   (`media/s1/preview/` method) for his approval.
9. **Step 2 (drawn motion):** `s2anim/` copied from `s1anim/` (timing json, MOTION-PLAN.md, STEP2-BRIEF.md,
   build.py: change the shot table, MOVE, RAIN boxes, paths). Two Opus drawing agents in herdr panes (A and B, split by
   shot), lip sync, blinks, in-betweens, every drawing an in-place edit of the plate. Render with
   `.venv-parler/bin/python projects/reel13-story-copy/s2anim/build.py <name>` (needs numpy and PIL; ~7 min).
10. **Review loop:** show him each version himself (he wants to see every version) AND run two fresh independent
   reviewers in parallel (technical: `reel-qa` skill; visual: lip sync at phone size, hands, faces, motion vs the
   reference; brief like `qa/S1-V3-QA-BRIEF.md`). Combine his notes and theirs; fix in small rounds.

## What Sourabh taught us on Scene 1 (follow these)
- Start fixing his notes at once; do not wait for reviewers. Show every version; he gives notes before the next.
- Keep what worked: never redo good parts; take the previous version as the base and change only the listed items
  (v3 broke things that v2 had right; v4 fixed only his notes and was approved).
- No impossible bodies (the bully's upper body turned 180 degrees with the legs forward). If a move is hard and not
  needed, drop it (the turn was removed).
- Mouth patches must fully replace the old mouth (no ghost lines). Mouths small and in character (quiet boy, smug
  bully), but visible at phone size.
- Pasted patches must never show a box or border (the laughing classmates). If in doubt, leave the plate.
- Don't let edits change a face ("the face looks off" after an eyes-down edit): head locked, plate face kept.
- Poor family: nothing shiny or modern anywhere. Blind people still have eyes (never erase eyes to hide them).
- Agents: Opus workers in herdr panes with `--settings '{"advisorModel":""}'`, names lowercase; close each pane when
  done; `herdr agent prompt` sometimes needs a fresh agent if the text sits unsent.

## Infrastructure
- **Studio (this reel only):** port 4748, started from this worktree in a herdr pane "Studio 13 server":
  `STUDIO_PORT=4748 npm --prefix studio start`, then `STUDIO_PORT=4748 node studio/cli.mjs open
  projects/reel13-story-copy/board --port 4748`. Port 4747 belongs to the ep 02 session; do not touch it.
  Record a chat approval: POST `{"items":[{"frame":id,"v":n}],"verdict":"approved"}` to
  `http://127.0.0.1:4748/api/boards/reel13-story-copy--board/verdicts` (current versions from GET
  `/api/boards/reel13-story-copy--board`).
- Codex image use so far: about 3% of the weekly limit. ElevenLabs: about 2% of credits used.
- Media (frames, audio, renders) are not in git; push to HF with `media.py push` at reel close.
