# Job 3A: Telugu dub audio v2 (his notes on PREVIEW-te-v1b)

You are a worker agent. Never call the advisor. If stuck, write what blocks you in REPORT-JOB3A.md and stop.
Repo rules: `CLAUDE.md`. Branch `reel/14-telugu-dub`. Write only inside `projects/everyday-ai-mummy-birthday-te/`.
Read first: `REPORT-JOB1.md`, `REPORT-JOB2.md`, `build_dub.py`, `voice/tts.py`, `audio/dub-te-v1.json`, the
`reel-script` skill (emotion), memories in `~/.claude/projects/-Users-sourabh-Desktop-sourabh-anime/memory/`:
`emotion-in-script.md`, `steady-tone-in-scene.md`, `pace-and-expression.md`, `heartbreak-faces-read.md` (for tone only).

A video worker (Job 3B) runs in parallel and will re-time the mouths from YOUR beats: write `audio/dub-te-v2.json`
(every beat's file and start/end on the posted timeline) as soon as the beats are final, then the mix.

## Sourabh's notes (2026-12-03), all must be done
1. **Mother's S5 line (09) gets longer:** "Nanna! Payasama, carrot halwana? Em cheyamantav nee kosam?" (keep
   "Nanna!" if it fits; "Ivvala..." may go). His shout must still cut in right after her, as in the Hindi. The line
   may start earlier inside its free room (job 1/2 noted 1.13 s free at its start); if it still does not fit, tell me
   how much the picture would need to hold (do NOT change the timeline yourself). The hook (H2) uses this line too:
   use the new longer wording there too if it fits before the shout, else keep "Payasama, carrot halwana?".
2. **Ask Maps in Telugu** (his call): her question to Ask Maps (05) and Ask Maps' reply (06) in plain Telugu
   (the ALT-05/06 draft from job 1 is the start). Ask Maps keeps a calm, warm assistant voice (Riya Rao or a
   better Telugu-capable female assistant voice). Keep "21 minutes" and Lakdikapul (and sweet shops) in the reply.
3. **Mother's and son's voices better, and the sad part must FEEL sad.** S1 to S3 stay light (her excited and
   hopeful, him distracted). From S4 on: her lines hurt, tender, held-back (never whispered, never theatrical); his
   S5 shout careless and loud (not a scold, memory `son-careless-not-scolding.md`); her "food is kept" line (10)
   soft, broken, slow. Use v3/v4 audio tags and stability that worked for the Hindi reel (`brand/voice/README.md`,
   `cast.json`). Record 2 to 3 takes per scene for Mummy and Beta scenes, pick by ear-proxy (Whisper match +
   pitch/energy contour + your judgement of the transcript), and keep every line inside its slot.
   Narrator: fix "Sourabh" (heard as "Saavarab": try "Sourabh" spelled phonetically in Telugu script, e.g. సౌరభ్,
   or roman "Sow-rabh"; confirm with Whisper) and "part two" (heard "paat cho": try "part 2" as "paart too").
4. Echoes (S7) raised so they read clearly but still sound like memory.

## Budget
Check the ElevenLabs balance first. Cap 3,000 credits for this job; stop and report at 2,100.

## Output
`audio/dub-te-v2.wav/.mp3` (never overwrite v1), `audio/dub-te-v2.json`, check report like `check_dub.py`.
Update `review.html` (v2 player on top). `REPORT-JOB3A.md`: credits, what changed per line, takes picked and why,
anything still tight. Then message nothing else; I read the report. Do not commit.
