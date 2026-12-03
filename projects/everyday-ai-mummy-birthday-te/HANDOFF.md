# Telugu dub of "Mummy ka Birthday" part 1: HANDOFF (2026-12-03)

A separate side project, not a numbered reel. Branch `dub/te-mummy-birthday` (never merged into main unless Sourabh
asks). Source: the posted Hindi reel 4 part 1 (`projects/everyday-ai-mummy-birthday-hi/out/final-instagram-c.mp4`).

## State
- **DONE, Sourabh liked it ("Amazing", 2026-12-03).** Final: `media/view/PREVIEW-te-v2.mp4` (2:20.8, 4223 frames,
  same picture and cuts as the posted reel; Telugu voices, mouths re-timed, on-screen text in roman Telugu, map labels
  in English). A copy was put on his Desktop as "Amma Birthday Telugu.mp4" to forward on WhatsApp as a Document.
- NOT posted anywhere. Where it goes is his call (not @sourabh.anime: Hindi audience). Before posting: one native
  Telugu listener, a cover and caption for the target account.

## What was made (reports in this folder)
- Job 1 (`REPORT-JOB1.md`): voice-free bed proven bit-exact (`bed/`), line slots (`slots.md`, `lines.json`),
  Telugu script (`script-te.txt`, `script-te-roman.txt`), on-screen text list (`onscreen.json`).
- Job 2 (`REPORT-JOB2.md`): first Telugu take (v1, superseded; its audio deleted).
- Job 3A (`REPORT-JOB3A.md`): audio v2 = his notes: longer S5 line "Payasama, carrot halwana? Em cheyamantav nee
  kosam?", Ask Maps in Telugu (voice Janaki, dub only, not in cast.json), more emotion (directions in
  `voice/v2/DIRECTIONS.md`), narrator says "Saurabh" (the only spelling the voice says right), louder echoes.
  `audio/dub-te-v2.wav`, beats in `audio/dub-te-v2.json`. Built by `build_dub_v2.py`.
- Job 3B (`REPORT-JOB3B.md`): video v2. `video-te/build_te.py` makes Telugu copies of the posted compositions,
  `render_all.sh`, `join-te.sh` (frame-exact join + mux). QA PASS (`reviews/qa-PREVIEW-te-v2.md`).

## Open (only if he asks)
- Ask Maps answer cards type up to 0.8 s before the words (shorten pauses in beat 06, re-render S2 only).
- S7 echo mouths move (as in the Hindi); delete the S7 ranges in `b_s7()` for closed mouths.
- Risk he accepted: Ask Maps in Telugu is not proven by Google (only English and Hindi announced).
- ElevenLabs used: about 2,365 credits over jobs 2 and 3A.

## Media
All heavy files are on HF (`MEDIA.json` here). `../../scripts/media.py pull projects/everyday-ai-mummy-birthday-te`
brings them back. `video-te/assets/img` is a symlink to `video-te/hf/` (deleted: a copy of the Hindi project's art);
re-run `video-te/pull_assets.py` before any re-render.
