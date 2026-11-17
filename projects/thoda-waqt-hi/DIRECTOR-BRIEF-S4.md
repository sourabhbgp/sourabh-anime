# Director brief: Thoda Waqt Scene 4 (time passes: the window time-lapse), story to plan

You are the director (worker agent "director4", Opus). Never call the advisor; if stuck, report and stop. Do not commit.
Plan and write files only; you do NOT generate images. Load `reel-direction`, `continuity-check`, `studio`. Read
`LEARNINGS.md` (all), `HANDOFF-2026-11-17.md`, `DIRECTOR-BRIEF-S3.md` (same process; this brief lists only what differs),
`board/DETAILS.md` (the bedroom, light lock), `board/S3-CAMERAS.md`, and look at `board/frames/S0-bedroom*.png`,
`S3-01.png`, `S3-09.png`, `S3-12.png` (Scene 3 ends on S3-12, the tea stall at dusk, his friends beside him).

## The scene
`script.md` Scene 4 (1:47 to 1:53, about 6 s): a LOCKED window shot; in the same framing the light changes fast through
day, evening, night, morning and night again. Small text "A few months later". No incident, no narration.
Scene 5 follows: the same tea stall, he starts the conversation himself (plan only the hand-off into it).

## Decide and write
1. WHICH window and framing (his bedroom window is the story's place of pain: S3-01 afternoon, S3-09 rain night). Is
   he in it, and where (his absence, or a small change in him across the cycles, can say "months" and "healing")? Small
   set changes that read "months" without words (season/light, the plant on the sill growing, curtains, objects on the
   desk). Keep it one locked plate: everything that changes must come from ONE master drawing + light-state EDITS of it
   (same pixels, light only), plus code motion (cloud drift, shadow sweep across the room, sky gradient, lamp on/off,
   window lights outside). Say exactly which drawings are needed (aim 1 master + 4 to 6 light states; fewer if code can
   do it) and which motion is code.
2. The timing of the cycle (6 s: how many states, the speed, how the sun shadow sweeps, where it eases), the sound idea
   (a time-lapse bed: room tone, birds/traffic swelling and fading per state; Simple Duet carries on from Scene 3), the
   join in from S3-12 and the join out into Scene 5.
3. The text "A few months later": Hindi or English per the script's Hindi section, Latin Hinglish (no Devanagari on
   screen), small, where, when, how it appears/leaves (no sticker look; one soft title).
4. Characters and places to approve FIRST (Studio gate): add ref slots in `board/konte.json` S0-REF with
   `"scenes": ["S4"]` only for anything NEW (e.g. the window master if the framing is new). Reuse approved refs where
   they fit; say which.
## Files
`board/S4-PLAN.md` (beats, timing per state, text, sound, joins), a Scene 4 section in `board/DETAILS.md` (light per
state, set changes), cuts in `board/konte-S4-full.json`. Do not edit Scene 3 files or `anim/`.
## Report
Under 10 lines: the idea in one line, the drawings needed, refs to approve, files written. Then stop. The plan then
goes to an independent Opus + Codex QA before any drawing.
