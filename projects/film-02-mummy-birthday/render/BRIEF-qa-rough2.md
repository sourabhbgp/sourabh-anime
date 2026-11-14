# Brief: QA of rough cut v1 against the posted reel (film 02). TIME BOX: 25 minutes.

Sourabh rated rough-v2 5/10 on rough-v1: "the Instagram video was much better", "sometimes it looks very lengthy", "I am not
feeling things". The target is 9/10. You did not build this. Read only; write only your report.
Repo root /Users/sourabh/Desktop/sourabh-anime.

Inputs: `projects/film-02-mummy-birthday/render/rough-v2.mp4` (1920x1080, 217.7 s, v3 audio), the posted reel
`projects/everyday-ai-mummy-birthday-hi/out/final-instagram-c.mp4` (1080x1920, 140.8 s, 5.9M views), the timeline
`projects/film-02-mummy-birthday/audio/timeline.json` (every cut id with start and length), the plan
`director/DIRECTOR-PLAN.md`, `EXPRESSION-ARC.md`, `DETAILS.md`, and `.claude/skills/reel-qa/SKILL.md` (method: adapt the
9:16 checks to 16:9; run its scripted checks).

Known and already being fixed (still list if you see something new about them): daylight in the hook and S5 kitchen
(going to night), H1 eyeline and the H2 ghost dissolve, S3-01's arm, S1 smiles on him, placeholders (twirl, dome
cover, hands withdrawing), missing lip flap on H1, S1-06, S5-16, the S4-01 wishes shown as a full-screen phone UI
instead of on her phone.

Do, in this order:
1. **Scene by scene against the posted reel.** For each scene: posted length vs ours, and in one line each: what the
   posted version does that makes it feel (faces, closeness, rhythm, music), and what ours does worse. Be concrete.
2. **Where it drags.** Every stretch of 3 s or more where nothing new happens for the viewer (a hold with no change
   in face, story or sound), with timecodes and the cut ids. Propose exact trims or merges (cut ids and new lengths)
   that would bring the film's pace close to the posted reel's while keeping long holds only at the big feelings
   (S5 after the clang, S6 photo, S7 guilt).
3. **Frame-by-frame faults** (sample every cut at its start, middle and end, and zoom every face and hand): wrong
   anatomy, wrong eyeline, continuity breaks across cuts (positions, props, outfits, ornaments by time of day, light),
   faces reading the wrong feeling or too much, anything that looks AI-odd. Timecode + cut id + exact fix.
4. **Technical:** black, frozen or flash frames, loudness, the joins.
5. **The top 10 fixes** that would move this from 5 to 9, ranked by impact, each with who does it (drawing, build,
   sound, edit).

Output: `projects/film-02-mummy-birthday/render/QA-rough2.md`. Blunt and specific. No em-dashes. Reply DONE.

## Also for rough-v2 (2026-11-14)
- The previous QA is `render/QA-rough1.md`: say which of its top 10 fixes landed and which did not.
- The continuity gate's report on the frames is `frames/CHECK-1.md` (38 items): do not repeat its items; add only what
  it missed, and say which of its items a viewer would actually notice.
- Timeline is now `audio/timeline.json` v5 (189.7 s, 77 cuts), audio `audio/film-audio-v5.wav` (muxed in the render).
- Give ONE score out of 10 for rough-v2 (and say what it would be after your next fix list), then the ranked fix list
  for the next loop: frames (with CHECK-1 items you rank as viewer-visible), animation (ANIMATION-PASS items still
  missing), motion design (MOTION-DESIGN items), sound, edit. Sourabh sees this list before any fix starts.
