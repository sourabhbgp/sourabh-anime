# The FINAL build (2026-11-18, worker final, `FINAL-BRIEF-EDITS-FULL.md`)

Scene 1 = v14-steps (footsteps fix) + the approved E3 ending (cut 40.300 / 40.292; extra S1 frames from its own renderer, rain
run on), then S2 v14, S3 v5g, S4 v5, S5 v6, S6+7 v6. `work/run-final.sh` built both rates and ran `qa_join_s1_s7.py`.
**PASS (scripted).** 4520 frames (30) / 3616 (24), both 2:30.667. Every join after the cut moved exactly +3.300 / +3.292 s;
per-join max frame step, click and RMS either side, scene sync (0 ms at 24 fps; 30 fps S5/S6 +20/+15 ms, the designed
1/60 s, as before), S4 > S5 vs the approved join (6.158, unchanged), S5 > S6 vs files (1.82 / 1.79), end vs file (1.65 / 1.74,
last frame luma 6.5 / 6.6), flicker 0 flash and dropout 0 suspect at both rates. No black, no silence; the only freeze is the
designed last hold (2:28.5, 1.9 s). Loudness -15.2 LUFS, LRA 22.8, TP -1.5 (both). The S1 > S2 hard cut: step 62.4 (pre-final
59.6), click 0.006 (file p99.9 0.14). Scene 1 vs the approved E3 cut: picture 0.9 to 1.4 mean abs (encode; the cut lands on the
same frame 1209), sound up to the cut -101 to -122 dB (wav vs wav). Edits export of this film with the songs:
`audio/edits-final/` (listen.html, check-post.json). Pre-final: `thoda-waqt-FULL-pre-final(.mp4|-30fps.mp4)`, `work/pre-final/`.

# The hold rebuild (2026-11-18, worker hold57, `BUILD-BRIEF-S1-HOLD.md`)

S1 > S2 cut 36.42 > **37.0** (on Dil Ki Khamoshi's tonic; `audio/edits-s1s2/AUDIO-QA.md`, approved). `work/run-hold57.sh`
rebuilt both rates and ran `qa_join_s1_s7.py`. **PASS (scripted).** 3537 / 4421 frames (+13 / +17), 2:27.375 / 2:27.367.
Every join after the cut moved exactly +0.542 / +0.567 s; per-join max frame step, click and RMS either side, scene sync
(0 ms at 24 fps; 30 fps S5/S6 +20/+15 ms as before), S5 > S6 vs files, end vs file, flicker (0 flash) and dropout (0 suspect)
all read the same as the pre-hold film. Loudness -15.2 LUFS, LRA 22.2, TP -1.5 (24) / -1.4 (30; pre-hold -1.5). Scene 1
and 2 no-music rebuild residuals -113.8 / -116.8 dB (unchanged). The new S1 end: his push keeps moving, easing (30 fps step
7.2 to 5.6), cut at 37.000 to S2-10's hair (step 59.5, as the old cut's 59.0); strips `work/hold57/s1-end-cut-{24,30}fps.jpg`.
S1 rain: steady -43 dB to 36.9, thinning into the cut as before (main rain extended past its 36.67 stem end with its own
rain from 2.5 s earlier, 0.3 s equal-power crossfade). Pre-hold: `thoda-waqt-FULL-pre-hold(.mp4|-30fps.mp4)`, `work/pre-hold/`.

# Thoda Waqt: the FULL FILM, Scenes 1 to 7: QA report (2026-11-18 01:2x, worker build6; v6 film, final-QA fixes)

`join_s1_s7.py` -> `thoda-waqt-FULL.mp4` (24 fps, 3524 frames, 2:26.83) and `thoda-waqt-FULL-30fps.mp4` (4404 frames,
2:26.80; the Edits file). Sources: **S1 v13, S2 v14, S3 v5g, S4 v5, S5 v6, S6+7 v6**, audio `S6S7-v7-E1walk.wav`. The v5 film
(join8, below) is kept as `thoda-waqt-FULL-v5film(.mp4|-30fps.mp4)`. Logs `work/build6/`; QA `qa-s7-24.json` / `qa-s7-30.json`;
diff against the v5 film `work/build6/film_diff.py` -> `film-diff-24.json` / `-30.json`.

