# r14n splice and sound: per-step proof (R14N-INTEG-BRIEF.md)

Base: `video/r14m/darwaza-r14m.mp4` (4231 frames) + `sound/r14m/stems-r14m-*.wav`. Tool: `video/r14n/splice_r14n.py`
(splice_r14m.py's route: re-encode only the closed GOPs round each range with the master's x264 settings and SPS/PPS,
stream-copy every other packet, concat with pinned frame counts, then decode both files whole and compare; new: a pure
deletion `a,b,DEL`). Heavy jobs ran inside the shared lock (`video/r14n/locked.sh`).

## Step 1: manifests (all frames r14m)
| package | r14m frames [a, b) | clip | frames | length change | pix_fmt | approval |
|---|---|---|---|---|---|---|
| nearly | [606, 655), [919, 927), [1095, 1110), [1507, 1512), [1945, 1966) | nearly-cab/air/flare/m55/trunk | 49, 8, 15, 5, 21 | 0 | bgr0 | orchestrator OK (no new poses) |
| n9 | [2406, 2732) | s9-r14m-2406-2732.mkv (revision 2) | 326 | 0 | bgr0 | N9-YES.md: revision 2 FINAL (pallu hand dropped, door v2 OK) |
| n9 | [2732, 2875), [1547, 1586), [1626, 1635) | deletions | 0 | -143, -39, -9 | | N9-YES.md (line cut, scene 5 trims OK) |
| n10 | [3000, 3039), [3462, 3572), [3720, 3756), [3840, 3858), [3900, 3982), [4081, 4231) | n10-*.mkv | 39, 110, 36, 18, 82, 150 | 0 | yuv420p | N10-YES.md: ALL YES |
| n10 | [3063, 3084) | deletion | 0 | -21 | | N10-YES.md |

No two ranges overlap (checked; nearest neighbours: nearly [1507, 1512) vs n9 cut [1547, 1586); n9 clip ends 2732 where its
cut starts). Every clip is 1080x1920, 30/1 fps, ffprobe packet count = b - a. Total length 4231 - 212 = 4019 frames
(2:13.97). Audio edits from the manifests: n10 cut 102.100-102.800 s; n9 voice mute [2693, 2732), cut [2732, 2875),
tone at 2690, scene 5 audio cut ONE segment [1547, 1595) and the E2 score exit re-laid.

## Step 2: splices
Passes: q1 n10 in place, q2 n9 in place, q3 nearly in place (latest first), then q4 n10 cut, q5 n9 cuts (latest
first). The picture lock is `video/r14n/darwaza-r14n-pic.mp4`. Strips: `reviews/r14n/q*-strip.png`.

## q1-n10: PASS

- master `darwaza-r14m.mp4` (4231 frames) > `q1.mp4` (4231 frames, change +0)
- replaced (master frames): [3000, 3039) by `n10-3000-3039.mkv` (39 f); [3462, 3572) by `n10-3462-3572.mkv` (110 f); [3720, 3756) by `n10-3720-3756.mkv` (36 f); [3840, 3858) by `n10-3840-3858.mkv` (18 f); [3900, 3982) by `n10-3900-3982.mkv` (82 f); [4081, 4231) by `n10-4081-4231.mkv` (150 f)
- re-encoded GOP spans (master frames): [2950, 3039) > 89 f, [3431, 3572) > 141 f, [3720, 3756) > 36 f, [3756, 3858) > 102 f, [3858, 4009) > 151 f, [4081, 4231) > 150 f
- master frames outside the spans that differ from their (shifted) frame: **0**
- video packets outside the spans not bit-identical (pts shifted by the length change): **0**
- frames inside a span but outside the replacement (codec only, max/mean): 234 [(2950, 27, 1.49), (2951, 22, 1.51), (2952, 26, 1.51), (2953, 37, 1.51), (2954, 24, 1.53), (2955, 23, 1.53), (2956, 27, 1.53), (2957, 27, 1.52)]
- audio packets equal to the master: **True**
- strip: `reviews/r14n/q1-n10-strip.png` (top row: master, every 6th frame of each replaced range; bottom row: the result, every 6th frame of each span)

