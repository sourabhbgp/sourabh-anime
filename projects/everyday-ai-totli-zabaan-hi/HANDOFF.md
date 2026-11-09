# Reel eight: READ THIS FIRST (2026-11-09 evening, POSTED)
**Live: https://www.instagram.com/sourabh.anime/reel/DfhYOhANsIk/** (posted ~6:20 PM IST, normal reel). Final film `render/film-NEW4.mp4` (2:29.7); post copy `render/post/reel08-bai-tho.mp4`; cover `render/covers/cover-A2.png`; caption and settings `publish.md`; cut list `render/NEW2-EDL.md` (NEW4 = NEW2 with Scene 4 v5).
**Pieces:** Scene 1 `render/s1-light/S1L-v3.4.mp4` + audio L6; Scene 4 `render/s4-light/S4L-v5.mp4` + audio L3; Scenes 5 to 8 from FINAL5 with WALK4 (`render/fix-walk/`) and ENDING4 (`render/fix-ending/`: pull-out, blink, new narrator N-v4-2, Share/Comment/Follow buttons). Assembler `build/new2/assemble_new2.py`. QA reports `render/new1-qa/`.
**Next:** (1) read the first hours' numbers with the reel-analytics skill; (2) Sourabh decides Facebook / YouTube (ON HOLD until then; the Instagram web composer has no Share-to-Facebook option, use the docs/facebook.md method); (3) close the reel: show him the delete list, `scripts/media.py push` + `free`, fold LEARNINGS.md into the skills, merge to main.
**Parked ideas:** Scene 5 camcorder label hold / door glance (he said maybe later). Accepted as is: tray missing in Scenes 7/8, morning table layout, his trousers/shoes change.
**Quota:** Codex weekly 98% (resets Thu 2026-11-12). Anthropic API: Console spending limit reached (resets 2026-12-01 unless he raises it).

---

# Reel eight: READ THIS FIRST (2026-11-09 morning, session closed)
**Saved final of this round: `render/film-FINAL5.mp4` (2:45.97, -15.3 LUFS, TP -1.2).** Cut list `render/FINAL5-EDL.md`; built from FINAL4 (= `render/s1s2s4-old-J5.mp4` 0 to 90.027 + FINAL3 from 93.333). Keep it as a final version.
**Next session (his plan):** he wants a NEW, shorter version, about 2:00 to 2:10, "completely different". He gives his feedback first: 1) analyse FINAL5 yourself first (watch, taste and QA reports below), 2) tell him what you see, 3) take his full feedback, 4) only then plan the new version. Do not start cutting before his talk.
**What changed this session (all approved by him):**
- Scenes 1+2: the OLD Scene 1 redrawn at full quality (old frames were 2x2 cells blown up), his hair black, sadder mother faces, look/earbud beat, lip sync, Scene 2 shortened to 5.6 s (reach, close face, back). Frames `board/chatgpt/s1-polish/`, `s2-polish/`; build `build/s1redo/make_s1p.py` (render P10). Opening: crane down through the canopy into the window as a J-cut (`board/DIRECTOR-OPENING.md`, `render/OPENING-NOTES.md`, `build/s1redo/opening/`). Music Scenes 1+2: In This Moment (version A, swells like FINAL3 2:26).
- Scene 4: the OLD Scene 4 polished (same frames, faces, order; sharper, no ghost dissolves, in-betweens, no smile at the end). Voice glitch at old 1:22 fixed by spacing her stutter starts ("slower", `media/voice/s4/v3-fix2/`), 1:19 echo fixed. Build `build/s4redo/make_s4old.py`, `make_s4o3.py`; audio `audio-s4-old/` (J3 wav).
- Rejected this session: a from-scratch Scene 1 (R1/R2) and a re-staged short Scene 4 (S4P2), T1 taste version (cold open etc.). Lesson: polish, do not restage.
- New method saved: the "GIF approach" (reel-art skill section; `lab/gif-test/`). Use only when he says so.
**Reviews of FINAL4:** QA PASS (`review/qa-FINAL4.md`); taste 6.5/10 (`review/taste-FINAL4.md`: hook too mild, middle repeats, his return unexplained, his drawing style changes at Scene 5). Scenes 5-8 alone scored 7 (`review/taste-s5-s8-FINAL3.md`); Scenes 1-4 scored 6 (`review/taste-s1s2s4-old-J1.md`).
**Still open:** cover, caption (credits: In This Moment, Scott Buckley; Wounded, Kevin MacLeod; see `render/music-F/NOTES.md`), post file; LEARNINGS into skills at reel close. Codex weekly limit 94% (resets Thu 2026-11-12). API credit expires 2026-11-10.