**Verdict: PASS (scripted).** Every scripted check reads the same as the v5 film within encode noise, at both rates. Length
is 3524 / 4404 frames, -15.2 LUFS, LRA 22.2, TP -1.5. 0 flash and 0 dropout frames. No black or silence. The only freeze
is the designed final hold (2:24.67, 1.9 s). Joins 1-5 max step / median are within 0.05 of v5's, and S5 > S6 vs files is
1.82 / 2.80. A/V sync is unchanged. **Audio:** the decoded PCM is identical to the v5 film at both rates.

What changed against the v5 film (the decoded frames, full res where small), and nothing else:
| QA-FULL-FINAL | Fix (source) | Film frames that change (24 fps / 30 fps) |
|---|---|---|
| #3 | S1 top view > hands: 5-frame soft cut, centre 29.0 (S1 v13, fixq) | 0:28.58-0:29.46 (686-707 / 857-884), block max 39.5 |
| #2 | S3 friend B's closed mouth: a firm lip line (S3 v5g, fixq) | 1:35.5-1:38.3 in B's mouth box (2292-2359, 50 frames / 2874-2948, 66) |
| #4 | S6-02 feet > S6-03 hall: 4-frame soft cut (was 8/30 s), same centre (S6+7 v6) | 2:11.29-2:11.54 (3151-3157 / 3937-3945) |
| #6 | Hall call: the mouth closes 2 frames earlier after "Mummy!" (S6+7 v6) | 2:12.38-2:12.46 (3177-3179 / 3970-3973), mouth block 17-22 vs 2-4 |
| (approved 00:5x) | Kitchen = shoulder2, the seven redrawn drawings, the steady shoulder (S6+7 v6) | 2:17.71-2:20.17 (3305-3364 / 4130-4225) |
Elsewhere the scan finds only re-encode noise (block max at most 2.7) in the GOPs around those fixes, in S1's re-encoded GOP
(0:24.3-0:36.4) and in S3's tail at 30 fps. These are not picture changes. Strips for #4/#6: `S6-S7/work/proof-v6/`; for
#2/#3: `qafix-all.html#finalqa`.

Notes: the 30 fps run again printed ffmpeg "Broken pipe" from a frame reader closed early (as in every earlier run; all 4404
frames decode, 0 dropouts). Open from the final QA (not in this round): the items marked nice-to-have in `QA-FULL-FINAL.md`
other than #2, #3, #4 and #6.

---

# Thoda Waqt: the FULL FILM, Scenes 1 to 7: QA report (2026-11-18 00:2x, worker join8; the QA-fixed scenes)

`join_s1_s7.py` -> `thoda-waqt-FULL.mp4` (24 fps, 3524 frames, 2:26.83) and `thoda-waqt-FULL-30fps.mp4` (4404 frames,
2:26.80; the Edits file). Sources: S1 v12, S2 v14, S3 v5f, S4 v5, S5 v6, S6+7 v5 (`S6-S7/REPORT-v5.md`), audio
`audio/S6-S7/S6S7-v7-E1walk.wav`. Previous build kept as `thoda-waqt-FULL-prev(.mp4|-30fps.mp4)`. QA: `qa_join_s1_s7.py`
-> `qa-s7-24.json` / `qa-s7-30.json`, sheets `work/qa-s7-<fps>/`; logs `work/join8/`. Scenes 1-5 alone:
`thoda-waqt-S1-S5-qafix(.mp4|-30fps.mp4)`, `qa-s5-<fps>-qafix.json`.

**Verdict: PASS (scripted).** No black, no silence, 0 flash / 0 dropout frames at both rates.

