# Reel eight close: KEEP and DELETE lists

Made 2026-11-09 for closing reel eight (posted). Nothing is deleted yet. Final: `render/film-NEW4.mp4` (posted copy `render/post/reel08-bai-tho.mp4`, cover `render/covers/cover-A2.png`).

Scope: the 27509 untracked files under `projects/everyday-ai-totli-zabaan-hi/` (75.0 GB). Git-tracked files (scripts, cue/timing json, notes, reports) are never listed and stay. Machine lists (paths from the repo root, untracked only): `close-delete.txt`, `close-keep.txt`. KEEP goes to HF with `scripts/media.py push`.

## 1. Summary

| | Files | GB |
|---|---:|---:|
| **DELETE total** | **26542** | **70.58** |
| **KEEP total** | **967** | **4.43** |

### DELETE by category

| Category | Files | GB |
|---|---:|---:|
| audio-s1-test/: old Scene 1 test mixes and stems | 1481 | 21.21 |
| render/ top level: old film versions and previews (FINAL..FINAL4, NEW1-NEW3, UNCUT, H1, s1-s5/s1-s6 drafts) | 138 | 11.25 |
| build/ other: old scene builds (fall, up*, final*, s4redo, s6*, s78*, e1-states, f2, f3, n45-fix) | 1531 | 9.79 |
| audio-*: superseded mixes, stems and check wavs (S1 L1-L5, S4 L1-L2, S4S5 v1-v10, old narrator takes, s1-s3, s4-old/new, t1) | 896 | 7.22 |
| build/qa-*, s1test-*: QA frame dumps of old tests | 11250 | 3.57 |
| hook-test/: old hook experiment (art, frames, mixes) | 2495 | 3.15 |
| render/fix-ending, fix-walk: old walk/ending versions, pM2 frames, previews, sheets | 354 | 2.77 |
| build/fix-*: walk/ending frame dumps, segments, probes | 425 | 1.97 |
| video*/: HyperFrames draft projects | 2132 | 1.95 |
| board/chatgpt: rejected and superseded art (rounds r6-r19, s1-polish extras, s1-redo, s2/s3, old s4, s4-polish/keys/story, s6/s7 story, mouths, pats) | 998 | 1.81 |
| render/ QA images, music previews, audio clips | 426 | 1.37 |
| render/s1-light, s4-light: old scene versions and QA frames | 86 | 0.92 |
| render/work-*: captured frame dump | 1835 | 0.79 |
| media/: unused voice takes, sfx sources and music candidates | 1411 | 0.76 |
| board/ other: e-konte, pencil frames, frame rounds, uploads | 705 | 0.64 |
| build/s1-light*, s4-light, s1redo: unused prep plates, debug and tmp images | 265 | 0.59 |
| build/new1, new2: caches and NEW1-NEW3 master wavs (rebuilt from kept inputs) | 13 | 0.52 |
| music/: unused tracks and previews | 66 | 0.28 |
| misc: other | 5 | 0.02 |
| misc: .DS_Store and __pycache__ | 30 | 0.00 |

### KEEP by group

| Group | Files | GB |
|---|---:|---:|
| 1. Final film and post | 6 | 0.44 |
| 2. Direct inputs of build/new2/assemble_new2.py | 13 | 0.90 |
| 3. Scene files muxed with their final mixes | 3 | 0.04 |
| 4. Scene 1 (S1L-v3.4) sources | 237 | 0.55 |
| 5. Scene 4 (S4L-v5) sources | 133 | 0.35 |
| 6. Scene 5 walk (WALK4) sources | 8 | 0.33 |
| 7. Ending (ENDING4) and narrator sources | 320 | 1.50 |
| 8. Voice takes, sfx and music used by the final (cue files and scene builders) | 154 | 0.15 |
| 9. Scenes 5-8 source drawings (ChatGPT originals) | 93 | 0.16 |

## 2. Flags and limits

