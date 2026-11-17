# Scenes 6+7 v6 (worker build6, 2026-11-18 00:5x; ANIM-BRIEF-S6-S7-V6.md + Sourabh's QA additions)

`S6S7-v6.mp4` (24 fps, 430 frames, 17.92 s), `S6S7-v6-30fps.mp4` (538 frames), `S5S6-join-v6.mp4` (the S5 > S6 join,
built exactly as v5's: Scene 5 v5 to 12.0 + this file, 0.2 s crossfade). Render: `render_v6.sh`
(`build_s6s7.py --v5 --v6 --moves walk,kitchen --tag v6`), audio `audio/S6-S7/S6S7-v7-E1walk.wav` unchanged.

## What changed from v5 (and nothing else)
1. **Kitchen = `kitchen/shoulder2/`** (approved by Sourabh 00:5x; its RESULT.md): the seven redrawn drawings, the steady
   shoulder. `build_s6s7.py` reads the kitchen hook from `kitchen/<--kitchen>` (default `shoulder2` with `--v6`, `gif2`
   without, so v5 still rebuilds). The 30 fps file gets the same drawings: the hook places the 24 fps drawings by their
   `frame24` numbers on either output rate (as v5's 30 fps did with gif2).
2. **QA-FULL-FINAL #4**: the S6-02 feet > S6-03 hall soft cut is now a 4-frame soft cut (4/24 s, the same centre; was
   8/30 s). The cameras are unchanged. Two mixed frames remain (v5 had five); the big legs no longer sit over the small figure.
   Strip: `work/proof-v6/softcut-v6.jpg` (v5: `softcut-v5.jpg`).
3. **QA-FULL-FINAL #6**: the hall call's mouth closes 2 frames earlier after "Mummy!" (HIM63 on the v3 clock: slight 4.89,
   closed 4.95; 24 fps chart ee 116-117, slight 118, closed from 119; was closed from 121). Strips `work/proof-v6/mouth-v5.jpg`
   / `mouth-v6.jpg`.

## Proof (`proof_v6.py`, `work/proof-v6-24.json` / `-30.json`)
- **Audio:** decoded PCM identical to v5 at both rates (md5 equal).
- **Picture:** every frame decoded against v5. Changed runs: the soft cut (24: file 59-63; 30: 73-79), the mouth (24: 83-85,
  30: 104-107; only the mouth block changes, 17-22 against 3-4 elsewhere), and the kitchen drawings (24: 211-217, 222-230,
  238-267 = shoulder2's own `check.json`; 30: 264-272, 278-288, 298-336). One run flagged by the scan at v3 6.54 (the S6-03 >
  S6-04 dissolve, mean 1.02-1.6) is x264 noise: its largest 32x24 block difference is 4.8, the same level as unchanged frames.
  Every other frame matches v5 (median 0.53 = the same picture through x264).
- **Scene QA** (`qa_s6s7.py`, `work/qa-v6*.log`): the same as v5. 0 flash and 0 dropout frames, -15.4 LUFS, TP -1.8. No silence.
  The only freeze is the designed final hold (15.88 to the end).
