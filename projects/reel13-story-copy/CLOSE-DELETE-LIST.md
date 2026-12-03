# Reel 13 "Poora" close: KEEP and DELETE lists

Made 2026-12-02 after posting. **Nothing is deleted yet.** Final: `media/final/poora-final.mp4` (picture copied from the
approved `media/view/FULL-v5.mp4`), cover A `cover/cover-A.png`, caption `CAPTION.md`.

Scope: the 8155 untracked files under `projects/reel13-story-copy/` (13.82 GB). Git-tracked files
(128: scripts, seq.json, notes, Scene 1 briefs and QA) are never listed and stay. Nothing outside this folder is
reel-13-only media (`brand/characters/chhota-sourabh` (other series) and `brand/characters/lead` (brand lead art from 2026-11-28, no reel 13 file reads it) are left out).
Machine lists (group, bytes, path relative to this folder): `close-delete.tsv`, `close-keep.tsv`, `close-ask.tsv`.
KEEP goes to HF with `media.py push`; text files in KEEP are committed to git instead.

## 1. Summary

| | Files | GB |
|---|---:|---:|
| **DELETE** | **5451** | **8.89** |
| KEEP | 2241 | 4.69 |
| Ask Sourabh (section 5) | 463 | 0.24 |

**Total freed by DELETE: 8.89 GB** (9.13 GB if every ask item goes too).

## 2. What the final used (how KEEP was traced)

- `media/full/join_full.py s456-step2-v4b FULL-v5 HALF1-v5` (qa/HALF2-FIX1-BUILD.md): `media/half1/HALF1-v5.mp4` +
  `s456anim/out/s456-step2-v4b.mp4` (**v4b, not v4**: v4 had a one-frame edge pop and was never shared; v4b = v3 with
  38.8-48.5 s re-rendered as `out/v4bp-end.mp4`, spliced by stream copy) on `media/full/FULL-mix.wav`.
  `media/full/FULL-v5.mp4`, `media/view/FULL-v5.mp4` are byte-identical (md5); the view copy is kept.