---

# Reel eight: READ THIS FIRST (2026-11-08, session closed: image tool built, Scenes 1, 2, 4 not started)
**Next session: Sourabh first discusses a few things, then the redo of Scenes 1, 2 and 4 starts.** Do not start it before his talk. Everything in the 2026-11-06 night block below still holds (what to redo, constraints, best film `render/film-FINAL3.mp4`).
**New this session: images come from Codex, not Chrome.** `scripts/codex_image.py` (Codex built-in image_gen on his ChatGPT login, no browser): job list of prompt, refs (file paths), aspect (9:16 = 941x1672, 16:9 = 1672x941), out; runs as many as there are final jobs, at most 6 at once; `resume` + `edit_last` continues one image's chat for small fixes; log `codex-images.jsonl` beside the outputs. Rules: `reel-art` skill, section "How to generate: Codex, not Chrome". No size, quality or model controls, ~1.6 MP, ~50 s per image.
**Quota:** his plan reads `prolite` (re-login did not change it; he thought Pro: he checks ChatGPT settings). Weekly Codex limit 91% used on 2026-11-08, resets Thu 2026-11-12 00:01 IST. Spend the 9% on the Scene 1, 2, 4 frames only. API credit (about $140) expires 2026-11-10.

---

# Reel eight: READ THIS FIRST (2026-11-06 night, session closed)
**Next session: redo Scenes 1, 2 and 4 from scratch to A quality** (his call). He rates Scenes 5, 6, 7, 8 and the narrator as A, and everything before as B. Why it is B is not diagnosed yet: start by asking him what feels B, and compare with the A half. Do not touch Scenes 5 to 8 or the narrator.
**Current best film:** `render/film-FINAL3.mp4`, 2:55.1 (S1-2 45.67 s, S4-5, S6 G3, S7-8 + narrator), I -15.3 LUFS, TP -1.1. Reference `render/film-UNCUT2.mp4`. Notes `render/FINAL-NOTES.md`. Assembly scripts `build/final/`.
**The method that made the A half (reuse it):** story only to an independent API director with the reel-direction skill (`scripts/claude_review.py`), his OK on the frame list in plain words, single 9:16 ChatGPT frames in one chat per scene, audio first with his approval, build on the API (`scripts/claude_agent.py`, `build/make_s78n.py` style numpy render or HF), per-cut fast/normal/slow (`board/CUT-PACE.md`), one QA at the very end.
**Constraints for the redo:** script stays unless he changes it; the reveal needs her "bai.. bai.." and the pat in Scene 1, and the empty glass, dead button, plug out, dry swallow, cry, "Be...ta" in Scene 4. Her held face (S2-02aL/M/L) was his favourite. Her Scene 4 cry face D4 (N4-PEAK) was his choice over ChatGPT's. Music approved: In This Moment into Wounded (F2). Length must stay under 3:00: the redo has about 5 s of room.
**After that:** cover, caption with credits ("In This Moment" Scott Buckley; "Wounded" Kevin MacLeod, see `render/music-F/NOTES.md`), post file, close per CLAUDE.md.
**Deliberately left:** watch and stamp swap hands, tray gone after Scene 4, phone low at 0:17 (may vanish in the redo). Scene 7 onward he is barefoot, no goggles. ChatGPT Plus plan was upgraded on the agents account (cap lifted). API credit about $140 left, expires 2026-11-10: use it first.

---

# Reel eight: READ THIS FIRST (2026-11-06, film finished, waiting on his watch)
**Final film `render/film-FINAL3.mp4` (music through Scene 7, short plug, Scene 5 party only; FINAL2 was 2:57.6), all cuts, narrator, QA fixes.** Reference `render/film-UNCUT2.mp4`, 3:03.9. Notes `render/FINAL-NOTES.md`, QA `render/QA-FINAL.md`. Narrator: "Jab hum bol nahi paate the, Maa tab bhi samajh leti thi. Apno ko bhejiye, aur Sourabh ko follow kijiye." Ending pulls out through her window to the house. His notes on this film next, then cover, caption with music credits ("In This Moment" Scott Buckley, "Wounded" Kevin MacLeod), the post file, close the reel per CLAUDE.md. Left on purpose: watch and stamp swap hands, tray gone after Scene 4, phone near 0:17 low. API credit expires 2026-11-10; use `scripts/claude_agent.py`.