| Check | 24 fps | 30 fps |
|---|---|---|
| Length | 3524 frames = 2:26.83, audio 146.84 | 4404 = 2:26.80, audio 146.82 |
| Loudness (MP4) | -15.2 LUFS, LRA 22.2, TP -1.5 dBTP | the same |
| A/V sync vs each scene file | 0 ms all six | 0 ms S1-S4; S5 20 ms, S6S7 15 ms (the designed 1/60 s) |
| Audio rebuilds | S1 (no music) vs v12 wav -113.8 dB; S2 (no ring-out, v14 ride) vs `S2-FINAL-v14.wav` -116.8 dB | the same |
| Live join frames | S2 tail vs builder 0.000; S3 head / tail vs v5f file 2.66 / 3.84 (encode level) | 2.76 / 3.90; S5 heads vs file 2.34 / 3.38 |
| Scene identity (frames vs the new files) | S4 piece vs `S4-v5` 1.72 (vs v4 3.14: the new title); S5 after the dissolve vs `S5-v6` 2.17 | S5 vs `S5-v6-30fps` 2.10 |
| Joins 1-4 (max step / scene median / click) | 59.1 / 8.5 / 0.006 (match cut); 8.9 / 1.7 / 0.001; 9.4 / 5.7 / 0.031; 26.7 / 6.7 / 0.021 | 59.0 / 7.6; 7.4 / 1.4; 7.7 / 5.0; 24.7 / 5.1 |
| S5 > S6 (centre 2:09.267) | max step 9.4; reel vs the two files laid as designed 120 frames mean 1.82, worst 2.80 (S6+7's head draws Scene 5 v5, identical to v6 there); sound residual -20.1 dB (the lane bed, by design); step 0.16 = Scene 5's own laugh, as before | 150 frames mean 1.79, worst 2.47 |
| End 2:26.83 | last 3 s = the S6S7 file (mean 1.65); last frame luma 6.5, no black; sound -55 dB in the last 50 ms | 1.74; luma 6.6; -58 dB |
| freezedetect | 2:24.67 to the end (1.9 s): the designed still hold on the house after the final chord (as `S6-S7/REPORT-v5.md`) | 2:24.60, 2.0 s, the same |

Notes: the 30 fps run printed ffmpeg "Broken pipe" from a frame reader closed early (the same as the v3 run's log;
the file decodes all 4404 frames, 0 dropouts). `qa_join_s1_s7.py` now compares Scene 5 against the plan's file (it was
hard-coded to S5 v5); its `s4s5_vs_join_v5` (24 fps) still compares with the old `S5/S4S5-join-v5.mp4` (S4 v4 title) and
reads 6.2 by design; the S4 piece is checked against `S4-v5` above. Open from the scene reports: S6+7 v5's turn plate is a
new drawing for Sourabh's eye (`S6-S7/REPORT-v5.md`); the S3 scooter and the S3 phone glow partly in the caption band
(`QAFIX-qa23.md`).

---

# Thoda Waqt: the FULL FILM, Scenes 1 to 7: QA report (2026-11-17 23:1x, worker build67b; earlier run by join7 below)