- `media/half1/join_half1.py s3-step2-v5 HALF1-v5 s2-step2-v6 s1-step2-v6` (s3anim/touchb/render-v5.log, qa/HEADALIGN.md):
  `s1anim/out/s1-step2-v6.mp4` + `s2anim/out/transition-s2-step2-v6.mp4` (day2_transition.py: plate `S0-class-desk`,
  audio `media/s2/day2-transition.wav`, Scene 2's first frame) + `s2anim/out/s2-step2-v6.mp4` + `s3anim/out/s3-step2-v5.mp4`
  on `media/half1/HALF1-mix.wav`. `PART1-v5.mp4` = `HALF1-v5.mp4`, `PART2-v4.mp4` = `s456-step2-v4b.mp4` (md5).
- Picture: `s1anim/build.py`, `s2anim/build.py`, `s3anim/build.py`, `s456anim/build.py` were each run whole (every frame,
  writes and ffmpeg blocked) under a tracer that logged every file read (open, PIL, numpy, fonts, ffmpeg inputs). Each
  build's last edit is older than the render that went into the final, so the trace matches what was rendered. Kept:
  every HD file read, the drawing each one is upscaled from (`shots/<id>/` per the seq.json read, `board/frames/`, the
  Scene 2 fan layers `s2anim/fix1/fan04-crop.png` + `fanspin-a.png`, the Scene 3 door key, the end wide
  `endwide2/ENDWIDE2-B2.png`, the end blink `s456anim/work-lead/ew2-blink-eyes.png`).
- Audio: `sound/s1/build_s1.py`, `s2/build_s2.py`, `half1/build_half1.py`, `half2/build_half2.py` (FULL-mix = HALF1
  premaster + HALF2 premaster). Every source they name: 28 freesound files, `media/s1/src/music/km-At Rest.mp3`, 15
  voice takes (S1 bully-1, son; S2 bully-t2, kid2-t1; S3 v2 maa1-maa-c, maa2-maa-c, boy3-single-f, boy4-single-e,
  maa5-maa-a; S4 s4bully-e, s4boy-e; S6 v3 s6l1-v3h, s6l2-v3b, s6l3-v3a, s6l3-v3b for the in-breath). S1/S2 mixes
  and all stems of s1, s2, half1, half2 stay (they are build inputs and muxed into the scene renders).
  `sound/s3/build_s3.py` (old Scene 3 timing) is not in the chain: build_half1 rebuilds Scene 3 from the voice takes.
- Not heard or opened: classification is by script tracing and file names, not by viewing.

## 3. DELETE, by group (one command each, run from the repo root; not run)

Each command deletes exactly the group's paths from `close-delete.tsv`.

### D01. scene work folders: agents' work, frame dumps, check strips: 3884 files, 3,961.2 MB

| Folder | Files | MB |
|---|---:|---:|
| `s3anim/refsheets/` | 1374 | 1,136.9 |
| `s1anim/work-a/` | 306 | 473.6 |
| `s456anim/work-d/` | 339 | 406.4 |
| `s456anim/work-fix/` | 211 | 325.2 |
| `s456anim/work-c/` | 498 | 298.9 |
| `s3anim/work-a/` | 494 | 237.8 |
| `s3anim/fix1/` | 92 | 200.9 |
| `s3anim/work-c/` | 117 | 184.3 |
| `s3anim/work-b/` | 95 | 147.3 |
| `s2anim/work-a/` | 94 | 127.3 |
| `s3anim/touchb/` | 44 | 97.1 |
| `s456anim/work-endwide/` | 31 | 89.1 |
| `s456anim/work-b/` | 64 | 70.3 |
| `s2anim/tools-b/` | 48 | 58.5 |
| `s456anim/work-a/` | 42 | 54.7 |
| 3 more folders | 35 | 52.9 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D01"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D02. media: old full/half renders and view copies: 15 files, 1,376.9 MB

| Folder | Files | MB |
|---|---:|---:|
| `media/full/` | 5 | 695.9 |
| `media/view/` | 6 | 447.0 |
| `media/half1/` | 4 | 234.1 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D02"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D03. scene hd/: upscales not read by the final build: 193 files, 896.8 MB

| Folder | Files | MB |
|---|---:|---:|
| `s456anim/hd/` | 70 | 326.9 |
| `s1anim/hd/` | 59 | 287.9 |
| `s3anim/hd/` | 52 | 223.2 |
| `s2anim/hd/` | 12 | 58.8 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D03"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D04. scene shots/: drawings not in any seq.json (replaced options, raw sheets): 309 files, 666.8 MB

| Folder | Files | MB |
|---|---:|---:|
| `s1anim/shots/` | 223 | 509.6 |
| `s2anim/shots/` | 50 | 77.7 |
| `s456anim/shots/` | 23 | 52.9 |
| `s3anim/shots/` | 13 | 26.5 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D04"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D05. scene renders: older versions, step 1, previews, partial renders: 32 files, 627.1 MB

| Folder | Files | MB |
|---|---:|---:|
| `s456anim/out/` | 9 | 246.4 |
| `s2anim/out/` | 11 | 160.4 |
| `s1anim/out/` | 7 | 116.7 |
| `s3anim/out/` | 5 | 103.6 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D05"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D06. board/studio/versions: Studio version history (approved copies are in board/frames): 220 files, 500.9 MB

| Folder | Files | MB |
|---|---:|---:|
| `board/studio/` | 220 | 500.9 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D06"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D07. art/sN: generation outputs, edits, pairs, contact sheets (finals copied into board/frames and shots): 162 files, 278.7 MB

| Folder | Files | MB |
|---|---:|---:|
| `art/s3/` | 77 | 141.0 |
| `art/s6/` | 52 | 88.1 |
| `art/s4/` | 15 | 27.3 |
| `art/s1/` | 4 | 11.2 |
| `art/s5/` | 13 | 9.0 |
| `art/s2/` | 1 | 2.2 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D07"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D08. media previews and join tests: 19 files, 136.3 MB

| Folder | Files | MB |
|---|---:|---:|
| `media/preview/` | 4 | 116.1 |
| `media/s2/` | 13 | 10.7 |
| `media/s1/` | 1 | 6.0 |
| `media/s2s3-join.wav` | 1 | 3.5 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D08"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D09. scene out/: check images and stills: 132 files, 111.0 MB

| Folder | Files | MB |
|---|---:|---:|
| `s456anim/out/` | 131 | 111.0 |
| `s3anim/out/` | 1 | 0.0 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D09"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D10. media/s3: old Scene 3 mix and stems (pre-retiming; rebuilt in build_half1): 20 files, 109.2 MB

| Folder | Files | MB |
|---|---:|---:|
| `media/s3/` | 20 | 109.2 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D10"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D11. music/src: score candidates (At Rest is read from media/s1/src/music): 9 files, 85.0 MB

| Folder | Files | MB |
|---|---:|---:|
| `music/` | 9 | 85.0 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D11"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D12. cover: options B, C, D, guides and backgrounds: 19 files, 44.3 MB

| Folder | Files | MB |
|---|---:|---:|
| `cover/` | 19 | 44.3 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D12"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D13. media/*/src: sfx candidates not used: 12 files, 35.7 MB

| Folder | Files | MB |
|---|---:|---:|
| `media/s2/` | 12 | 35.7 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D13"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D14. voice: unused takes, tone tests, auditions: 248 files, 34.3 MB

| Folder | Files | MB |
|---|---:|---:|
| `voice/s456/` | 95 | 13.4 |
| `voice/s3/` | 70 | 13.1 |
| `voice/audition/` | 52 | 3.1 |
| `voice/lead-young/` | 7 | 1.7 |
| `voice/s2/` | 12 | 1.6 |
| `voice/son-sad/` | 8 | 1.1 |
| `voice/refkids/` | 3 | 0.2 |
| `voice/s1/` | 1 | 0.1 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D14"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D15. qa and reviews: check images: 25 files, 20.3 MB

| Folder | Files | MB |
|---|---:|---:|
| `qa/sourabh/` | 7 | 13.2 |
| `qa/s1-v2-visual/` | 1 | 4.9 |
| `qa/half1-motion/` | 16 | 1.6 |
| `reviews/` | 1 | 0.7 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D15"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D16. art: superseded sheets: 2 files, 5.1 MB

| Folder | Files | MB |
|---|---:|---:|
| `art/sheets/` | 2 | 5.1 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D16"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D17. endwide2: end-wide option A and rejected outpaint: 2 files, 2.5 MB

| Folder | Files | MB |
|---|---:|---:|
| `endwide2/` | 2 | 2.5 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D17"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D18. scratch: __pycache__: 55 files, 0.5 MB

| Folder | Files | MB |
|---|---:|---:|
| `__pycache__/` | 1 | 0.1 |
| `s456anim/__pycache__/` | 2 | 0.1 |
| `s1anim/tools-b/` | 5 | 0.0 |
| `s456anim/work-b/` | 5 | 0.0 |
| `s456anim/work-c/` | 4 | 0.0 |
| `s1anim/work-a/` | 3 | 0.0 |
| `s3anim/work-a/` | 3 | 0.0 |
| `s3anim/__pycache__/` | 1 | 0.0 |
| `s2anim/tools-b/` | 3 | 0.0 |
| `s3anim/work-b/` | 4 | 0.0 |
| `s456anim/work-d/` | 4 | 0.0 |
| `s456anim/work-a/` | 3 | 0.0 |
| `s2anim/work-a/` | 2 | 0.0 |
| `s1anim/__pycache__/` | 2 | 0.0 |
| `s2anim/__pycache__/` | 1 | 0.0 |
| 9 more folders | 12 | 0.1 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D18"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D19. imgqueue: job files and outputs (copied into shots): 71 files, 0.1 MB

| Folder | Files | MB |
|---|---:|---:|
| `imgqueue/` | 71 | 0.1 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D19"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

### D20. scratch: agent marker files: 22 files, 0.0 MB

| Folder | Files | MB |
|---|---:|---:|
| `voice/s456/` | 20 | 0.0 |
| `s456anim/out/` | 1 | 0.0 |
| `board/studio/` | 1 | 0.0 |

```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="D20"{print $3}' close-delete.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

Notes on DELETE:
- Scene `hd/` and `shots/`: only the HD files the final builds read and the drawings they come from are kept; older
  upscales (e.g. `s1anim/hd/01/01-v15..v21`), `pre-tears` HD and drawings no seq.json uses (shots 62 and 63 were cut
  from the reel, raw sheets, replaced options) go.
- Scene work folders (`work-a..d`, `work-fix`, `work-endwide`, `fix1..3`, `touchb`, `tools-b`, `refsheets`): agents' raw
  outputs, in-between sheets, `chk/` strips and `dump-*` frame dumps. Their text (tools, notes, reports, jobs) stays.
- `art/sN/` (edits, pairs, pre-* backups, contact sheets) and `board/studio/versions/`: the approved results are the
  copies in `board/frames/` and the scene `shots/`; no final build reads these. Every pre-* folder is unused by the final.
- Covers: only A is kept (cover-A + its grid/feed crops, bg-A and the font). B, C (the first pick, replaced by A at
  posting), D, the guide overlays and their backgrounds go.
- `media/s2/src/freesound`: 12 sfx candidates no sound builder names. `music/src`: the 9 score candidates
  (incl. a second copy of At Rest; the mix reads `media/s1/src/music/km-At Rest.mp3`).
- Voice: all audition, tone, qa, scripts, full-take and unpicked takes; only the 15 takes above stay.
- `imgqueue/`: job json, done/err markers (outputs already copied into shots). Text logs elsewhere stay as text.

## 4. KEEP, by group

| Group | Files | MB |
|---|---:|---:|
| K01. 2 picture: read by the final builds (traced) | 517 | 2,363.9 |
| K02. 4 picture: source drawings of the traced HD frames (seq.json, plates) | 507 | 1,091.1 |
| K03. 1 final | 8 | 502.9 |
| K04. 3 audio: half and full mixes and stems | 19 | 356.7 |
| K05. 5 approved art: board frames, characters and places | 66 | 151.9 |
| K06. 3 audio: S1/S2 mixes and stems (inputs of the half mixes, muxed in scene renders) | 15 | 107.5 |
| K07. 3 audio: sfx and music sources in the final mix | 29 | 58.5 |
| K08. 6 reference: video and contact sheets | 27 | 16.1 |
| K09. 5 approved art: style refs and sheets | 8 | 14.9 |
| K10. 9 cover A | 6 | 14.7 |
| K11. 3 audio | 1 | 4.7 |
| K12. 0 text (commit to git) | 1022 | 4.6 |
| K13. 5 approved art | 1 | 2.3 |
| K14. 3 audio: voice takes in the final mix | 15 | 1.1 |

Final chain files (group "1 final"): `media/final/poora-final.mp4`, `media/view/FULL-v5.mp4`, `media/half1/HALF1-v5.mp4`,
`s456anim/out/s456-step2-v4b.mp4`, `s1anim/out/s1-step2-v6.mp4`, `s2anim/out/transition-s2-step2-v6.mp4`,
`s2anim/out/s2-step2-v6.mp4`, `s3anim/out/s3-step2-v5.mp4`. Also kept: `board/frames/` (all 69: approved frames,
characters and places), `art/style/`, `art/sheets/S0-tiffins-perfect-cell.png`, `endwide2/ENDWIDE2-B2.png`,
`s456anim/voice-guide.wav` (Scenes 4 to 6 timing guide), `ref/dl/ref.mp4` + `ref/sheet_*.jpg` + `ref/full/`.

## 5. Ask Sourabh

| Group | Files | MB | Question |
|---|---:|---:|---|
| A01. ref audio: extracted audio and demucs stems of the reference | 6 | 94.5 | Reference reel audio (`ref/dl/audio*.wav`, `vocals16`, `music16`, `ref/stems/htdemucs`), all made from `ref/dl/ref.mp4` (kept). Delete? Regenerable. |
| A02. ref/copy: ref vs copy pair frames shown on scene*.html | 153 | 74.3 | The ref-vs-our-frame pairs that `scene2..6.html` and `scenes456.html` show. Delete breaks those pages' images. Keep as the copy record, or delete? |
| A03. splice inputs of s456-step2-v4b (v3 + re-rendered end) | 2 | 68.0 | `s456-step2-v3.mp4` + `v4bp-end.mp4`: v4b (kept) was spliced from them. Only needed to redo the splice. Delete? |
| A04. ref/frames: reference frame dump | 302 | 3.8 | 302 small reference frames (3.8 MB). Keep (cheap) or delete? |

Command for any ask group (replace A01):
```
(cd projects/reel13-story-copy && awk -F'\t' '$1=="A01"{print $3}' close-ask.tsv | tr '\n' '\0' | xargs -0 rm -f --)
```

Also for him: the HD upscales in KEEP (`s*anim/hd/`, 2.36 GB) are exact build reads and can be remade from the kept
drawings with `scripts/upscale_art.sh`. Keeping them makes a re-render bit-exact; dropping them halves the HF upload.
Kept by default.

## 6. After the deletes

`.venv-voice/bin/python scripts/media.py push projects/reel13-story-copy`, commit `MEDIA.json` and the text files,
then `media.py free projects/reel13-story-copy`.