---

# Reel eight: READ THIS FIRST (2026-11-05 night, paused by Sourabh, he resumes)
**Picture locked at E5** (`render/s1-s5-E5.mp4`, 112.90 s, Scenes 1 to 5; he said it is fine, only music left). Old room kept in shot 14 (his call: viewers watch the face; `N4-PEAK-room.png` unused).
**Music picked: F2, "Wounded"** (his call). Best film `render/s1-s5-F2.mp4` = E5 picture + `audio-s4-s5/mix-film-F2-final.wav` (cues v9, full 320 kbps `music/v4/tracks/km-wounded.mp3`). Caption credit in `render/music-F/NOTES.md`. Club level and the 51 to 54 crossfade were ear checks: his note on F2 raised neither.
**Scene 6:** board D (A-1-alt), near black and white tape, his pick. Audio on the API: `board/S6-AUDIO-BRIEF.md`, report `render/S6-AUDIO-REPORT.md`, listen `render/s6-audio/listen.html`; his approval, then frames. "Haan haan, bye!" NOT added: the point is the reversal, she understood his broken word, he cannot understand hers. **Audio APPROVED 2026-11-05:** `audio-s6/scene6-mix.wav` (mix A, babble-3 +2 st, take M1), timing `audio-s6/scene6-timing.json`. Line now "Bye nahi Amma, baitho bol raha hai", no pause. Next: frames.
**Scene 6 G1** built (`render/s6-G1.mp4`, full film `render/s1-s6-G1.mp4`). His change: tape plays INSIDE the camcorder's flip screen, bezel, fingers, room visible, not full frame; new blank frame `board/chatgpt/s6-final/F3-screen-blank.png`, tape composited in, glare and soft hand drift, push at her line. **Scenes 7 and 8:** ChatGPT direction rejected; plan = `board/DIRECTOR-S7-S8.md` from an API director, story only, with his approved changes: he says "Baitha hoon, Mummy. Kahin nahi ja raha."; music stays very low, never silent; no dog, no switch light. Costume: goggles, shoes, bag left in his room, barefoot; watch and stamp kept. Frames `board/chatgpt/s7-final/`, audio brief `board/S7-S8-AUDIO-BRIEF.md`.
**Whole film exists:** `render/film-H1.mp4`, 2:56 (Scene 6 G3 locked, ending `render/s78-H1.mp4`, audio `audio-s7/scene78-mix.wav` approved; he said the ending is ok). Open ideas: final wide holds only 0.5 s; fingers-closing crossfade. Next: final QA `render/QA-H1.md`, then narrator and CTA research, cover, caption, his cuts.
**Pipeline (his order):** light, one QA at the very end on the API credit, he reviews the rest. Heavy agent work: `scripts/claude_agent.py <brief> <report> <max_usd>` runs a bash agent on the credit ($3.35 for the three mixes).
**Parked by him:** long-form length question, he takes it in another session. **Not committed yet:** batch commit at session end.

---

# Reel eight: READ THIS FIRST (2026-11-05 evening, session closed to save tokens)
**Token rule from Sourabh:** plan tokens ran out fast because long agents re-read huge contexts. New session: few, short, fresh agents; Sonnet for mechanical build, sound and Chrome chores; image reviews on the API credit (`scripts/claude_review.py`, memory api-credit-reviews, credit expires 2026-11-10). Do not resume old agents.
**Best passed draft** `render/s1-s5-E3.mp4` has the ChatGPT crying faces, which he REJECTED. `render/s1-s5-E4.mp4` has D4's face back, QA `review/qa-E4-api.md` failed on size.
**Next = E5, one short build:** edit `build/make_hf_e1.py` (read `render/E2-NOTES.md`; its lip, framing and mouth edits may be half done, check first). Shot 14 plate = `board/chatgpt/s4-final/N4-PEAK-room.png` (his choice A; room redrawn, face pixels should be unchanged; check `head-mask-room.png` exists and SHOW HIM old and new side by side first). Lips: one clean line on closed, stop and smile mouths, no blended doubles. Push about 1.0 to 1.2, lamp stays in frame. Varied mouths for b, be, ta. Audio `audio-s4-s5/mix-film-E5-final.wav` if it exists (music through all of Scene 4: In This Moment low, crossfade into She Moved Mountains, very low under the word); if missing, redo that from `audio-s4-s5/` E1 scripts. Render temp then `render/s1-s5-E5.mp4`, QA on the credit.
**Scene 6:** boards and 67 cells in `board/chatgpt/s6-story/` (A, B, C, D = A-1-alt), review running to `review-api.md` on the credit; then build the versions page, with both tape looks (near black and white, faded colour) for him to pick. Fix PROMPT.txt slips (Nani not dead; bai is his own word). His face at the end is ours, not ChatGPT's. Add "Haan haan, bye!" to Scene 1 is my proposal, not yet his yes.

