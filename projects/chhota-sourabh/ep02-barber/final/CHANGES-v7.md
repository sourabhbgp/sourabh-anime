# Ep 02 final v7: v6 baseline by subtraction (builder notes, 2026-11-28)

Brief: `../BASELINE-BRIEF.md`. No new drawings: v6's plate, registered faces, hair map and later shots only.
Cue sheet: `v7-cues.md`.

| File | What |
|---|---|
| `out/preview-sarjo-v7.mp4` | PRIVATE: picture + scissors/brush sounds + the song from frame 0. 15.43 s, -15.1 LUFS, TP -2.8 |
| `out/final-v7-nomusic-clean.mp4` | Edits base: scissors and brush sounds only. -19.8 LUFS, TP -2.0 |
| `out/final-v7-sheet.jpg` | Every 9th frame with frame number and time |

## What changed from v6
- **Opening 6.87 s -> 3.50 s** (`v7/open/build_open_v7.py`, frames in `v7/timeline7.py`): one plate with one slow push,
  no inserts. Dropped: the nose extreme close-up (the "spider"), the wink-smile frames, the see-through cape hand, the
  "> <" scrunch and head jerk, the barber-face insert, the give-up hold and the silence beat. Kept: clean frame 0, the
  clump landing (forehead + lashes + cheek), one light face (half lids, nose twitch) that tightens (scrunch builds,
  pout), the tuft beat (cross-eyed, pff, hop, lands back), eyes slide to the brush. Two snips now carry all 190 hairs.
- **Hair falls 9 to 12 frames** (v6: 5 to 8): clump 1 10 frames, the tuft 11, the rest 9 to 12, the hop 12.
- **From the brush insert on: v6 unchanged** (same frame files, hard links). Reel 18.80 -> 15.43 s, P 10.07 -> 6.70 s.
- **Sound** (`v7/sound/mix_v7.py`): song from frame 0 as preview v4 (one contiguous stretch, soft fade-in, natural
  fade on the held last note, v4 rides); only scissors and brush sounds on top. Snip 1 and 2 sit on song beats; snip 2
  on the "Sar" downbeat.

## Checks
- 9 hard cuts (105, 129, 177, 201, 249, 329, 359, 379, 403), no black frames; held identical frames only at 360 and
  404 to 410 (v6's, the last shot's ease start). Opening frames checked at full size and on the 2-frame strip.
- All 12 sound cues land within 1 to 2 frames of their picture (onset check on the clean file).
- Not heard by ear; no blind QA run (owed by the orchestrator).

## Known
- The first tightening (nose scrunch over half lids, 0.9 to 1.4 s) is subtle at phone size; the clear tighten is
  after the tuft lands back (2.6 to 2.9 s).
- At 1.3 to 1.5 s the second snip's hair falls as one big shower across his eyes (the cause is on screen, but busy).
- The last shot still plays its pff/hop picture with no sound (brief: only scissors and brush).
- Strokes 2 and 3 are 13 and 21 dB under stroke 1 (v4/v6 levels, unchanged).

## Rebuild (from `ep02-barber/`)
```
cd final/v7/open && uv run --with opencv-python-headless --with numpy --with scipy python build_open_v7.py && cd ../../..
../../../.venv-parler/bin/python final/build_v7.py
../../../.venv-voice/bin/python final/v7/sound/mix_v7.py
```