`join_s1_s7.py` -> `thoda-waqt-FULL.mp4` (24 fps, 3568 frames, 2:28.67) and `thoda-waqt-FULL-30fps.mp4` (4458
frames, 2:28.60; the Edits file). Sources: S1 v11, S2 v13, S3 v5d, S4 v4, S5 v5, S6+7 v3 (`S6-S7/REPORT-v3.md`), audio
`audio/S6-S7/S6S7-v5-E1.wav` (head rebuilt with Scene 5 v5's stems). QA: `qa_join_s1_s7.py` -> `qa-s7-24.json` /
`qa-s7-30.json`, sheets `work/qa-s7-24/`, `work/qa-s7-30/`; audio `audio-s7-<fps>.json`; log `work/full-v3.log`.

**Verdict: PASS (scripted).** No black, no freeze, no silence, 0 flash / 0 dropout frames at both rates.

| Check | 24 fps | 30 fps |
|---|---|---|
| Length | 3568 frames = 2:28.67, audio 148.67 | 4458 = 2:28.60, audio 148.61 |
| Loudness (MP4) | -15.2 LUFS, LRA 22.2, TP -1.6 | the same |
| A/V sync vs each scene file | lag 0 ms all six (S6S7 corr 0.976) | 0 ms S1-S4; S5, S6S7 20 ms (the designed 1/60 s) |
| Joins 1 to 4 | as the approved S1-S5 film; S4 > S5 vs `S5/S4S5-join-v5.mp4` mean 1.87 (encode level) | as before |
| S5 > S6 (centre 2:09.267) | max step 9.3, settles at Scene 6's own; reel vs the two files laid as designed: 120 frames mean 2.08, worst 3.0; Scene 6 frame 0 vs Scene 5 frame 288 encode level. Sound: residual -20 dB relative under the crossfade (the lane bed coming in, by design); sample step 0.16 is Scene 5 v5's own laugh 29 ms before the handover (not a seam) | 150 frames mean 2.13, worst 2.96 |
| End 2:28.67 | the reel's last 3 s = the S6S7 file's (mean 1.71); the camera stops on the final chord at 2:26.09; last frame = the scene's 6-frame fade at 1/7 (luma 6.4), no black frame; sound to -63 dB in the last 50 ms | the same |

Minors: the 30 fps 17 ms (unchanged, below); delivery loudness -15.2 (set after the Edits music). The full-film
freezedetect finds no freeze (the S6S7 30 fps file alone flags its still-camera last hold; see `S6-S7/REPORT-v3.md`).

---

# Thoda Waqt: the FULL FILM, Scenes 1 to 7: QA report (worker "join7", 2026-11-17)

`join_s1_s7.py` -> `thoda-waqt-FULL.mp4` (24 fps) and `thoda-waqt-FULL-30fps.mp4` (the Edits file,
`thoda-waqt-FULL-for-edits.md`). Scenes 6+7 = `S6-S7/S6S7-v1.mp4` (+30fps, `S6-S7/REPORT-v1.md`: PASS, 6 minors), audio
`audio/S6-S7/S6S7-FINAL-music.wav`. Joins 1 to 4 come from `join_s1_s5.py` unchanged (imported). QA script
`qa_join_s1_s7.py`, numbers `qa-s7-24.json` / `qa-s7-30.json`, audio `audio-s7-24.json` / `audio-s7-30.json`, plans
`plan-s7-<fps>.json`, strips `work/qa-s7-24/`, `work/qa-s7-30/` (one sheet per join + `join-End.jpg` + `last-frame.png`).
The join code was first proven on the silent prep (`work/test-s7-24-tail25.mp4`, the last 25 s, `--s6 ... --tail 25`).

**Verdict: PASS.** No critical, no major. Minors: the 30 fps 17 ms (below) and delivery loudness (below); Scenes 6+7's
own 6 minors stay as `S6-S7/REPORT-v1.md` lists them (walk dip, held feet, reach/tap on one drawing, his mouth in S7-03a,
the lean not drawn, the 1.4 s inside > outside dissolve).

| Check | 24 fps | 30 fps |
|---|---|---|
| Probe / length (plan = file) | 1080x1920 H.264, AAC 48 kHz stereo; 3606 frames = 2:30.250, audio 150.25 | 4506 = 2:30.200, audio 150.21 |
| blackdetect / freezedetect 1.5 s / silencedetect -45 dB 1 s | none / none / none | none / none / none |
| flicker_scan / dropout_scan (every frame) | 0 / 0 | 0 / 0 |
| Loudness (MP4) | -15.6 LUFS, LRA 21.2, TP -1.6, short-term max -10.5 | the same |
| A/V sync against each scene file (envelope xcorr) | lag 0 ms for all six (S6S7 corr 0.975) | 0 ms S1 to S4; S5 and S6S7 20 ms (the designed 1/60 s) |
| Joins 1 to 4 | identical to the S1 to S5 run: step 59 on the cut / 1.7 > 9.0 / 6.6 > 9.4 / 5.6 > 27.2; clicks 0.007 / 0.0005 / 0.030 / 0.021; S4 > S5 against `S5/S4S5-join-v2.mp4` 1.87 (re-encode level) | 59 / 1.4 > 7.4 / 5.0 > 7.7 / 4.7 > 24.6 |
| **S5 > S6 dissolve, centre 2:09.267** (30 fps 2:09.217) | step rises smoothly 4.8 > 9.5 and settles at Scene 6's own 7.1; the friends' laugh into the wet lane, one drawing each side, no face over a face, no doubled or skipped frame (`work/qa-s7-24/join-S5-S6.jpg`); reel against the two files laid as designed: 120 frames, mean 2.04, worst frame 3.0 (encode level) | 4.5 > 7.6; 150 frames, 2.11, worst 2.95 (`work/qa-s7-30/join-S5-S6.jpg`) |
| S5 > S6 sound | Simple Duet carries on, -17.3 / -16.4 dB either side, click 0.049 (file 99.9th percentile 0.136); speech level Scene 5 -15.7 / Scene 6+7 -15.7 LUFS (within 1 LU); the two files under the 0.2 s crossfade line up at lag 0, the S6S7 limiter settling in its first 120 ms moves the sum at most +0.18 dB | -17.2 / -16.5, 0.044 |
| **End 2:30.25** (30 fps 2:30.20) | the slow pull back to the house across the lane, the crawl to the last frame (frame step 1.8, the crawl and drips; the reel's last 3 s = the S6S7 file's, mean 1.65); last frame the lit window and the gate, luma 57, no black, no hold (`work/qa-s7-24/last-frame.png`); sound: the chord at -24 to -25 dB to 0.1 s before the end, then the scene's own fade (-31, -41 dB) | the same (-37 dB in the last 50 ms) |

Minor, 30 fps only: Scene 5's picture sits 1/60 s (17 ms) before its sound (Scene 5 starts at Scene 4's frame 217.5;
the sound stays sample-exact so the music has no jump). Scene 6 starts on a whole Scene 5 frame (360), so Scenes 6 and 7
keep the same 17 ms. Under half a frame, sound slightly late, inside lip sync. Fix if wanted: lay the sound from Scene 5
on 17 ms earlier at 30 fps (the music shifts 17 ms inside the S4 > S5 0.2 s crossfade).