## q2-n9: PASS

- master `q1.mp4` (4231 frames) > `q2.mp4` (4231 frames, change +0)
- replaced (master frames): [2406, 2732) by `s9-r14m-2406-2732.mkv` (326 f)
- re-encoded GOP spans (master frames): [2406, 2845) > 439 f
- master frames outside the spans that differ from their (shifted) frame: **0**
- video packets outside the spans not bit-identical (pts shifted by the length change): **0**
- frames inside a span but outside the replacement (codec only, max/mean): 113 [(2732, 49, 1.61), (2733, 35, 1.6), (2734, 33, 1.56), (2735, 36, 1.57), (2736, 30, 1.57), (2737, 29, 1.59), (2738, 25, 1.55), (2739, 32, 1.56)]
- audio packets equal to the master: **True**
- strip: `reviews/r14n/q2-n9-strip.png` (top row: master, every 6th frame of each replaced range; bottom row: the result, every 6th frame of each span)

## q3-nearly: PASS

- master `q2.mp4` (4231 frames) > `q3.mp4` (4231 frames, change +0)
- replaced (master frames): [606, 655) by `nearly-cab-r14m-606-655.mkv` (49 f); [919, 927) by `nearly-air-r14m-919-927.mkv` (8 f); [1095, 1110) by `nearly-flare-r14m-1095-1110.mkv` (15 f); [1507, 1512) by `nearly-m55-r14m-1507-1512.mkv` (5 f); [1945, 1966) by `nearly-trunk-r14m-1945-1966.mkv` (21 f)
- re-encoded GOP spans (master frames): [606, 655) > 49 f, [909, 987) > 78 f, [987, 1138) > 151 f, [1364, 1521) > 157 f, [1945, 1999) > 54 f
- master frames outside the spans that differ from their (shifted) frame: **0**
- video packets outside the spans not bit-identical (pts shifted by the length change): **0**
- frames inside a span but outside the replacement (codec only, max/mean): 391 [(909, 36, 1.44), (910, 30, 1.46), (911, 25, 1.46), (912, 31, 1.46), (913, 31, 1.47), (914, 27, 1.49), (915, 23, 1.49), (916, 23, 1.48)]
- audio packets equal to the master: **True**
- strip: `reviews/r14n/q3-nearly-strip.png` (top row: master, every 6th frame of each replaced range; bottom row: the result, every 6th frame of each span)

## q4-n10-cut: PASS

- master `q3.mp4` (4231 frames) > `q4.mp4` (4210 frames, change -21)
- replaced (master frames): [3063, 3084) DELETED
- re-encoded GOP spans (master frames): [3039, 3084) > 24 f
- master frames outside the spans that differ from their (shifted) frame: **0**
- video packets outside the spans not bit-identical (pts shifted by the length change): **0**
- frames inside a span but outside the replacement (codec only, max/mean): 24 [(3039, 22, 1.62), (3040, 21, 1.58), (3041, 21, 1.58), (3042, 23, 1.6), (3043, 20, 1.61), (3044, 27, 1.59), (3045, 26, 1.59), (3046, 21, 1.58)]
- audio: re-encoded from the cut mix (--wav)
- strip: `reviews/r14n/q4-n10-cut-strip.png` (top row: master, every 6th frame of each replaced range; bottom row: the result, every 6th frame of each span)

## q5-n9-cuts: PASS

