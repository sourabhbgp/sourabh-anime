# Build r11: r10 with tier A safe cuts (video/r10/CUT-PLAN.md), then STOP

Worker agent: never call the advisor. Time box 2 h. The Mac has 16 GB: render ONE scene at a time, never in parallel.
New names only: `video/r11/build_r11.py` (from `video/r10/build_r10.py`), `video/r11/darwaza-r11.mp4`,
`sound/r11/mix_r11.py`, score `sound/score/build_score_v8.py`; never overwrite r10 or its files.
Read first: `video/r10/CUT-PLAN.md` (THE plan: section "Tier A", A1 to A19, and "For the next build (r11)"),
`video/r10/CHECK.md`, `BUILD-R10-BRIEF.md` (all rules still hold).

## Sourabh's decision (2026-12-08)
- Do tier A exactly: A1 to A19, target 160.9 s. **No tier B cut.** "Safe cuts only; emotion is important": every
  emotional hold on a face keeps its full r10 time (the plan's "Kept whole on purpose" list is binding).
- A8: his two scene 4 lines move onto her chair shot as phone voice (band-limited, as scene 5); her shot keeps its
  full 7.07 s. The two time cuts that would put her face on her own face (S3 05c > S4 chair, S7 close > S8-02) are short
  warm dips, not cross dissolves.
- Bell logic (scene 10): the bell must not stop dead while his finger is still on the switch. Keep it ringing very
  faint (low-passed, far, under -30 dB relative to the voices) from the cut to her face through "Ji... aap kaun?" so
  that line still plays in near silence, and stop it exactly when his hand slides off the switch (S10-13b). One faint
  continuous ring, no loop audible.
- Re-fit the score (v7 > v8): every rise lands on its beat again at the new times (shoes, slam, 05c swell, S8 memory
  theme, the sob, the last picture); never a hard music jump at a join.

## Check (yours), as r10's CHECK.md
Runs of 6+ near-identical frames; luma/warmth with no 1-4 frame spikes; ECC on swaps; constant camera per shot; strips
of every changed join at 360 px, looked at; lip flap still matched on every moved line; Whisper the full mix (every
line present, A8's lines read through the phone filter); loudness -14 LUFS, true peak <= -1 dBTP. Write
`video/r11/CHECK.md` with the new clock and a table r10 time > r11 time per scene. Copy to `~/Desktop/darwaza-r11.mp4`.
Reply: path, length (s), scene start times, anything he should look at. STOP.