Minor, delivery: -15.6 LUFS, not -14. The join rule (pre-limiter peak at most 3 dB over the ceiling) sets the gain:
Scenes 1 and 2 have no music yet (LRA 21). Set the delivery level after the Edits music is on.

Not run: QuickTime end-to-end play (no screen; the frame counts, every-frame flicker/dropout scans and the sync check
cover a frozen stream-copy join, which this is not: every frame is re-encoded); `check_framing.py` (no new overlays).
The film-wide prop list across the new join: he leaves the stall in the denim jacket, black tee and shorts, and walks
the lane in the same (S6-01), barefoot from S6-03; night and wet after the stall's evening light, as Scene 6+7's
approved plan.

What is good (keep): the S5 > S6 handover needs no rebuild (Scene 6+7's file draws the stall from Scene 5 v2's own
builder at the same times); the music runs as one track from Scene 3 to the last chord; the film ends on the picture.

---

# Join S1 to S5: report (workers "join5" / "join5b", 2026-11-17)

## Update 2026-11-17 (worker "join5b"): Scene 5 v2 added, S4 > S5 join

`join_s1_s5.py` -> `thoda-waqt-S1-S5.mp4` (24 fps) and `thoda-waqt-S1-S5-30fps.mp4`. Scene 5 = `S5/S5-v2.mp4` (+30fps,
`S5/FINAL.md`), audio `audio/S5/S5-FINAL-music.wav`. QA script `qa_join_s1_s5.py`, numbers `qa-s5-24.json` /
`qa-s5-30.json`, audio `audio-s5-24.json` / `audio-s5-30.json`, strips `work/qa-s5-24/`, `work/qa-s5-30/`. The S1 to S4
files are kept. The first 30 fps render had stopped at frame 3865 of 3887 (its pane closed; audio 127.23 s): re-rendered
in full, then both files QA'd.

**Verdict: PASS.** No critical, no major. One minor (30 fps only, below).