---

# Reel eight: START HERE (2026-11-05 afternoon, Scene 4 rebuilt as E1)
**Scene 4 was rebuilt by Sourabh's method and he says it is better; fine tuning left.** Best draft `render/s1-s5-E3.mp4` (QA pass, 112.90 s, Scenes 1 to 5; Scene 5 at film 99.00). Plan `board/DIRECTOR-S4-v6.md`, frames `board/chatgpt/s4-final/`, map `board/ART-MAP-S4-v6.md`, build `build/make_hf_e1.py`, `video-e1/`, notes `render/E1-NOTES.md`, mix `audio-s4-s5/mix-film-E1-final.wav`, QA `review/qa-E1-independent.md`, `review/taste-E1.md`.
**Method:** ChatGPT gets the whole story and facts, no camera direction, three fresh chats draw whole-scene boards (`board/chatgpt/s4-story/`), panels cut and reviewed by a director and a QA agent, he picks the version, masters then edits of masters. Scene 4's chat: https://chatgpt.com/c/6aec4207-f364-83ee-97ed-5cbcdd30c82e
**Story changes (he approved):** no phone charger anywhere, the plug is simply out; tablet loose in a steel bowl, picked up only for the dry swallow; no dusk; "Ba.. ba.. be.. be.." removed; word = take W8a; ends awake in a dim room, eyes open.
**Scene 7 plan must lose the charger line.** Plug has no cause on screen now: Scene 7's plugging back carries the guilt.
**Length:** about 2:55 as planned, 2:40 if Scenes 6 to 8 are tight. He decided: finish the whole film first, then plan cuts together.
**Mine, not ruled on by him:** feet shot kept, brows move in the peak, one-sided smile.

---

# Reel eight: START HERE (2026-11-05, session closed)
**Next session: rework Scene 4, storyboard first.** Sourabh watched D4: "still not good". Do not touch the video first. Make a low-resolution 2x2 storyboard of Scene 4 (cheap, rough), get his OK on the shots, and only then draw the full single frames. He gave no specific notes on D4: ask him what fails before designing.

**State:** best draft `render/s1-s5-D4.mp4` (110.20 s, Scenes 1 to 5). Taste `review/taste-D4.md`: Scene 4 8.4, Scene 5 7.3, whole 8.0, trim list inside (scores are not his). He rejected it, so his view wins. QA of D4: FAIL, 7 major, all in the first half or the start of the peak (`review/qa-D4-independent.md`): dusk plates do not register, H-glass is a different head (black hair, no grey), rail turn pops, door view soft, tablet hand melts. The one-face rule itself passed: jaw shift 0 on all sampled frames.

**Decided and final (`concepts/scene4-locked.md`):** time pass = light drains on S2-05bF, no clock; tablet already in her hand; no glass tilt, no jug; feet show the struggle; "Ba.. ba.. be.. be..", "Be.. be.. bai.. bai..", "Be...ta." only, "Baitho" first heard on the tape in Scene 6; one face (`N4-PEAK`, D3 at 1:20) to the end, no face changes, jaw exact; no pat; no tear wipe; about 46 s for now, he cuts later.
**Working assumptions he has not reviewed in the film:** his hand swapping the plug at dusk; camera following the cord; 2 to 3 frame joins on looks.
**Open from D3/D4:** his head turn at about 1:01 is quick; N4-H-door was dropped (younger, slimmer face); "Be.. be.." is over the shoulder. Scene 5: door hold has no sting (he is past the door when the shot opens), the fall may read funny, shoe fade at the edge.
**Nobody has confirmed the audio by ear** apart from his note on D3. Peak music "She Moved Mountains", `board/SOUND-S4-S5.md`.

