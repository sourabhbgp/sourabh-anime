# Reel 14 Darwaza: cleanup at close (2026-12-09)

The trial was posted from Edits with r14p. The folder went from 29 GB to 9.6 GB: 6264 files, 21.35 GB deleted,
plus 2 Desktop copies (0.24 GB). Everything kept is on HF (`media.py pull projects/reel14-darwaza` brings it back).

## How the keep set was found
Not guessed. The r14p render chain (`video/r14p/build/render_p.py`: the r14l chain `video/r14/render_r14l.py` back
through `video/r13/build_r13.py` ... `video/hook/build_short_r3.py`, plus s10fix, n10fix, o10fix, p10fix) was run
under a Python audit hook that logs every file opened and every subprocess: all 4981 r13 frames, every scene 10 frame
through `n10fix.frame`, and scene 9 through `video/r14o/build/render_o9.py --fix` (r14m 2406 to 2732). Every file
it opened (332, plus 27 voice WAVs fed to `scripts/lipflap.py`) was protected, as was all code and text. After the
delete, the chain was run again (every 25th frame, the r14p mouth range and scene 9): no errors. The hook cache it
rebuilds from `video/hook/hook-v7c.mp4` (`video/r9/work/v7c`) was deleted again: it regenerates.

## KEPT (path, why)
| Path | Why |
|---|---|
| `video/r14p/darwaza-r14p.mp4` (+ `~/Desktop/darwaza-r14p.mp4`, identical) | the posted final (133.97 s). No `darwaza-r14p-pic.mp4` was ever made: r14p changed picture only, audio packets equal r14o's |
| `video/hook/hook-v7c.mp4` | source: `video/r9/build_r9.py` decodes the hook from it |
| `video/*/src*`, `video/r12/art`, `video/r13/art`, `video/r14/art`, `video/r14o/art`, `video/r14*/parts/**` (code, art, npz) | the approved art and layers the chain loads |
| `video/r13/work/lip/*.wav`, `video/r14/work/lip14f/*.wav` | lip flap inputs the chain reads |
| all `.py`, `.sh`, `.md`, `.json`, `.html`, logs | build, splice and check scripts; reports (in git) |
| `sound/r14n/` | the final mix: `mix_r14n.py`, `reel-r14n.wav`, `stems-r14n-{voice,music,scene}.wav` (next round's base) |
| `sound/r14m/` | r14n's base stems and `reel-r14m.wav` (mix_r14n reads them) |
| `sound/r14/stems-r14k-*.wav`, `sound/r14/mix_*.py` | mix_r14n reads `stems-r14k-music.wav` |
| `sound/score/src/` | the score source (bansuri alap) |
| `sound/hook/`, `sound/s2/` to `sound/s10/`, `sound/r2src/`, `sound/r13/airport/`, `sound/r11/stems/voice.wav` | scene layers and voice stems; the chain's lip flap reads several |
| `sound/r14/s9-line/cand*`, `listen-*.wav`, `work-v4/r14v4-s09b-a/stems/voice-s9.wav` | scene 9 line candidates and the take used |
| `voice/` (363 MB) | all voice takes (kept whole: the stems are built from them) |
| `art/` (2.4 GB, less rejected/alt folders) | generation sources and raws of approved frames; not all traceable to a picked frame, so kept |
| `board/frames/`, current version of every Studio frame in `board/studio/versions/`, `status.json`, `events.jsonl` | the approved board and refs |
| `cover/cover-A-final*.png`, `guide-A-final.png`, `cover-A*`, `bg-A.png`, `build_covers.py`, `fonts/`, `outpaint/` | cover A (posted) and how it was made |
| `reviews/**/*.md`, `*.json`, sheets under 2 MB | QA, blind and visual reports |
| `~/Desktop/darwaza-cover.png` | cover copy |

## DELETED (folder / pattern, size)
| Folder | What | Files | Size |
|---|---|---|---|
| `art/r14` | rejected / alternative art | 15 | 28 MB |
| `art/r14s5` | rejected / alternative art | 9 | 21 MB |
| `board/reviews` | board review media >= 2 MB | 26 | 149 MB |
| `board/studio` | Studio older version (superseded) | 231 | 500 MB |
| `board/work-r8-mummy30` | board work folder | 26 | 40 MB |
| `cover/{cover,bg,guide}-B/C/D*` | cover option not picked (B/C/D) | 18 | 33 MB |
| `reviews/qa-hook-v6-frames` | QA frame dump / work | 12 | 22 MB |
| `reviews/qa-hook-v7c-frames` | QA frame dump / work | 7 | 7 MB |
| `reviews/qa-r5b-visual-frames` | QA frame dump / work | 1658 | 994 MB |
| `reviews/qa-r6-visual-frames` | QA frame dump / work | 48 | 113 MB |
| `reviews/r11` | QA frame dump / work | 34 | 35 MB |
| `reviews/r14` | QA frame dump / work | 36 | 12 MB |
| `reviews/r14` | review media >= 2 MB | 26 | 237 MB |
| `reviews/r14l` | QA frame dump / work | 73 | 68 MB |
| `reviews/r14l` | review media >= 2 MB | 3 | 28 MB |
| `reviews/r14m` | QA audio work | 2 | 54 MB |
| `reviews/r14m` | QA frame dump / work | 1529 | 511 MB |
| `reviews/r14m` | review media >= 2 MB | 5 | 37 MB |
| `reviews/r14m-needs-yes.png` | review media >= 2 MB | 1 | 5 MB |
| `reviews/r14n` | QA audio work | 3 | 77 MB |
| `reviews/r14n` | QA frame dump / work | 1380 | 477 MB |
| `reviews/r14n` | review media >= 2 MB | 9 | 54 MB |
| `reviews/r14n-n9-hand-pallu.png` | review media >= 2 MB | 1 | 3 MB |
| `reviews/r14n-needs-yes.png` | review media >= 2 MB | 1 | 6 MB |
| `reviews/r14o` | review media >= 2 MB | 2 | 19 MB |
| `sound/r10` | old round mix / stems (superseded by r14n stems) | 4 | 267 MB |
| `sound/r11` | old round mix / stems (superseded by r14n stems) | 3 | 172 MB |
| `sound/r12` | old round mix / stems (superseded by r14n stems) | 4 | 233 MB |
| `sound/r13` | old round mix / stems (superseded by r14n stems) | 19 | 1,156 MB |
| `sound/r14` | old round mix / stems (superseded) | 15 | 823 MB |
| `sound/r14` | s9 line take work (picked take kept) | 78 | 4,851 MB |
| `sound/r4` | old round mix / stems (superseded by r14n stems) | 4 | 71 MB |
| `sound/r6` | old round mix / stems (superseded by r14n stems) | 4 | 91 MB |
| `sound/r7` | old round mix / stems (superseded by r14n stems) | 4 | 92 MB |
| `sound/r8` | old round mix / stems (superseded by r14n stems) | 4 | 89 MB |
| `sound/r9` | old round mix / stems (superseded by r14n stems) | 4 | 141 MB |
| `video/hook` | superseded render / spliced part clip | 10 | 103 MB |
| `video/r10` | render work / frame dump | 33 | 84 MB |
| `video/r10` | superseded render / spliced part clip | 1 | 165 MB |
| `video/r11` | render work / frame dump | 42 | 91 MB |
| `video/r11` | superseded render / spliced part clip | 2 | 282 MB |
| `video/r12` | render work / frame dump | 201 | 499 MB |
| `video/r12` | superseded render / spliced part clip | 2 | 268 MB |
| `video/r13` | render work / frame dump | 71 | 162 MB |
| `video/r13` | superseded render / spliced part clip | 2 | 279 MB |
| `video/r14` | render work / frame dump | 23 | 54 MB |
| `video/r14` | superseded render / spliced part clip | 3 | 394 MB |
| `video/r14m` | superseded render / spliced part clip | 16 | 2,189 MB |
| `video/r14n` | superseded render / spliced part clip | 14 | 1,322 MB |
| `video/r14o` | superseded render / spliced part clip | 10 | 1,452 MB |
| `video/r14p` | render work / frame dump | 189 | 753 MB |
| `video/r14p` | superseded render / spliced part clip | 2 | 353 MB |
| `video/r4` | render work / frame dump | 5 | 9 MB |
| `video/r4` | superseded render / spliced part clip | 1 | 44 MB |
| `video/r5` | render work / frame dump | 3 | 5 MB |
| `video/r5` | superseded render / spliced part clip | 1 | 49 MB |
| `video/r6` | render work / frame dump | 9 | 14 MB |
| `video/r6` | superseded render / spliced part clip | 1 | 54 MB |
| `video/r7` | render work / frame dump | 106 | 266 MB |
| `video/r7` | superseded render / spliced part clip | 1 | 54 MB |
| `video/r8` | render work / frame dump | 46 | 107 MB |
| `video/r8` | superseded render / spliced part clip | 1 | 55 MB |
| `video/r9` | render work / frame dump | 147 | 378 MB |
| `video/r9` | superseded render / spliced part clip | 1 | 89 MB |
| `video/s2` | render work / frame dump | 4 | 3 MB |
| `video/s2` | superseded render / spliced part clip | 6 | 63 MB |
| `video/s3` | render work / frame dump | 8 | 78 MB |
| `video/s3` | superseded render / spliced part clip | 5 | 115 MB |
| `~/Desktop/darwaza-r14n.mp4`, `~/Desktop/darwaza-r14o.mp4` | old Desktop renders | 2 | 240 MB |