- **Scenes 5 to 8 are editable only from FINAL5 on.** Their picture comes from `render/film-FINAL5.mp4` (kept) through the walk4 and ending4 fixes. The older FINAL3 lineage (video-e*, build/up, build/final*, build/s6*, build/s78*, S4S5 stems, film-FINAL..FINAL4) is deleted; the drawings (board/chatgpt/s5-keys, s6-final, s7-final, s8-final, s4-final/I7-socket), voice picks, sfx and music they used are kept.
- **`render/fix-ending/pM3/` (306 files, 1.04 GB) and `render/fix-ending/film-FINAL5-ending2.mp4` (0.29 GB): kept, flagged.** `build/fix-ending3/assemble4.py` reads them to make ending4. The rig json passed to `render_m3.py` for pM3 is not recorded anywhere (several `rig*.json` in build/fix-ending), so pM3 cannot be regenerated exactly. ending4.mp4 itself is kept, so both may go if the ending (icons, fade) will never be re-edited: that frees 1.33 GB more.
- **Derived plates kept as is:** `build/s1-light-v3/plates|masks`, `build/s1-light/prep/...`, `build/s1redo/opening/`, `build/s4-light/prep/...` are kept exactly as the runtime trace read them (exact reproduction), not regenerated from board art. Untraced prep outputs in those folders are deleted.
- **`render/fix-walk/film-FINAL5-walk3.mp4` is deleted.** `build/fix-walk4/assemble4.py` takes only its audio track; that audio is `build/fix-walk2/audio/film-FINAL5-walk3.wav` (kept). Re-running assemble4 needs a one-line change to read the wav.
- **`build/new2/cache/` and `film-NEW2/NEW3.wav` are deleted:** assemble_new2.py rebuilds the cache from kept inputs (FINAL5.wav, ending3.wav, walk3.wav, the narrator music stem, Wounded, In This Moment). Its tracked `combined.json` / `s5-clean.json` stay.
- **Scene mp4 audio:** `S1L-v3.4.mp4` carries `mix-S1-L5.wav`, `S4L-v5.mp4` carries `mix-S4-L2.wav` (the assembler swaps in L6 / L3). Both kept so the scene renders can be remade bit-for-bit.
- **Unclassified files: none.** Every untracked file matched a rule.
- **Not heard or opened:** classification is by script tracing, not by viewing.

## 3. How the KEEP set was traced

- `build/new2/assemble_new2.py` (NEW4 args from `build/new2/report-audio-NEW4.json`: `render/s4-light/S4L-v5.mp4 --wav audio-s4-light/mix-S4-L3.wav --s1 render/s1-light/S1L-v3.4.mp4 --s1-wav audio-s1-light/mix-S1-L6.wav`): every path constant and default.
- `make_s1l34.py` (import chain make_s1l33/32/31/3, crane2) and `make_s4l5.py` (make_s4l3/2/1): imported with a tracer that logs every file read (open, cv2.imread, PIL, soundfile, ffmpeg args) and rendered all 852 / 1152 frames in memory, writes blocked.
- `fix-walk4/make_walk4.py` + `fix-walk/walklib.py` + `assemble4.py`, `fix-ending3/render_m3.py` + `fix-ending/rigM.py` + `assemble4.py` + `ending3_audio.py`: read by hand.
- Audio: every media path in `cues-L6.json`, `cues-S4L3.json`, `cues-S4S5v7/v10.json`, `audio-s6/build_s6.py`, `audio-s7/build_s78.py`, `build_s78n_v4.py`.
- Check: every input path in assemble_new2.py, make_s1l34.py, make_s4l5.py, fix-walk4/assemble4.py and fix-ending3/assemble4.py is in KEEP or tracked, except outputs and `film-FINAL5-walk3.mp4` (see flags).

## 4. KEEP list

Paths relative to `projects/everyday-ai-totli-zabaan-hi/`.

### 1. Final film and post

- **cover background read by build/covers/make_covers.py for A2**
  - `build/covers/bg-A2.png` (2.5 MB)
- **master wav of the final (assemble_new2.py output)**
  - `build/new2/film-NEW4.wav` (43.1 MB)
- **chosen cover A2**
  - `render/covers/cover-A2.png` (2.4 MB)
- **the final (posted master)**
  - `render/film-NEW4.mp4` (219.6 MB)
- **posted copy, posted cover, caption**
  - `render/post/cover.png` (2.4 MB)
  - `render/post/reel08-bai-tho.mp4` (171.1 MB)

### 2. Direct inputs of build/new2/assemble_new2.py

- **Scene 1 mix (--s1-wav)**
  - `audio-s1-light/mix-S1-L6.wav` (8.2 MB)
- **Scene 4 mix (--wav)**
  - `audio-s4-light/mix-S4-L3.wav` (11.1 MB)