**Files:** plans `board/DIRECTOR-S4.md`, `DIRECTOR-S5.md`, faces `board/reviews/expressions-s4.md`, QA `board/reviews/director-qa/`, research `docs/research/pov-eyeline-storytelling.md`, art maps `board/ART-MAP-S4.md`, `ART-MAP-S5.md`, build `build/make_hf_n45.py`, `build/make_n45_fix.py`, `video-n45/`, mix `audio-s4-s5/mix-film-D4-final.wav`, voices `media/voice/s4/`. Render with `--wav`. Chats (qyg7uh8ij): Scene 4 https://chatgpt.com/c/6aeb8917-7798-83ee-a169-04a8ba18bd6b, Scene 5 https://chatgpt.com/c/6aeb885a-02e8-83e8-bcf1-ac3855975247.
**Scene 5 art is done (10 frames, he has not rejected it).** Do not touch Scenes 1 and 2.

**Process rules since this session:** I orchestrate only, no agent limit; director plan goes through Opus + Codex QA, then his approval, before audio or images; his questions are a discussion, wait for his yes before changing a running agent; keyframes only where the story needs them.

---

# Reel eight "Bai...tho": handoff (2026-11-04, end of session)

**Next session: start directly on Scene 4, the night scene.** Old Scene 3 is DISCARDED (Sourabh: keep the film near 2 min). Scenes 1 and 2
stay as they are: do not touch them until he asks for fine tuning. Nothing is drawn, voiced or directed for Scene 4 yet.

## Scene 4 brief (his plot, approved)
Script: `concepts/bridge-s2-s4-v2.md`, then the crying part of Scene 4 in `concepts/merged-v3.md`. Night, medicine time. The glass is
EMPTY (everyone must notice). She cannot move, the jug is out of reach. She presses the button, nothing, again, nothing. She sees the plug
out and his charger in the socket; she does not know how. "Be.. be.." to the door, silence. She swallows the tablet dry. Then she cries for the
first and only time, fights for the word, "Be...ta. Bai...tho.", a tiny surprised smile on a wet face, nobody heard.

His notes for it:
- Night is dim, low light, as when people sleep, but everything stays visible. Not near black.
- Time passing: he does NOT like the clock going day to night. Bring a more creative director's idea (best plus two alternatives).
  The clock frames `S3-00a/b` exist if he changes his mind.
- Main story frames are SINGLE full images, never 2x2 cells (the son looked off from 2x2). Grids only for hand in-betweens, mouths, blinks.
- Proper pauses, camera angles, moves. Few frames, long holds on her face; slow changes. Slow zoom onto her face at the peak; faces big and at
  full colour. Hand actions may have keyframes like the finger release. A tremble is fine, in the fingers, the hand stays put.
- He said narration and script decisions are fine; go through the whole pipeline, skip nothing: director, expressions, voice, frames, sound,
  HyperFrames, independent QA, taste review. Describe new frames before drawing unless he says "do everything yourself" (he did for this scene).
- Keep scene length tight: about 30 s; whole film about 2:15 (Scenes 1 and 2 are 50 s).

## Where things stand
- **Best cut of Scenes 1 and 2: `render/s1-test-C15.mp4`** (he said OK) plus the later fixes built into C17's first 49.9 s: `render/s1-test-C17.mp4`
  (daylight windows, head turn at 1.27, sharper zoom, stepped blink, louder mix). C17's Scene 3 is the discarded one: cut the film at 49.90 s.
  Build: `build/s1test_c17.sh`, `build/make_hf_s1test.py`, times `build/c17-plan.json`. All versions in `render/S1-TEST-NOTES.md`.
- Scene 2 = reach `S2-04aF`, fingers `S2-03b`, the moment `S2-02aL/M/L` (his best face from `board/chatgpt/s2-keys/F5-faces.png`, zoom 1.30 to 1.80),
  fade, calm end `S2-05bF`. She does not cry before Scene 4.