| Check | 24 fps | 30 fps |
|---|---|---|
| Length (plan = file) | 3110 frames = 2:09.583; audio 129.583 | 3887 = 2:09.567; audio 129.566 |
| blackdetect / freezedetect / silencedetect -45 dB 1 s | none / none / none | none / none / none |
| flicker_scan / dropout_scan (every frame) | 0 / 0 | 0 / 0 |
| Loudness (MP4) | -16.6 LUFS, LRA 21.3, TP -1.6, short-term max -11.8 | -16.6, 21.2, -1.6, -11.8 |
| A/V sync against each scene file | lag 0 ms for all five (S5 corr 0.986) | 0 ms for S1 to S4; S5 20 ms (the designed 1/60 s, below) |
| S1 > S2, S2 > S3, S3 > S4 | identical to the S1 to S4 run: step 59 on the cut / 1.7 > 9.0 / 6.6 > 9.4; clicks 0.007 / 0.0005 / 0.030 | 59 / 1.4 > 7.4 / 5.0 > 7.7 |
| **S4 > S5 dissolve, centre 1:57.267** (30 fps 1:57.217) | step rises smoothly 5.6 > 27.2 and stays at Scene 5's own motion (24 to 26); title gone before the centre; one drawing each side, no face-over-face (`work/qa-s5-24/join-S4-S5.jpg`) | 4.7 > 24.6, no doubled frame in the live-rendered dissolve (`work/qa-s5-30/join-S4-S5.jpg`) |
| S4 > S5 against the approved `S5/S4S5-join-v2.mp4` (24 fps) | 96 frames, mean diff 1.87 (re-encode level; Scene 5 after the dissolve vs its file: 2.30) | |
| S4 > S5 sound | Simple Duet carries on into Scene 5's lift, -31.7 / -30.2 dB either side, no click (0.021 against the file's 99.9th percentile 0.117) | -31.5 / -30.3, 0.020 |
| End 2:09.58 | 0.55 s fade over his laugh (-16 dB at 129.0 to -37 at 129.5): the draft stops where Scene 6 will join | the same |

Scene 4's own spikes at 1:51.8 to 1:53.5 (frame steps 35 to 47 every ~0.4 s) are the approved Scene 4 design and were
the same in the S1 to S4 run.

Minor, 30 fps only: Scene 5's picture sits 1/60 s (17 ms) before its sound (Scene 5 starts at Scene 4's frame 217.5, the
sound stays sample-exact on Scene 4's clock so the music has no jump). Under half a frame, audio slightly late, inside
lip-sync tolerance. Fix if wanted: lay Scene 5's sound 17 ms earlier at 30 fps (the music then shifts 17 ms inside the
0.2 s crossfade).

Still open from before (orchestrator): delivery loudness -16.6 LUFS, not -14 (set after the Edits music on S1/S2); the
quiet S2 > S3 step; stale v8 S2-16c in `S3/S3-slideshow-v5c.mp4`'s first 0.35 s (the join rebuilds it). Not run: QuickTime
end-to-end play, `check_framing.py` (no new overlays).

---

# Join S1 to S4: report (worker "join", 2026-11-17)

## Update 2026-11-17 (worker "trim2"): Scene 2 v12 (the pause before his lean trimmed by 2.667 s)

The reel was re-run with `S2-slideshow-v12.mp4` (`anim/S2/REPORT-v12.md`, `TRIM-PROPOSAL.md`). `join_s1_s4.py` now
uses: S2_END 28.096; the S2 tail under the S2 > S3 dissolve from `build_slideshow_v12.live` (checked against v12's
`frame()`: diff 0.000); Scene 2's no-music mix from `audio/S2/stems-v12` (with the ring-out it rebuilds
S2-FINAL-v12 to -117 dB); and Scene 3's offset check moved to "0.15 s before Scene 2's end".

**Verdict: PASS.** No critical and no major issues.