- **Scene 4 music stem (default stems-S4-L3/music.wav)**
  - `audio-s4-light/stems-S4-L3/music.wav` (11.1 MB)
- **narrator music stem (#9 music -2 dB under the narrator)**
  - `audio-s7/stems-n-v4-N-v4-2/music.wav` (19.3 MB)
- **WALK_WAV**
  - `build/fix-walk2/audio/film-FINAL5-walk3.wav` (47.8 MB)
- **S1_TRACK In This Moment (S1 music tail)**
  - `media/music/s1s3-c17-in-this-moment.wav` (20.2 MB)
- **WOUNDED (music subtraction at the S4/S5 join)**
  - `music/v4/tracks/km-wounded.mp3` (8.1 MB)
- **F5_WAV**
  - `render/film-FINAL5.wav` (47.8 MB)
- **END_WAV**
  - `render/fix-ending/film-FINAL5-ending3.wav` (48.7 MB)
- **END4: ending picture frames 4568..5074**
  - `render/fix-ending/film-FINAL5-ending4.mp4` (313.0 MB)
- **WALK4: Scenes 5-8 picture frames 2589..4567**
  - `render/fix-walk/film-FINAL5-walk4.mp4` (298.1 MB)
- **Scene 1 picture (--s1)**
  - `render/s1-light/S1L-v3.4.mp4` (27.7 MB)
- **Scene 4 picture (positional arg)**
  - `render/s4-light/S4L-v5.mp4` (41.3 MB)

### 3. Scene files muxed with their final mixes

- **S1L-v3.4 picture + L6 mix (EDL "muxed scene file")**
  - `render/s1-light/S1L-v3.4-L6.mp4` (27.7 MB)
- **shot tables of the kept S1 render (v3.3 json is read by make_s1l34.py)**
  - `render/s1-light/S1L-v3.4-contact.png` (12.1 MB)
- **shot table and contact of the kept S4 render**
  - `render/s4-light/S4L-v5-contact.jpg` (3.5 MB)

### 4. Scene 1 (S1L-v3.4) sources

- **Whole folders (every untracked file in them is kept)**
  - `board/s1-light/` (12 files, 7.6 MB): art references for Scene 1
  - `board/chatgpt/s1-light/` (135 files, 211.2 MB): Scene 1 art (named folder: s1-light incl. v2, v3, ib, pat)
  - `board/chatgpt/s1-opening/` (12 files, 51.3 MB): opening art (named folder)
  - `audio-s1-light/stems-S1-L6/` (20 files, 163.6 MB): stems of the final Scene 1 mix (for remixing)
- **audio muxed into S1L-v3.4.mp4 by make_s1l34.py (AUDIO = mix-S1-L5)**
  - `audio-s1-light/mix-S1-L5.wav` (8.2 MB)
- **read when make_s1l34.py renders all 852 frames (runtime trace)**
  - `audio-s1-light/stems-S1-L3/voices.wav` (7.6 MB)
  - `board/chatgpt/s1-polish/K-10a.png` (1.8 MB)
  - `board/chatgpt/s1-polish/K-10c.png` (1.8 MB)
  - `board/chatgpt/s1-polish/K-10r3.png` (1.8 MB)
  - `board/chatgpt/s1-polish/K-10r6.png` (1.8 MB)
  - `board/chatgpt/s1-polish/K-10r8.png` (1.8 MB)
  - `board/chatgpt/s1-polish/K-11d.png` (1.9 MB)
  - `build/s1-light-v3/masks/D_eyes.png` (0.0 MB)
  - `build/s1-light-v3/masks/D_lids.png` (0.0 MB)
  - `build/s1-light-v3/masks/D_mouth.png` (0.0 MB)
  - `build/s1-light-v3/masks/H_eyes.png` (0.0 MB)
  - `build/s1-light-v3/masks/H_lids.png` (0.0 MB)
  - `build/s1-light-v3/masks/P_eyes.png` (0.0 MB)
  - `build/s1-light-v3/masks/P_hand.png` (0.0 MB)
  - `build/s1-light-v3/masks/P_lids.png` (0.0 MB)
  - `build/s1-light-v3/masks/P_mouth.png` (0.0 MB)
  - `build/s1-light-v3/masks/Q_eyes.png` (0.0 MB)
  - `build/s1-light-v3/masks/Q_hand.png` (0.0 MB)
  - `build/s1-light-v3/masks/Q_lids.png` (0.0 MB)
  - `build/s1-light-v3/masks/Q_mouth.png` (0.0 MB)
  - `build/s1-light-v3/masks/T_eyes.png` (0.0 MB)
  - `build/s1-light-v3/masks/T_hand.png` (0.0 MB)
  - `build/s1-light-v3/masks/T_lids.png` (0.0 MB)
  - `build/s1-light-v3/masks/T_mouth.png` (0.0 MB)
  - `build/s1-light-v3/plates/D-base.png` (2.6 MB)
  - `build/s1-light-v3/plates/D-closed.png` (2.6 MB)
  - `build/s1-light-v3/plates/D-hurt.png` (2.6 MB)
  - `build/s1-light-v3/plates/H-base.png` (2.6 MB)
  - `build/s1-light-v3/plates/H-closed.png` (2.6 MB)
  - `build/s1-light-v3/plates/P-ai.png` (2.3 MB)
  - `build/s1-light-v3/plates/P-base.png` (2.3 MB)
  - `build/s1-light-v3/plates/P-closed.png` (2.3 MB)
  - `build/s1-light-v3/plates/P-down.png` (2.3 MB)
  - `build/s1-light-v3/plates/P-drain.png` (2.3 MB)
  - `build/s1-light-v3/plates/P-lift.png` (2.3 MB)
  - `build/s1-light-v3/plates/P-mid.png` (2.3 MB)
  - `build/s1-light-v3/plates/Q-base.png` (2.2 MB)
  - `build/s1-light-v3/plates/Q-lift.png` (2.2 MB)
  - `build/s1-light-v3/plates/Q-mid.png` (2.2 MB)
  - `build/s1-light-v3/plates/Q-sad.png` (2.2 MB)
  - `build/s1-light-v3/plates/T-base.png` (2.4 MB)
  - `build/s1-light-v3/plates/T-closed.png` (2.4 MB)
  - `build/s1-light-v3/plates/T-lift.png` (2.4 MB)
  - `build/s1-light-v3/plates/T-sad.png` (2.4 MB)
  - `build/s1-light/prep/plates/M1.png` (2.4 MB)
  - `build/s1-light/prep/plates/M2.png` (2.4 MB)
  - `build/s1-light/prep/plates2/C1.png` (2.1 MB)
  - `build/s1-light/prep/plates2/C2.png` (2.1 MB)
  - `build/s1-light/prep/walk/walk2_2.png` (2.3 MB)
  - `build/s1redo/opening/LV.png` (1.1 MB)
  - `build/s1redo/opening/RF.png` (0.2 MB)
  - `build/s1redo/opening/W1.png` (11.2 MB)
  - `build/s1redo/opening/W2.png` (8.9 MB)
  - `build/s1redo/opening/W2valid.png` (0.0 MB)
- **opening still read by build/s1redo/opening/prep.py and rig.py**
  - `board/chatgpt/s1-polish/K-03t1__closed.png` (1.9 MB)
- **prep reports read by the S1 builders**
  - `build/s1-light/prep/mask_G.png` (0.1 MB)
- **opening crane plates and geometry (whole folder, small)**
  - `build/s1redo/opening/D3.png` (5.9 MB)

### 5. Scene 4 (S4L-v5) sources

- **Whole folders (every untracked file in them is kept)**
  - `build/s4-light/new/` (25 files, 51.6 MB): Scene 4 new art (named folder: cry2, v5 CRY2-WIDE, ...)
  - `board/chatgpt/s4-light/` (57 files, 114.9 MB): Scene 4 art (named folder, incl. v2/)
- **audio muxed into S4L-v5.mp4 (make_s4l5 uses v2.AUD = mix-S4-L2)**
  - `audio-s4-light/mix-S4-L2.wav` (11.1 MB)
- **stems of the final Scene 4 mix (music.wav is an assembler input)**
  - `audio-s4-light/stems-S4-L3/foley.wav` (11.1 MB)
  - `audio-s4-light/stems-S4-L3/nomusic.wav` (11.1 MB)
  - `audio-s4-light/stems-S4-L3/pre-limiter.wav` (11.1 MB)
  - `audio-s4-light/stems-S4-L3/room.wav` (11.1 MB)
  - `audio-s4-light/stems-S4-L3/voice-dry.wav` (5.5 MB)
  - `audio-s4-light/stems-S4-L3/voices.wav` (11.1 MB)
- **night room bed referenced by cues-S4L3.json**
  - `audio-s4-s5/amb-night-S4S5v6.wav` (12.6 MB)
- **art references for Scene 4**
  - `board/s4-light/refs/FINAL5-scene4-sheet.jpg` (0.8 MB)
  - `board/s4-light/refs/S7-01-door.png` (1.9 MB)
  - `board/s4-light/refs/S7-02-her.png` (2.0 MB)
- **read when make_s4l5.py renders all 1152 frames (runtime trace)**
  - `build/s4-light/prep/BELL-HAND-A.png` (2.0 MB)
  - `build/s4-light/prep/BH_b.png` (2.0 MB)
  - `build/s4-light/prep/BH_c.png` (2.0 MB)
  - `build/s4-light/prep/C2E_CLOSED.png` (2.5 MB)
  - `build/s4-light/prep/C2E_HALF.png` (2.5 MB)
  - `build/s4-light/prep/C2E_ROLL.png` (2.6 MB)
  - `build/s4-light/prep/C2E_WELL.png` (2.6 MB)
  - `build/s4-light/prep/C2E_WET.png` (2.6 MB)
  - `build/s4-light/prep/C2M_AI.png` (2.7 MB)
  - `build/s4-light/prep/C2M_B.png` (2.7 MB)
  - `build/s4-light/prep/C2M_E.png` (2.6 MB)
  - `build/s4-light/prep/C2M_PART.png` (2.6 MB)
  - `build/s4-light/prep/C2M_TA.png` (2.7 MB)
  - `build/s4-light/prep/C2T_ROLL.png` (2.5 MB)
  - `build/s4-light/prep/CRY2-BASE.png` (2.7 MB)
  - `build/s4-light/prep/CRY2-CANVAS.png` (5.0 MB)
  - `build/s4-light/prep/END-WIDE-B.png` (2.1 MB)
  - `build/s4-light/prep/LOOKA.png` (2.2 MB)
  - `build/s4-light/prep/LOOKA_b.png` (2.2 MB)
  - `build/s4-light/prep/LOOKA_bl.png` (2.2 MB)
  - `build/s4-light/prep/N-MASTER.png` (2.2 MB)
  - `build/s4-light/prep/N-MASTER_bl.png` (2.2 MB)
  - `build/s4-light/prep/REACH-A.png` (2.4 MB)
  - `build/s4-light/prep/REACH_b.png` (2.4 MB)
  - `build/s4-light/prep/REACH_c2.png` (2.4 MB)
  - `build/s4-light/prep/REACH_c3.png` (2.4 MB)
  - `build/s4-light/prep/STR.png` (2.6 MB)
  - `build/s4-light/prep/STR_bl.png` (2.6 MB)
  - `build/s4-light/prep/SWALLOW-A.png` (2.7 MB)
  - `build/s4-light/prep/SWW_1.png` (2.6 MB)
  - `build/s4-light/prep/SWW_2.png` (2.7 MB)
  - `build/s4-light/prep/SWW_SWALLOW-B.png` (2.7 MB)
  - `build/s4-light/prep/SWW_SWB-MID.png` (2.6 MB)
  - `build/s4-light/prep/TIP-A2.png` (2.0 MB)
  - `build/s4-light/prep/TIP_b.png` (2.0 MB)
  - `build/s4-light/prep/TIP_c2.png` (2.1 MB)
  - `build/s4-light/prep/masks/C2_eyes.png` (0.0 MB)
  - `build/s4-light/prep/masks/C2_mouth.png` (0.0 MB)
  - `build/s4-light/prep/masks/C2_paste.png` (0.1 MB)
  - `build/s4-light/prep/masks/C2_tear.png` (0.0 MB)

### 6. Scene 5 walk (WALK4) sources

- **walk drawings (shots.json files)**
  - `board/chatgpt/s5-walk/A-feet-v3.png` (1.7 MB)
  - `board/chatgpt/s5-walk/B-hand.png` (1.7 MB)
  - `board/chatgpt/s5-walk/C-chest-v5.png` (1.7 MB)
- **the new walk middle that assemble4.py splices into FINAL5**
  - `build/fix-walk4/mid4.mp4` (12.1 MB)
- **plates rendered by make_walk4 via walklib.up_of**
  - `build/n45-fix/N5-08.png` (6.1 MB)
  - `build/up/N5-03a.png` (5.1 MB)
  - `build/up/N5-03b.png` (5.5 MB)
- **FINAL5 picture: source of walk4 (assemble4.py segments it) and of every walk/ending re-render (walklib FINAL5)**
  - `render/film-FINAL5.mp4` (299.9 MB)

### 7. Ending (ENDING4) and narrator sources

- **Whole folders (every untracked file in them is kept)**
  - `render/fix-ending/pM3/` (306 files, 1.04 GB): FLAG: rendered pull-out frames read by assemble4.py; the rig json used for render_m3.py is not recorded, so they cannot be regenerated exactly
- **old narrator pre-limiter subtracted by ending3_audio.py**
  - `audio-s7/stems-n-N-short-3/pre-limiter.wav` (18.0 MB)
- **final narrator mix stems (music.wav is an assembler input)**
  - `audio-s7/stems-n-v4-N-v4-2/foley.wav` (19.3 MB)
  - `audio-s7/stems-n-v4-N-v4-2/narrator.wav` (19.3 MB)
  - `audio-s7/stems-n-v4-N-v4-2/pre-limiter.wav` (19.3 MB)
  - `audio-s7/stems-n-v4-N-v4-2/room.wav` (19.3 MB)
  - `audio-s7/stems-n-v4-N-v4-2/voices.wav` (19.3 MB)
- **layers read by render_m3.py / rigM.py**
  - `build/fix-ending/HW.png` (10.1 MB)
  - `build/fix-ending/W_rep.png` (7.7 MB)
  - `build/fix-ending/gain.npy` (18.9 MB)
  - `build/up-s78/S8-10c-wide.png` (11.3 MB)
- **narrator take used (N-v4-2)**
  - `media/voice/s9/N-v4-2-edit.wav` (1.8 MB)
  - `media/voice/s9/N-v4-2-req.txt` (0.0 MB)
  - `media/voice/s9/N-v4-2.mp3` (0.2 MB)
- **FLAG: source of ending4 frames 0..4768 (assemble4.py SRC); needed only to re-run assemble4 (icons, fade)**
  - `render/fix-ending/film-FINAL5-ending2.mp4` (302.5 MB)

### 8. Voice takes, sfx and music used by the final (cue files and scene builders)

- **Whole folders (every untracked file in them is kept)**
  - `media/voice/s6/` (29 files, 2.3 MB): Scene 6 and 7 voice takes (small folders, read by build_s6.py / build_s78.py by take name)
  - `media/voice/s7/` (10 files, 1.0 MB): Scene 6 and 7 voice takes (small folders, read by build_s6.py / build_s78.py by take name)
  - `media/voice/s4/picks/` (38 files, 10.7 MB): chosen voice takes (picks/ folders)
  - `media/voice/s3/picks/` (11 files, 2.0 MB): chosen voice takes (picks/ folders)
  - `media/voice/hook-v3/picks/` (15 files, 6.5 MB): chosen voice takes (picks/ folders)
- **Scene 6 room bed source read by build_s6.py**
  - `audio-s4-s5/stems-S4S5v9/room.wav` (18.1 MB)
- **final per-scene mixes of Scenes 6-8 (small, the last stage before FINAL)**
  - `audio-s6/scene6-mix.wav` (6.9 MB)
  - `audio-s7/scene78n-v4-mix.wav` (14.5 MB)
- **referenced by the final cue files or the Scene 5-8 audio builders**
  - `media/music/candidates/in-this-moment.mp3` (8.0 MB)
  - `media/sfx/hook-v3/fan-tick-long.wav` (1.9 MB)
  - `media/sfx/hook-v3/fx-button-palm.wav` (0.0 MB)
  - `media/sfx/hook-v3/fx-door-creak-open.wav` (0.1 MB)
  - `media/sfx/hook-v3/fx-glass-clang.wav` (0.1 MB)
  - `media/sfx/hook-v3/fx-pat-1.wav` (0.0 MB)
  - `media/sfx/hook-v3/fx-pat-2.wav` (0.0 MB)
  - `media/sfx/hook-v3/fx-pat-3.wav` (0.0 MB)
  - `media/sfx/hook-v3/vx-beta-exhale.wav` (0.1 MB)
  - `media/sfx/hook/amb-mainroad-far.wav` (0.6 MB)
  - `media/sfx/hook/fx-cord-tap-1.wav` (0.0 MB)
  - `media/sfx/hook/src/fs-856380.ogg` (1.7 MB)
  - `media/sfx/s2-s3/amb-street-base-80.wav` (7.7 MB)
  - `media/sfx/s2-s3/fan-air-s1s3-long.wav` (7.5 MB)
  - `media/sfx/s2-s3/fx2-arm-slack.wav` (0.1 MB)
  - `media/sfx/s2-s3/fx3-clothes-out.wav` (0.1 MB)
  - `media/sfx/s2-s3/fx3-glass-down.wav` (0.0 MB)
  - `media/sfx/s2-s3/fx3-glass-rim.wav` (0.0 MB)
  - `media/sfx/s4-s5/club-phone.wav` (1.2 MB)
  - `media/sfx/s4-s5/fan-air-s4s5.wav` (6.3 MB)
  - `media/sfx/s4-s5/fx4-click-press-1.wav` (0.0 MB)
  - `media/sfx/s4-s5/fx4-click-press-2.wav` (0.0 MB)
  - `media/sfx/s4-s5/fx4-click-rel-1.wav` (0.0 MB)
  - `media/sfx/s4-s5/fx4-click-rel-2.wav` (0.0 MB)
  - `media/sfx/s4-s5/fx4-cloth-settle.wav` (0.1 MB)
  - `media/sfx/s4-s5/fx4-heel-sheet.wav` (0.1 MB)
  - `media/sfx/s4-s5/fx5-door-swing.wav` (0.1 MB)
  - `media/sfx/s4-s5/fx5-key.wav` (0.0 MB)
  - `media/sfx/s4-s5/fx5-latch.wav` (0.0 MB)
  - `media/sfx/s4-s5/fx5-phone-clatter.wav` (0.0 MB)
  - `media/sfx/s4-s5/fx5-plastic-hand.wav` (0.0 MB)
  - `media/sfx/s4-s5/fx5-step-a.wav` (0.0 MB)
  - `media/sfx/s4-s5/fx5-step-b.wav` (0.0 MB)
  - `media/sfx/s4-s5/fx5-step-c.wav` (0.0 MB)
  - `media/sfx/s4-s5/fx5-step-d.wav` (0.0 MB)
  - `media/sfx/s4-s5/fx5-thud.wav` (0.0 MB)
  - `media/sfx/s4-s5/fx5-torch-click.wav` (0.0 MB)
  - `media/sfx/s4-s5/fx5-tug.wav` (0.0 MB)
  - `media/sfx/s4-s5/fx5-zip-give.wav` (0.1 MB)
  - `media/sfx/s6/src/fs-690626.wav` (12.5 MB)
  - `media/sfx/s7/src/fs-631541.wav` (0.1 MB)
  - `media/voice/s4/word-v2/peak-test-A.wav` (0.7 MB)
  - `music/v3/tracks/sb-she-moved-mountains.mp3` (12.5 MB)
  - `music/v3/tracks/wc-grieg-aases-death-musopen.ogg` (7.3 MB)
- **Scene 6 sfx: babble picks, json, sources named in build_s6.py**
  - `media/sfx/s6/src/fs-676889.wav` (20.5 MB)
  - `media/sfx/s6/toddler-babble-1.wav` (0.4 MB)
  - `media/sfx/s6/toddler-babble-2.wav` (0.4 MB)
  - `media/sfx/s6/toddler-babble-3.wav` (0.4 MB)

### 9. Scenes 5-8 source drawings (ChatGPT originals)

- **Whole folders (every untracked file in them is kept)**
  - `board/refs/` (31 files, 40.1 MB): character / set references used to draw the kept art
  - `board/chatgpt/s5-keys/` (23 files, 42.3 MB): final art of Scenes 5-8 (editable only from FINAL5 on; these are the drawings)
  - `board/chatgpt/s6-final/` (13 files, 26.0 MB): final art of Scenes 5-8 (editable only from FINAL5 on; these are the drawings)
  - `board/chatgpt/s7-final/` (7 files, 13.3 MB): final art of Scenes 5-8 (editable only from FINAL5 on; these are the drawings)
  - `board/chatgpt/s8-final/` (18 files, 39.5 MB): final art of Scenes 5-8 (editable only from FINAL5 on; these are the drawings)
- **final art of Scenes 5-8 (editable only from FINAL5 on; these are the drawings)**
  - `board/chatgpt/s4-final/I7-socket.png` (1.6 MB)