- Music: "In This Moment" (Scott Buckley, CC BY 4.0), credit in `render/SOURABH-NOTES-C.md`. Nobody has heard the mix by ear: "roz ka" and the door creak need his listen.
- Taste scores: Scene 2 about 8.2, whole about 8.3 (gate 8.5). Last QA on Scenes 1 and 2 passed with minors (`review/qa-C14-independent.md`, `review/qa-C16-independent.md`).

## Parked for his fine tuning of Scenes 1 and 2
- "Haan haan, bye!" must be heard before Scene 6's "Bye nahi, baitho": my proposal is to add it at the end of Scene 1 (takes exist in `audio-s1-s3/`).
- If the plug is not shown being pulled, Scene 4's charger in the socket carries it.
- Scene 6's reveal, Scene 7's plug back in still stand.

## Later scene notes
`board/DIRECTOR-S2-S8.md` is older: its Scene 3 and time-of-day lines are out of date (Scenes 1 and 2 are afternoon now). `board/DIRECTOR-S3-v2.md` is the discarded scene's plan.
The Scene 3 art (`S3-00*`, `S3-02t*`, `S3-02h*`, `S3-20*`, `S3-21a`, `S3-22a`, `S3-10` mouths) is kept on disk until the reel closes; `S3-05*`, `S3-09a` may help the socket shot.

## Accounts and tools
- ChatGPT Plus: "personal chrome m5" (deviceId 40d98b5d-08dd-4109-a29a-d04033bd0850), account qyg7uh8ij, own tab group, close tabs. One chat per scene, record URLs in `board/CHANGES.md`.
- Agents: flat, max 2 workers. Art agent must never reject an image for being the wrong cell without looking at the face (F5 was the best face).

---
Older notes follow (superseded where they conflict).

# Reel eight: latest (2026-11-04 evening)
- Sourabh OK'd **C15** (`render/s1-test-C15.mp4`, Scenes 1 and 2) apart from the window repaint, which is done. C16 adds Scene 3 (`build/s1test_c16.sh` when built).
- Scene 2 = reach, fingers, the moment (F5 faces `S2-02aL/M`, zoom 1.30 to 1.80), calm end face. Few frames, long holds. Scene 3 opens on the clock (`S3-00a/b`, 3 to 6), spill keyframes `S3-02h1..8`.
- Time of day: Scenes 1 and 2 afternoon (windows repainted), Scene 3 evening to night. She cries only in a later scene.

# Reel eight "Bai...tho": handoff (2026-11-04, end of session)

Next session: **Scene 1 only.** Sourabh will first go through the storyboard (`board/out/ekonte.html`) and give his
notes; start Scene 1 work from those notes. **Reuse the existing frames** (80 to 90% are right); fix only the wrong ones.
Do not redraw from scratch (the ChatGPT image cap costs 12 h).

## Where things stand
- **Script** `concepts/merged-v3.md` locked. **Audio** for S1 to S3 approved earlier; the edit re-timed it (same takes).
- **Best edit so far:** `render/s1-s2-C6-M8.mp4` (Scenes 1 and 2, 45 s), picture C6, music "In This Moment".
  Sourabh: C was "around 70%"; transitions better (each Beta line starts on him, camera travels to her).
- **Music:** "In This Moment" (Scott Buckley, CC BY 4.0) is the pick for now, section 0:02 to 0:32, entering at 15.60
  (he liked that entry). Credit: `Music: "In This Moment" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au`.
  Rejected: M1 to M7 (Pixabay flute, flute+piano, Dhaka, Sad Violin, Tanpura & Sarangi, Lyria L1, L3). Lists:
  `music/v2/`, `music/v3/`, `music/lyria/`, earlier reels' sad music `music/previous/listen.html`.
- **Scene 3 parked.** Scenes 4 to 8 not drawn.
- Sourabh's notes per version: `render/SOURABH-NOTES-C.md`. Build history and every shot table: `render/S1-TEST-NOTES.md`.

## The set (the main lesson of this session)
- **Master = `board/ekonte/S1-03a.png`** (Sourabh: "90% of what we want"). Set plan built from it:
  `board/S1-SET-PLAN-v2.html` (top view, numbered props). Old plan `S1-SET-PLAN.html` and the redrawn masters in
  `board/chatgpt/set-s1/` (S1-MASTER-A/A2, door wrong side) are SUPERSEDED; do not use them.