- master `q4.mp4` (4210 frames) > `darwaza-r14n-pic.mp4` (4019 frames, change -191)
- replaced (master frames): [1547, 1586) DELETED; [1626, 1635) DELETED; [2732, 2875) DELETED
- re-encoded GOP spans (master frames): [1521, 1635) > 66 f, [2629, 2875) > 103 f
- master frames outside the spans that differ from their (shifted) frame: **0**
- video packets outside the spans not bit-identical (pts shifted by the length change): **0**
- frames inside a span but outside the replacement (codec only, max/mean): 129 [(1521, 33, 1.63), (1522, 27, 1.61), (1523, 23, 1.59), (1524, 30, 1.58), (1525, 22, 1.61), (1526, 48, 1.6), (1527, 27, 1.6), (1528, 22, 1.58)]
- audio: re-encoded from the cut mix (--wav)
- strip: `reviews/r14n/q5-n9-cuts-strip.png` (top row: master, every 6th frame of each replaced range; bottom row: the result, every 6th frame of each span)

## End-to-end picture check (`video/r14n/check_pic.py`, one decode pass of r14m, r14n and every clip)
`check-pic-lock.json`: r14m 4231 frames > r14n 4019 (no extra frames). Of the 3160 r14m frames kept outside the replaced
ranges, **2445 are bit-identical** and **715 are codec-only** (worst frame mean 2.04): exactly the non-replaced frames inside
the re-encoded GOP spans (q1 234, q3 391, q4 24, q5 66). Every replaced range matches its clip at codec level: mean 1.69
to 2.35, worst frame 2.43, except the n9 clip (mean 2.30, worst 3.16): its tail 2629-2731 went through two x264
generations (q2, then q5's GOP round the scene 9 cut). The final MP4's video packets are identical to the picture lock.

## Step 3: sound (`sound/r14n/mix_r14n.py`, log `sound/r14n/reel-r14n.json`)
- Stems proof (r14m): the reel's chain (`sound/r14m/chain.py`, scene 6 bypass on the r14m clock) on `stems-r14m-*`
  reproduces `reel-r14m.wav` to 5 LSB (24-bit) everywhere except 7 blocks: 80.4-80.8 s (max 4461 LSB = -65 dBFS, the known
  compressor trace r14m reported at r14l 80.8-81.3), 51.8 s (200 LSB) and 75.5 s (41 LSB), r14m's own window edge blends.
  None is in an r14n edit window except 75.5 (inside the "Pagal Dadi" window, 41 LSB = -106 dBFS). No stem fix needed.
- Edits (r14m clock > r14n clock):
  - V9 her "Rakhti hoon..." muted r14m [2693, 2732) (20 ms fade), then cut with [2732, 2875).
  - T9 the dead line: n9's `disconnect-tone.wav` at r14m 89.667 > **r14n 88.067** (three beeps, -28 dBFS RMS, dry).
  - D9 the office bed eases 4 dB down after the tone and stays down to the cut (r14n 88.15-89.47). The score is already
    silent through all of scene 9 (r14m's E1 exit), so the stunned face sits on room tone only, then scene 10 opens.
  - P8 "Pagal Dadi!" (voice stem r14m 73.75-75.45 > **r14n 72.15-73.85**) +5 dB, score -4 dB under it: phone-band margin over
    the score 15.3 > 24.3 dB median (min 8.9 > 17.9), over the room 21.7 > 26.7 dB.
  - A3 the scene 10 arc (r14n): the tanpura drone builds +10 dB from 107.8 to 116.5 under "(laughs) Mera Beta? Woh toh itna
    sa hai." and "Aur aap ghanti aise mat bajaya kijiye... mujhe laga woh aa gaya." (2.5 dB word duck, never below r14m);
    the score's own P4 Sa swell blooms in the gap after "aa gaya" (in 116.48-117.23, full to 118.3, stem -44 > -25 dBFS),
    at the same source offset as the score's existing entry on the sob, so it is one phrase; it eases down for his sob
    (sob keeps 14.2 dB median in the phone band) and hands over, sample-coherent, to r14m's A2 swell before "Ghar jaiye"
    (121.0-122.0). r14m's A1 bloom after "aap kaun" is untouched. Arc: A1 (-30) > drone build (-45 > -34) > bloom (-25) >
    sob (-40) > A2 (-30) > ducked under "Ghar jaiye" > last picture (-20).
  - Cuts (latest first, every stem and the mix, equal power): n10 r14m 102.1-102.8 (45 ms), n9 [2732, 2875) (100 ms),
    n9 scene 5 [1547, 1595) (60 ms). Joins on the r14n clock: 95.733, 89.467, 51.567.
  - E2 re-laid on the r14n clock: the score is not cut at scene 5; it plays on from r14m's unfaded construction (r14k
    music, then the source at lag_of offset 1664656 samples, +7.37 dB, from 52.25) and glides 0 dB at 50.6 > -40 dB at
    52.75 (2.15 s raised cosine), gone by 52.85, silent under the echo ring (52.83). The swell at old 52.1 now sits inside
    the glide (about -15 dB) instead of being cut out. The cut music equals that construction before 50.6 (checked).
- Line margins over the score, 300 Hz-4 kHz, median (p10) of active 100 ms windows (r14m > r14n):
  "Mera Beta? Woh toh itna sa hai." 33.6 (27.8) > 33.6 (27.2); "Aur aap ghanti... aa gaya." 34.2 (30.6) > 28.6 (24.5);
  "Ghar jaiye..." 28.2 > 28.2 (unchanged); "Mummy... pehchaana nahi?" 28.8 (unchanged); his sob (wordless) 24.8 > 14.2.
- Mix: cut r14m samples everywhere except 5 windows (r14n s: 50.30-53.30, 71.80-74.30, 87.90-90.07, 95.23-96.53,
  106.93-122.03), where the chain runs on the new stems (6 s pre-roll) with 20 ms blends. Inside each window the chain on
  the OLD cut stems matches the cut r14m mix to 1 LSB p99 (max 7, 41 and 680 LSB at the scene 5 and 9 joins, 30878 LSB at
  the n10 join, where r14m's post-chain crossfade and the chain on crossfaded stems differ by -48 dBFS; that window now
  carries the chain so the r14n stems reproduce it). New mix vs cut r14m at every blend edge: 0 to 1 LSB.
- PCM proof: outside those windows and the three join crossfades, r14n = r14m on the 24-bit ints: **max abs diff 0**
  over 5 275 200 samples.
- Stems proof (r14n, next round's base): the chain on `stems-r14n-*` reproduces `reel-r14n.wav` to 8 LSB everywhere
  except r14n 78.8-79.2 (the same old -65 dBFS compressor trace).
- Click scan (5 ms energy above 4 kHz vs local median, new vs cut r14m): flags only the boys' consonants lifted 5 dB
  (same shape in r14m, +1 to 2 dB), his sob onset (identical in r14m) and the room change at the scene 9 > 10 cut (no
  waveform step: local sample difference under the window's p99.9). No clicks.
- Loudness: WAV -13.8 LUFS, -1.9 dBFS true peak; MP4 (AAC 256k) -13.8 LUFS, -1.8 dBTP (as r14m: kept so the PCM outside
  the windows stays r14m's own).

## Step 4: output
`video/r14n/darwaza-r14n.mp4` (4019 frames, 133.967 s; video stream-copied from the picture lock, packets identical;
audio reel-r14n.wav AAC 256k 48 kHz), copied to `~/Desktop/darwaza-r14n.mp4` (cmp identical). Whisper large-v3-turbo on
every line (`sound/r14n/whisper-r14n.json`, `whisper_r14n.py`): 22 windows, 0 lost (her "Rakhti hoon..." removed on
purpose); all 1.0 except her wordless cry at 0:55 (0.935, whisper invents text on both), "Mera Beta?" read with a "?"
(0.978), and his sob (0.846: "hun" x4 > x3; whisper gives x3 on r14m itself with other paddings, so it is the model,
not the mix). Contact strip of every changed range: `reviews/r14n/changed.png`; per pass `reviews/r14n/q*-strip.png`.
