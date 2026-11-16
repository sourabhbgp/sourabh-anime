# Scene 3 slideshow v1 (Step 1: cut, camera, joins, timing), 2026-11-17

Built per `ANIM-BRIEF-S3.md` by `build_slideshow_v1.py` (Scene 2 v8's method and code). Outputs: `S3-slideshow-v1.mp4`
(24 fps, 960 frames, 40.00 s, audio `audio/S3/S3-FINAL.wav`), `-30fps` copy, `S2S3-join.mp4` (last 6 s of S2 v8 into
the first 8 s of S3, 13.83 s), `S3-TIMING.md`, `timing-shots-v1.json`, `watch.html` (linked on `anim/index.html`).

## What it does
- 13 shots, all 17 approved frames, konte order. Dissolves (0.7 s, the audio's own times) only between the six beats
  (time passes); soft cuts 6 to 8 frames inside a beat; one 4-frame cut fully in on the phone hitting the tiles.
- Every shot moves: pushes 2.0 to 2.9% a second; the last shot pulls back 1.10 to 1.00 (konte). No still frame
  (smallest frame-to-frame change 0.51; freezedetect over 1 s: none).
- The dissolve in: S2-16c with Scene 2 v8's push continued under it (my re-render matches v8's frames at encoder-noise
  level, 2.4 mean abs vs 4.5 one frame off), so the join hands over from v8's frames with no step.
- 16 changes in 40 s (one per 2.50 s, the limit); mid-blend 14.6%.

## Calls I made (Sourabh may want them back)
1. **No return from the smile.** S3-08b (his ONE smile, 4 frames after A's laugh) holds 2.1 s and dissolves into the
   crying night, instead of the konte's b > a at 4.2 s. A return would sit 0.45 s before the dissolve and push the
   scene over the change limit; the smile meeting the night is the uneven healing.
2. **Two cuts moved:** S3-02 at 5.30 (was 5.5) so the hands swap clears the join by 0.5 s and 02b gets 1.5 s before
   the night dissolve; S3-05 at 12.20 (was 12.0) so the insert holds 1.7 s, the tap 10.9 plays on it, and S3-05 lands
   on the phone sound 12.3.
3. **Face changes are HARD swaps** (no blink plates exist): S3-07a > b at 20.60 (eyes lift to A as he finishes),
   07b > c at 21.85 (fingers close, eyes drop), 08a > b at 26.04. Plates registered at zero offset (checked).
4. Join audio uses S2 v8's own audio (scratch reprise), faded and overlapped as `mix_s3.py`'s join.

## Checks
- ffprobe: 1080x1920, H.264, AAC 48 kHz stereo, 40.000 s; the 30 fps copy the same.
- blackdetect, freezedetect (1 s): none, all three files. flicker_scan 0, dropout_scan 0, all files.
- Every join and swap stepped frame by frame (6 before to 12 after; dissolves across their whole span:
  `work/joins0-2.jpg`, `work/join-strip.jpg`): no pop, no uncovered strip, no double face (no face dissolves into
  another drawing of itself), no black.

## Open (below the rules, or for later steps)
- Clean time before a dissolve under 1.5 s: S3-05 1.37, S3-07c 1.30 (the audio's dissolve times are fixed); S3-04
  1.49 s clean.
- Eye trace on cuts all at or under 25% (12.20: 25.2). Across dissolves it jumps where the art places him
  (28.50: 62%, the smile at left into his hair at right; 14.00: 41%); only an art change could close those.
- Blink plates needed (lids closed): S3-07a (before 20.60), S3-07b (before 21.85), S3-08a (before 26.04); also
  S3-03 (one blink at about 9.2) and S3-10 (slow blink at about 33.4).
- Motion-step jobs (not in Step 1): the S3-04 screen layer (playing > stopped at 10.9; the drawing shows stopped),
  his walk in S3-06 (a held stride now), her hands sliding out in S3-02, the glass slide in S3-07a, the tear in
  S3-10, rain on the glass in S3-09, lip flap on S3-01b, steam and leaves.
