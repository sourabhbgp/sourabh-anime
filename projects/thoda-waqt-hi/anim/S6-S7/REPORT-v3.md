# Scenes 6+7 v3 FINAL (worker build67b, 2026-11-17)

Files: `S6S7-v3.mp4` (24 fps, 474 frames, 19.75 s), `S6S7-v3-30fps.mp4` (592 frames), `S5S6-join-v3.mp4` (Scene 5
v5 from its file 9.35, then v3 at 30 fps). Watch: http://127.0.0.1:8771/S6-S7/watch.html (top section).
Contact sheet 2 fps: `work/contact-v3-2fps.jpg`. QA frames: `work/qa-S6S7-v3/`, `work/qa-S6S7-v3-30fps/`.
Build: `render_v3.sh` (+ `work/post_v3.sh`), `build_s6s7.py --v3 --moves walk,kitchen`.

## What is in it
| t (scene) | picture | from |
|---|---|---|
| -0.35 to 0.35 | Scene 5 dissolves into the lane | Scene 5 **v5**'s own out-handle (`build_s5_v5.frame`, was v2) |
| 0 to 2.5 | the walk + gate, video model seed 777, raw | `moves/walk/` (moves/hook.py, only walk) |
| 2.5 to 9.2 | S6-02, S6-03, S6-04 | as v2 |
| 9.2 to 12.6 | the kitchen | **GIF v2** (`kitchen/gif2/hook.py`, its READY.md); flame, steam, bulb, back window on P1's positions |
| 12.6 to 13.3 | P4 two-shot laugh, eyes open, laugh mouths from the cut E1 laugh takes (0.95 s / 1.10 s with their fades) | `kitchen/plates/P4.png` |
| 13.3 | the lean: 4-frame soft cut P4 > P5 | |
| 13.3 to 14.0 | P5 still (crop 92%); her laugh tail to 13.7, then her smile | `kitchen/plates/P5.png` |
| 14.0 to 16.0 | slow pull back on P5 (92% > 100%, ease in) | |
| 15.0 to 16.0 | dissolve P5 > X | `kitchen/plates/S7-03x-v2.png` (= frames/S7-03x-v2 at plate size) |
| 15.0 to 16.82 | X pulls 90% > 100%, eases out and **stops on the final C chord (16.82)** | |
| 16.82 to 19.40 | last hold: still camera; drips, rings, the wet shimmer, the lamps and the window breathing; the eave drip lands 17.38 (picture left, the lamp side, as the mix) | |
| last 6 frames | fade 6/7 > 1/7 ending on the last frame (no black frame) | |
P6 is not used; no old S7-0x plate appears anywhere.

## Audio: one fix (head only)
`audio/S6-S7/S6S7-v5-E1.wav` was mixed at 21:25, before Scene 5 was remixed to v5 (21:55). Its first 0.70 s carry
Scene 5's stems sample-exact by design, so they were Scene 5's OLD stems: the handover residual against S5 v5 was
-16 dB (no match). Re-ran `END_V=E1 mix_s67.py` unchanged: only file 0.00 to 0.70 s changed; from 0.70 s on the file
is bit-identical to the approved E1 (diff 0), `timing-v5-E1.json` identical. Handover residual now -35 dB (the rest is
the lane bed rising under the dissolve, as designed). Approved originals kept in the session scratchpad
(`E1-approved/`). The 24 fps file was remuxed onto the final wav.

## Scripted QA
| check | 24 fps | 30 fps |
|---|---|---|
| frames / duration | 474 / 19.75 s | 592 / 19.73 s |
| black | none | none |
| flash (flicker_scan) | 0 | 0 |
| dropout | 0 | 0 |
| loudness | -15.6 LUFS, TP -1.8 dBFS | -15.6 LUFS, TP -1.8 dBFS |
| silence > 1 s under -45 dB | none | none |
| freezedetect (n 0.003, 1.5 s) | none | **17.15 to 19.18 (scene t)**: the still-camera last hold. Not a stuck frame: ~10% of pixels change every 0.5 s (drips, rings, shimmer, window); per-frame step at 30 fps is under the detector's noise floor. The hold is still by the approved plan (DIRECTOR-SHORTER option A). |
| S5S6-join-v3 | 22.4 s, -15.3 LUFS | |

Mouths (strips in the QA folder): "Mummy! Kahan ho?" per syllable (as v2); kitchen "Dho liye!" / "Chal hat!" = gif2's
approved charts; P4 his and her laugh open on their bursts and close as the cut takes fade (his by 13.2, hers by 13.7);
P5 her last laugh pulse 13.4 to 13.65, then her plate smile; his P5 smile throughout. Eyes open in P4, P5, X.
Noted, unchanged: her P4 mouth goes to "half" ~3 frames before her laugh sound (12.61; the take's breath before its
onset; v2 behaved the same); his laugh at 12.24 is under the potato (gif2 READY.md open item); the ladle tap lands near,
not on, his wrist (gif2 open item).

## Code changes
- `build_s6s7.py`: `--v3` = E1 clock (`timing-v5-E1.json`, audio `S6S7-v5-E1.wav`, wide 16.82); the ending shots P4 /
  P5 / X with their cameras; the 6-frame fade; S5 v5 out-handle; laugh charts from the cut takes; the gif2 hook for
  `kitchen` (moves/hook.py for walk).
- `layers_s67.py`: `use_v3(eave=)` puts the one eave drip on the lamp-side drip at the mix's time.
- `qa_s6s7.py`: v3 shot map, strips, last-hold sheet and motion measure. `render_v3.sh`: S5 v5 + E1 for the join.
