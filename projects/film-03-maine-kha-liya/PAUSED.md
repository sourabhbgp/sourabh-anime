# Film 03 "Maine Kha Liya": PAUSED by Sourabh 2027-01-02
Why: it takes long, and nothing has been published since 2026-12-23. Short reels come first.
**Restart here, in order:**
1. Tuni's voice: open `voice/tuni-cast/listen.html`, he picks A, B, C or none (my measured pick B, C close; nobody has judged by ear). Details `voice/tuni-cast/REPORT.md`.
2. Voices for Maa (about 35), Babuji (about 42), Kaka (about 50); Sourabh = the usual BETA voice. Record the whole Home scene, he approves it, then frames.
**Approved:** story, title, cards, Home scene (`s1-home/HOME-V2.md` is the working version, 14 shots, 1:50), the two line changes, all 9 characters and places (`board/frames/S0-*.png`, Studio).
**Still to do in paper:** change Guddi to Tuni and gur to mishri in STORY, SCRIPT and PLAN; scene 3 must show why they starve (same three coins, less rice: `research/look/LOOK.md`); scene 11 needs a new echo instead of boiling gur; scene 9 is closest to the original film, rethink it.
**Media:** backed up on the private HF dataset and hash-checked (206 files, `MEDIA.json`); also still on this Mac. If it is missing: `.venv-voice/bin/python scripts/media.py pull projects/film-03-maine-kha-liya`. `research/look/photos/` are private references, never publish or copy.

## Where everything is
- Story `STORY.md`, full script `SCRIPT.md`, shot plan `director/PLAN.md`, history `research/HISTORY.md`, real village and clothes `research/look/LOOK.md` (page `look.html`).
- Home scene: `s1-home/HOME-V2.md` wins over `HOME-V1.md`, which wins over `DIRECTOR-A.md`. Reviews `QA-opus.md`, `QA-codex.md`. `home-read.html` shows V1, before the fixes.
- Setting and copyright research: `docs/research/war-film-2026-12-29/` (talk to a lawyer before release).
## His direction, in short
Same emotion as Grave of the Fireflies, never a copy. Hunger and pain are shown, feelings never spoken. Camera lives at Tuni's height. The village is full of people and green before the famine, then empties. Only Babuji wears the gamcha (the brother inherits it). Work on ONE scene at a time, Home first. Trailer first, then the film everywhere, with the watermark.
## To continue
`git switch film/03-maine-kha-liya`, start Studio (`npm --prefix studio start`), `node studio/cli.mjs open projects/film-03-maine-kha-liya/board`, then step 1 above.
