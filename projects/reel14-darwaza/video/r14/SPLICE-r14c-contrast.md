# Splice r14c-contrast: PASS (hook + scene 2 + the S6 hook echo, one look)

Brief: `BUILD-R14C-CONTRAST-BRIEF.md`. Master `darwaza-r14b.mp4` > **`darwaza-r14c.mp4`** (= `~/Desktop/darwaza-r14c.mp4`), 4981 frames.
Render: `render_r14c.py` (r14b build + the grade below), levels `r14c-levels.json`, frames `work/r14c/`.

## What changed
1. **Hook 0-172 and the S6 echo 2143-2227** (REPORT shots 00-04 / 33-37, the same curve per shot): Lab L only,
   in black 25-33 > 12, in white 169-206 > 222 (shot 00 stays 206), gamma solved on the r14b mid frame so each
   shot keeps its mean L (00 0.824, 01 1.258, 02 1.027, 03 1.028, 04 1.197). Above in white the curve runs straight
   to 255 (no clip), so the bloom white stays white. Colour (a, b) untouched.
2. **Hook > S2 border**: the curve fades out over the bloom (smoothstep, frames 158-172). Scene 2's `opening()` keeps
   its white bloom overlay out of the door (same timing, 10 frames) but the x1.22 / +18 / warm grade is gone.
3. **Scene 2 173-395**: chroma (Lab a, b) x 0.85, L untouched. No levels curve: by the report's rule S2's ends are in
   tolerance (blacks 5-19 crushed/fine, whites 229-250 within 18 of 242; 07 is the bell wall insert, no line art).
4. Shoe shot 396+ and everything else: not touched.

## Splices (`video/shot_splice.py`, GOP path)
- `SPLICE-r14c-hook-s2.md`: r14b [0, 396) > step1. PASS: 0 frames / 0 packets differ outside, audio equal.
- `SPLICE-r14c-echo.md`: step1 [2143, 2305) > r14c. PASS: 0 frames / 0 packets differ outside, audio equal.
  The master has no keyframe at the echo's end (2228; next one 2305), so the GOP span re-encodes shot 38's first
  77 frames (2228-2304) from the master's own decoded pixels: content unchanged, generation loss mean abs 1.57
  (max 1.73) per frame. That is why the second range is [2143, 2305), not [2143, 2228).
- End to end r14b vs r14c: every frame outside [0, 396) and [2143, 2305) is pixel-identical (4981 frames checked).
- The intermediate step1 file was deleted after its verify (superseded). Tool fix: `strip()` caps a strip at about
  40 picks (ffmpeg's select parser fails past about 100 terms), so the hook-s2 strip is every 10th frame, not every 4th.
- Strip of one mid frame per changed shot (before top, after bottom) + S3 01a unchanged as target:
  `reviews/r14/r14c-contrast-strip.png`.

## Before > after per shot (reviews/r14/contrast/measure.py, Rec.709 luma at 270x480, HSV sat, median of the middle 60 %)
| shot | frames | mean b>a | p1 black b>a | p99 white b>a | spread p95-p5 b>a | sat b>a |
|---|---|---|---|---|---|---|
| 00-hook | 0-16 | 100 > 102 | 40 > 32 | 180 > 183 | 114 > 121 | 93 > 93 |
| 01-hook | 17-37 | 91 > 95 | 41 > 24 | 142 > 186 | 82 > 132 | 92 > 94 |
| 02-hook | 38-46 | 96 > 99 | 38 > 26 | 167 > 189 | 97 > 126 | 98 > 98 |
| 03-hook | 47-94 | 100 > 102 | 40 > 31 | 177 > 197 | 105 > 127 | 78 > 79 |
| 04-hook | 95-172 | 74 > 77 | 32 > 22 | 141 > 187 | 78 > 118 | 81 > 82 |
| 05-s2 | 173-184 | 173 > 161 | 33 > 29 | 248 > 236 | 184 > 170 | 126 > 113 |
| 06-s2 | 185-290 | 124 > 127 | 18 > 19 | 236 > 237 | 188 > 188 | 140 > 121 |
| 07-s2 | 291-317 | 177 > 178 | 48 > 50 | 249 > 250 | 179 > 177 | 114 > 99 |
| 08-s2 | 318-335 | 123 > 126 | 14 > 16 | 233 > 235 | 189 > 189 | 141 > 122 |
| 09-s2 | 336-395 | 109 > 112 | 5 > 6 | 229 > 230 | 193 > 193 | 148 > 128 |
| 33-hook | 2143-2157 | 101 > 102 | 40 > 32 | 180 > 183 | 114 > 121 | 93 > 93 |
| 34-hook | 2158-2178 | 91 > 95 | 41 > 24 | 142 > 186 | 82 > 132 | 92 > 94 |
| 35-hook | 2179-2187 | 96 > 99 | 38 > 26 | 167 > 189 | 97 > 126 | 98 > 98 |
| 36-hook | 2188-2203 | 101 > 104 | 40 > 31 | 178 > 197 | 105 > 127 | 78 > 79 |
| 37-hook | 2204-2227 | 74 > 77 | 32 > 22 | 140 > 185 | 78 > 118 | 81 > 82 |
| 13-01a | 553-610 | 126 > 126 | 21 > 21 | 240 > 240 | 186 > 186 | 123 > 123 |
| 14-02f | 611-670 | 142 > 142 | 32 > 32 | 233 > 233 | 170 > 170 | 121 > 121 |

Bloom frames (mean luma, r14b > r14c): 160 81>87, 162 93>103, 164 128>149, 166 161>180, 168 190>199, 170 219>221,
172 230>231, 173 236>228, 176 193>170, 180 161>161, 184 158>160. Same timing (starts 161, white at 172); the middle of
the ramp is 10-20 brighter (the hook's lifted whites), and the S2 side no longer overshoots to the brightest frame.

Odd things: luma p1 is the 1 % point, not the line-art black (Lab L p0.3 = 12 by design), so the hook's p1 reads 22-32.
Scene 2 luma means rise about 3 when chroma drops (same Lab L, Rec.709 weights). Hook spread is now 118-132, still
below S3's 170-186: that is the dusk mood the brief keeps (out white 222, not 242). S2 sat now 113-128 vs S3 121-123,
not the brief's 95 (REPORT gives S3 about 120; 0.85 lands on it and keeps skin warm).