| Check | 24 fps | 30 fps |
|---|---|---|
| Length | 2823 frames = 1:57.625 (was 2:00.29) | 3528 = 1:57.600 |
| blackdetect / freezedetect / silencedetect -45 dB 1 s | none / none / none | none / none / none |
| flicker_scan / dropout_scan | 0 / 0 | 0 / 0 |
| Loudness (MP4) | -17.3 LUFS, LRA 21.5, TP -1.6 | the same |
| A/V sync against each scene file | lag 0 ms for all four (S2 corr 0.938) | lag 0 ms (S2 0.935) |
| S1 > S2 match cut 0:36.458 | one clean cut, step 59 on it, click 0.0066: unchanged | 0:36.433, the same |
| S2 > S3 dissolve, centre **1:04.417** | smooth step 1.7 > 9.0, one drawing each side (`work/qa24/join-S2-S3.jpg`), click 0.0005 | centre 1:04.367 |
| S3 > S4 dissolve, centre **1:50.017** | step up to 9.4, click 0.030 (as before) | centre 1:49.983 |
| The trimmed stretch 0:53.3 to 0:58.3 | `work/qa24/trim-v12-sheet.jpg`: she sits, her hand, the closer camera, the lean, with no visible cut | |

The notes below are from the v11 run. They still hold, apart from the times, which `JOINS.md` now gives for v12.


**Verdict: PASS for the joins** (no critical, no major in the join itself). There are three level and scene notes for
the orchestrator (below). No scene's content was changed.

Outputs: `thoda-waqt-S1-S4.mp4` (24 fps, 2887 frames, 2:00.29) and `thoda-waqt-S1-S4-30fps.mp4` (3608 frames,
2:00.27). Join table: `JOINS.md`. Watch page: `watch.html` (linked from `anim/index.html`). Builder: `join_s1_s4.py`.
QA script: `qa_join.py`, with numbers in `qa-24.json` / `qa-30.json` and audio in `audio-24.json` / `audio-30.json`. Join
strips: `work/qa24/`, `work/qa30/`.

## What the join fixed

1. **S2 > S3 dissolve rebuilt.** Scene 3 v5c's file starts mid-dissolve. Its first 0.35 s shows a Scene 2 picture that
   Scene 3's builder drew from Scene 2 **v8**: an older S2-16c drawing at v8's framing (zoom 1.16 against v11's 1.30),
   shown side by side in `work/chk/cmp2.jpg`. Played after S2 v11, the picture would switch to a different drawing
   halfway through the dissolve.
   - Rebuilt from both builders. The S2 side is v11's own frames, plus 6 frames (7 at 30 fps) past its end rendered by
     v11's builder with the push continued and the last sobs drawing held. The S3 side is v5c's first shot rendered live.
   - Checks: the live S2 render matches v11's `frame()` exactly (diff 0.000). The live S3 render steps against the file
     like normal motion (8.4 against 7.5 for the frames inside the file).
2. **No licensed music in the master.** The S1 and S2 mixes were rebuilt from their own stems and master chain without
   the scratch Varun Sunil reprise. Adding it back reproduces the approved files to a residual of -112 dB (S1) and
   -117 dB (S2). The 3 s music fade across S1 > S2 belongs to the Edits tracks.
3. **S3 > S4** follows `join_final()` exactly: S3-12 is rendered live past 45.6, with 0.2 s tri crossfades on the sound.

## Scripted checks (both files)

| Check | 24 fps | 30 fps |
|---|---|---|
| Format | 1080x1920, 24/1, H.264, AAC 48 kHz stereo | 1080x1920, 30/1, the same |
| Length (plan = file) | 2887 frames = 120.292 s; audio 120.291 | 3608 = 120.267; audio 120.266 |
| blackdetect (0.2 s) / freezedetect (1.5 s) | none / none | none / none |
| flicker_scan / dropout_scan (every frame) | 0 flash / 0 suspect | 0 / 0 |
| silencedetect -45 dB, 1 s | none | none |
| Loudness (MP4, after AAC) | **-17.4 LUFS**, LRA 22.0, TP **-1.6 dBTP**, short-term max -11.8 | -17.4, 22.1, -1.6, -11.8 |
| A/V sync: each scene's span of reel audio against its own MP4 (envelope xcorr) | lag 0 ms for all four (corr 0.57*, 0.94, 0.993, 0.977) | lag 0 ms for all four |
| Mono fold-down | about 0.3 dB loss | |

\*S1 is 0.57 only because its scene file carries the scratch music that the master leaves out. The voice and rain
still line up at 0 ms.

## Every join, frame by frame (strips: every frame from 6 before to 12 after; dissolves across their whole length)

| Join | Picture | Sound |
|---|---|---|
| 1 S1 > S2 hard match cut, 0:36.458 (30 fps 0:36.433) | One clean cut, hair on hair, same framing and size, S2 then turns to its zoom out (`work/qa24/join-S1-S2.jpg`). Frame step 59 on the cut itself (a cut), 3.7 and falling after it, no double frame, no jump. The near-still frame about 0.2 s after the cut (step 0.5 / 0.06) is S2's designed turn-round of the camera. | No click (largest sample step ±50 ms: 0.007 against the file's 99.9th percentile 0.108). Rain stops on the cut into the quiet morning room (-42 to -39 dB). |
| 2 S2 > S3 dissolve, centre 1:07.083 (30 fps 1:07.033) | v11's S2-16c dissolves into S3-01. The step rises smoothly 1.7 > 8.9 and stays at S3's own camera motion (7.5), with no pop (`join-S2-S3.jpg`). One drawing per side, no face-over-face. | No click (0.0005). Scene 2's room fades over 0.35 s, then Scene 3's bed comes in at the centre. |
| 3 S3 > S4 dissolve, centre 1:52.683 (30 fps 1:52.650) | S3-12's evening street into the window, step 6.6 > 9.4 > 7.2, smooth (`join-S3-S4.jpg`). | Simple Duet runs through unbroken: -23.4 / -24.0 dB either side. No click (0.030 against 0.108). |
| End 2:00.29 | Scene 4's out-handle, title gone. | 0.55 s fade. The handle carries Scene 5's lead-in (stall -43 dB, the music phrase), faded under. |

