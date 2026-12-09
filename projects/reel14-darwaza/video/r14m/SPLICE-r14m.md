# r14m splice and sound: per-step proof (R14M-INTEG-BRIEF.md)

Tool: `video/r14m/splice_r14m.py` (splice_r14l.py's route: re-encode only the closed GOPs round each range with the
master's x264 settings and SPS/PPS, stream-copy every other packet, concat with pinned frame counts; then decode both
files whole and compare). Heavy jobs ran inside the shared lock (`video/r14m/locked.sh`).

## Step 1: manifests
| package | r14l frames [a, b) | clip | frames | length change | pix_fmt | NEEDS HIS YES |
|---|---|---|---|---|---|---|
| s5 | [1138, 1231), [1231, 1364) | s5-wide, s5-close | 93, 133 | 0 | bgr0 (lossless RGB) | no |
| s6 (version a) | [1635, 1720) | s6-a.mkv | 73 | -12 (audio cut [1708, 1720)) | yuv420p | no |
| s9 | [2343, 2857) | s9-r14l-2343-2857.mkv | 514 | 0 | bgr0 | no |
| s10 | [3584, 3732) | s10-r14m-3584-3732.mkv | 148 | 0 | yuv420p | no |
| s10 | [3443, 3584), [3768, 3870), [4093, 4243) | s10-r14m-* | 141, 102, 150 | 0 | yuv420p | yes: YES in S10-YES.md |
| s10b | [2917, 2962) | s10b-r14m-2917-2962.mkv | 45 | 0 | yuv420p | yes: bell v2 YES in S10-YES.md (s10's own bell clip REJECTED, not spliced) |

No two ranges overlap; every clip is 1080x1920, 30 fps, frame count as listed (ffprobe count). Every r14l range edge
is already a closed-GOP IDR in r14l (only s9 widens to the GOP [2340, 2857)).

## Step 2: splices (latest first, then the length change; then the four approved s10 clips on the locked timing)
Pass names: p1 s10 close, p2 s9, p3 s5, p4 s6 (-12 frames, picture lock `darwaza-r14m-pic.mp4`, temporary audio = r14l
mix with the s6 cut), p5 the four approved s10 clips on the r14m clock (r14l - 12). Strips per pass: `reviews/r14m/p*-strip.png`.

## p1-s10-close: PASS

- master `darwaza-r14l.mp4` (4243 frames) > `p1.mp4` (4243 frames, change +0)
- replaced (master frames): [3584, 3732) by `s10-r14m-3584-3732.mkv` (148 f)
- re-encoded GOP spans (master frames): [3584, 3732) > 148 f
- master frames outside the spans that differ from their (shifted) frame: **0**
- video packets outside the spans not bit-identical (pts shifted by the length change): **0**
- frames inside a span but outside the replacement (codec only, max/mean): 0
- audio packets equal to the master: **True**
- strip: `reviews/r14m/p1-s10-close-strip.png` (top row: master, every 6th frame of each replaced range; bottom row: the result, every 6th frame of each span)

## p2-s9: PASS

- master `p1.mp4` (4243 frames) > `p2.mp4` (4243 frames, change +0)
- replaced (master frames): [2343, 2857) by `s9-r14l-2343-2857.mkv` (514 f)
- re-encoded GOP spans (master frames): [2340, 2857) > 517 f
- master frames outside the spans that differ from their (shifted) frame: **0**
- video packets outside the spans not bit-identical (pts shifted by the length change): **0**
- frames inside a span but outside the replacement (codec only, max/mean): 3 [(2340, 2, 1.67), (2341, 2, 1.67), (2342, 2, 1.67)]
- audio packets equal to the master: **True**
- strip: `reviews/r14m/p2-s9-strip.png` (top row: master, every 6th frame of each replaced range; bottom row: the result, every 6th frame of each span)

## p3-s5: PASS

- master `p2.mp4` (4243 frames) > `p3.mp4` (4243 frames, change +0)
- replaced (master frames): [1138, 1231) by `s5-wide-1138-1231.mkv` (93 f); [1231, 1364) by `s5-close-1231-1364.mkv` (133 f)
- re-encoded GOP spans (master frames): [1138, 1231) > 93 f, [1231, 1364) > 133 f
- master frames outside the spans that differ from their (shifted) frame: **0**
- video packets outside the spans not bit-identical (pts shifted by the length change): **0**
- frames inside a span but outside the replacement (codec only, max/mean): 0
- audio packets equal to the master: **True**
- strip: `reviews/r14m/p3-s5-strip.png` (top row: master, every 6th frame of each replaced range; bottom row: the result, every 6th frame of each span)

## p4-s6: PASS

- master `p3.mp4` (4243 frames) > `darwaza-r14m-pic.mp4` (4231 frames, change -12)
- replaced (master frames): [1635, 1720) by `s6-a.mkv` (73 f)
- re-encoded GOP spans (master frames): [1635, 1720) > 73 f
- master frames outside the spans that differ from their (shifted) frame: **0**
- video packets outside the spans not bit-identical (pts shifted by the length change): **0**
- frames inside a span but outside the replacement (codec only, max/mean): 0
- audio: re-encoded from the cut mix (--wav)
- strip: `reviews/r14m/p4-s6-strip.png` (top row: master, every 6th frame of each replaced range; bottom row: the result, every 6th frame of each span)

## p5-s10-yes: PASS

- master `darwaza-r14m-pic.mp4` (4231 frames) > `pic-s10.mp4` (4231 frames, change +0)
- replaced (master frames): [2905, 2950) by `s10b-r14m-2917-2962.mkv` (45 f); [3431, 3572) by `s10-r14m-3443-3584.mkv` (141 f); [3756, 3858) by `s10-r14m-3768-3870.mkv` (102 f); [4081, 4231) by `s10-r14m-4093-4243.mkv` (150 f)
- re-encoded GOP spans (master frames): [2905, 2950) > 45 f, [3431, 3572) > 141 f, [3756, 3858) > 102 f, [4081, 4231) > 150 f
- master frames outside the spans that differ from their (shifted) frame: **0**
- video packets outside the spans not bit-identical (pts shifted by the length change): **0**
- frames inside a span but outside the replacement (codec only, max/mean): 0
- audio packets equal to the master: **True**
- strip: `reviews/r14m/p5-s10-yes-strip.png` (top row: master, every 6th frame of each replaced range; bottom row: the result, every 6th frame of each span)

## End-to-end picture check (`check_pic.py`, one decode pass of r14l, r14m and every clip)
`check-final.json`: r14l 4243 frames > r14m 4231. r14l frames outside the nine ranges that differ from their r14m frame:
**3** (2340-2342, the s9 GOP lead-in, re-encoded: max 2, mean 1.67, codec only). Inside every range r14m vs the
clip's own decoded frames: mean 1.73 to 1.94, worst frame 2.18 (one x264 generation). Picture-lock check
(`check-pic-lock.json`) gave the same.

## Step 3: sound (`sound/r14m/mix_r14m.py`, log `sound/r14m/reel-r14m.json`)
- Stems proof. `stems-r14k-*` were digital zero after 139.53 s (QA nit 14). Restored from `sound/r13/stems-flight/*`
  (shift 1 180 800 samples, bit-identical over 137.0-139.4 s on all three stems). The reel's chain (`chain.py`, r13
  glue with its scene 6 bypass + limiter, as mix_r14k.py) on the fixed stems reproduces reel-r14k.wav (= r14l's audio)
  over the whole reel within 2 LSB (24-bit), the last 1.9 s included, except
  80.8-81.3 s (max 4461 LSB = -65 dBFS under her -2 dBFS "Beta! School..." onset: compressor state left by an earlier
  window patch, decaying in 0.4 s; outside every edit window, so those samples are r14l's own).
  Inside each edit window the chain on the old stems matches r14l within 2.0 LSB.
- Edits (r14l clock / r14m clock): E2 echo exit 51.8-54.6 / same; E1 scene 8 exit 75.9-80.0 / 75.5-79.6; A1 "aap kaun"
  swell 108.4-115.2 / 108.0-114.8; A2 "Ghar jaiye" swell 128.0-134.2 / 127.6-133.8; E3 ending 139.3-end / 138.9-end.
- PCM proof: outside those windows and the s6 join, r14m = r14l (with the s6 cut) on the 24-bit ints: max abs diff
  **0**. The s6 30 ms join is sample-identical to r14l cut the
  package's way: **True**. Stems `sound/r14m/stems-r14m-*.wav` get the same cut.
- Line margins over the score, 300 Hz-4 kHz, median of active 100 ms windows (before > after):
  "Mummy... pehchaana nahi?" 33.7 > 28.8 dB;
  "Ghar jaiye..." 14.2 > 28.2 dB;
  "Ji... aap kaun?" no score under it (near silence kept).
- Click scan (5 ms HF energy vs local median) in every window: no spike that r14l does not have.
- Loudness: WAV -13.8 LUFS, true peak -1.9 dBFS; MP4 (AAC 256k) -13.8 LUFS, -1.8 dBTP (r14l: -13.8 / -1.8).

## Step 4: output
`video/r14m/darwaza-r14m.mp4` (4231 frames, 141.033 s; video stream-copied from pass p5, audio reel-r14m.wav AAC 256k
48 kHz), copied to `~/Desktop/darwaza-r14m.mp4` (cmp identical). Whisper large-v3-turbo on every line
(`sound/r14m/whisper-r14m.json`): 22 windows, 0 lost; all 1.0 except "Ghar jaiye..." 0.987 (one letter: "aapki"
read "aaki"), the lane boy 0.968 (window now starts at the s6 join), and her wordless cry at 56.5 (whisper invents text
on both; PCM there is r14l's own). Contact strip of every changed range: `reviews/r14m/changed.png`.