- Fixed positions: bed head at the left wall under the window, bed runs right; Beta on the FAR side by her waist, door
  behind him on the back wall; tray over the bed; plate in front of her, glass behind, tablet strip, pill box at the
  tray's right end; tap spot on his side beside her waist; call button on a short rail at the bed head; fallen box on
  the floor on his side by his sneakers; only the plate, the pill box and Beta move.
- **Two fixes still to make on the master (03a and 03b):** (1) slide the tray up to her waist so the plate is in front
  of her and the pill box within reach (as in 05a to 05c; in 03a it sits near her knees, so it "moves closer" between
  shots); (2) add the wall socket low beside the side table, grey adapter, mid-grey coiled cord from the handset
  (needed for Scene 3's plug pull). Edit 03a in a FRESH chat uploading only 03a; then 03b the same way.

## Frame audit against S1-03a (2026-11-04)
- **Keep:** 03a/03b (after the two fixes), 04a/b/c, 05a/b/c, 06Ra/06Rb, 06a/06b, 07Fa/07Fb, 08a, 09M, 09a/09b,
  10a to 10e, the finger release (`board/chatgpt/mouths-s1/E1-finger-release.png`, used in C4+), 11a/b/c, 12a/b, 13a,
  the knock in-betweens (`board/ekonte/S1-07f1..f8`, from `board/chatgpt/fall-fix/fall-inbetweens.png`).
- **New, good:** `board/chatgpt/fall-fix/look-09M-edit.png` (edit of 09M, correct room: cell 1 he looks down,
  a little angry; cells 2 to 4 he looks at her, closed / "aa" / "oo" for lip flap; box on the floor by his sneakers).
  Weak point: in cell 1 his eyes may read as on the phone, not the box. Not yet in any render.
- **Dropped:** 09g/09q/09r (broken room), 07c ("seen a ghost"), 08b (sulky side-eye), 13b (reads as smiling),
  old 07a (box falls by itself).
- **Partly usable:** `board/chatgpt/fall-fix/cells/faces-c1.png` = her shame face after the fall (good face) but the
  pill box is still on the tray: needs the box removed. The blinks in `faces-shame-blinks.png` are all on 06Rb only.
- Still to draw for Scene 1: her shame face after the fall (box gone), blinks for her held faces (one single edit per
  face: mixed shots in one grid made ChatGPT copy one base into all cells), hand pat up/down (S1-04c, S1-12b), Beta's
  mouths for S1-03a and S1-09M, optional sad medium end face.

## Rules learned this session (also in memory)
- One fixed set per scene; only the camera moves; props within reach from the first frame (fixed-set-move-camera).
- Every brief checked against the saved rules; reviewers do not know them (briefs-checked-against-rules).
- Half-frame size: characters at most half the frame, no zoom-in crops; a push may never crop the other character out.
- Every mid-move frame must show a face or the story object (no junk framing).
- Check every face at phone size before showing him (a "half smile" read as smiling, a startle read as fear).
- Never upload an image that contains the mistake; a wrong frame edited keeps the mistake; start a fresh chat with
  only correct references. Mixed shots in one 2x2 face-edit grid fail: use single edits.
- His staging grammar: each Beta line starts on him, the camera travels to her in one slow move, her reaction holds;
  his look at the fall: he looks at it, irritated (a little angry, never a shout), then says his line.

## Accounts and tools
- ChatGPT Plus: "personal chrome m5" (deviceId 40d98b5d...), resets about 2:27 PM after a cap. Free account
  "sourabhbgp" in the Work Chrome ("supportlogic"), reset at 1:48 AM; Sourabh allows it for fixes.
- Gemini Lyria works in m5 (Create music tool; download "Audio only MP3").
- Chats: Scene 1 extras (Plus) https://chatgpt.com/c/6aea2c73-8004-83ee-b674-8c37803f4c58 (has wrong frames in
  history: prefer a fresh chat); free-account fall chat https://chatgpt.com/c/6aea417a-95dc-83e8-bcb2-c6dacb6daa86.
- Build: `bash projects/everyday-ai-totli-zabaan-hi/build/s1test_all.sh C5` (Scene 1), Scene 2 via
  `make_hf_s2s3c.py` (`S2ONLY=1`), mixes in `audio-s1-test/`; music variants are remuxes of `render/s1-s2-C6.mp4`.
  Size check `build/size_s1test.py`. Mouths `video-lip/mouths/`, `board/MOUTHS-S1.md`.