Voices after each join stay on their pictures: lag 0 against each scene file, so the lip flaps (Mom "Raat bhar soya
nahi?", his "Haan maa, rakh do", the friends) keep their approved sync. Speech level across the S2 > S3 join is
Mummy -11.1 against Mummy -10.5 LUFS (0.6 LU).

## For the orchestrator (not fixed here: scene or level decisions)

1. **Loudness is -17.4 LUFS, not -14.** The four scenes share Scene 1's master scale, with speech peaks already at
   their limiter (-1.9 dBFS) and an integrated level of -18.7 (S1 -16.9, S2 -20.6, S3 -18.6, S4 -25.2).
   - Reaching -14 would need about 10 dB of limiting on every line. `sound-mix` says the pre-limiter peak should be at
     most 3 dB over the ceiling, so the reel got +2.9 dB into a 4x limiter at -2.0 dBFS.
   - Proposal: set the final delivery level after the Edits music is on S1/S2, when the gaps fill. Reel eight shipped at
     -15.3. If -14 to -15 is needed before then, a per-line level pass is a mix decision.
2. **S2's end is very quiet into S3** (-52 dB room, then S3's bed at -30 to -37 from the dissolve centre). This is as
   designed, but S2 no longer carries music, so the step is bigger than when S3's join was designed (on v8 with the
   reprise). The Edits track on S2 will soften it. Check it then.
3. **Stale scene artefacts:**
   - `anim/S3/S3-slideshow-v5c.mp4` (first 0.35 s) and `anim/S3/S2S3-join.mp4` still show the v8 S2-16c. If Scene 3
     is re-rendered, its builder's `s2_box`/`S2-16c` should follow v11 (box [11.54, 0, 76.92], window plate, last sobs
     drawing).
   - My `--still` probe rewrote `anim/S3/timing-shots-v5.json` (untracked; same code, deterministic output).
4. **Minor (S1's own design):** the rain starts thinning 0.1 s before the match cut (`extend_cut_s1.py`'s ramp at
   36.32), a short dip of about 8 dB. It was in the approved S1S2-join too.

Not run: QuickTime end-to-end play (only the decode-based checks, every frame), and `check_framing.py`/safe zone (no
new overlays; scene framing unchanged).
