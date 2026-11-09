# QA: opening push, render/s1s2s4-old-J4.mp4, 0 to 3.4 s (2026-11-09)

Verdict: FAIL. I found both flickers. They are the two drawing swaps, and each has the same four causes. A prototype fix
renders both swaps clean (numbers below).

Method: all 102 frames extracted (scratchpad `qa-open/f001..f102.png`, f001 = frame 0). For each consecutive pair I
measured the mean abs diff, the brightness and a brute-force similarity fit (scale sweep plus phase correlation). The
"resid" value is what stays different after the best zoom and shift. On a clean push it stays at 2 to 3.

## Flicker 1: house to mid, frames 43 to 48 (1.43 to 1.60 s), worst 44 to 47

- resid jumps from 3.2 to **11.3** (f45). The fit shows a 20 to 24 px vertical jump (f47, f48). The zoom speed holds
  steady at 1.025/frame, so the camera clock is not the cause.
- **Black border flash:** the blend is centred on the boundary, so `mid` is drawn at z = exp(L-0.77) < 1 during the
  first half. Its crop is bigger than the picture and PIL fills the outside with black. The edge-strip mean drops from
  98 to 78 to 58 (f43 to f45), then comes back to 102. Frames 44 and 45 show a dark band at the frame edges.
- **Window mismatch (code numbers are wrong):** at L = 0.77 the house window's inner glass lands at x 269 to 814,
  y 722 to 1236 (output px). The mid window lands at x 272 to 803, y 656 to 1164. That is a **69 px vertical jump** and a
  2.6% size jump.
- **Different drawing inside the window:** the son and mother sit in different places. The son's head is 0.045 of the
  window height lower in `house`, so he doubles (ghost head visible in f45 to f47).
- **Colour:** brightness steps from 116.4 to 123.5 within 4 frames. Measured on the aligned wall, mid is warmer and
  brighter (RGB 190/112/78 against house 185/106/73).

## Flicker 2: mid to window, frames 55 to 59 (1.83 to 1.97 s), worst 56 to 58

- resid goes from 2.2 to **14.2** (f58), with a 24 px vertical jump. There is a black edge again on f56 (edge mean 101 to 79).
- **Window mismatch:** with the mid centre fixed at (.50,.47), the mid window centre sits at y = .505 of the frame. The
  window drawing (full frame at z=1) has it at y = .476. That is a **56 px vertical jump**. The scale is nearly right
  (needs 1.321, code gives 1.330).
- **Colour pop:** the walls are different colours. Mid is peach (RGB 189/108/77) and the window drawing is lilac
  (188/119/97, **blue +20**). The leaf shadows also follow a different pattern. Brightness goes from 122 to 131.7 in 5 frames.
- **Son doubles again:** he is drawn further right in the window drawing.
- Blend length: half-width 0.06 in log space covers only 4.7 frames (0.16 s) at this speed, so each swap is a
  four-frame double image.

The glass blend into the room (2.75 to 3.05 s, frames 83 to 92, resid about 6) is soft and was not flagged.

## Measured window rects (inner glass edge, pixels on the 941-wide originals; up2 is exactly 2x)

| drawing | inner glass x0,y0 to x1,y1 | centre (fraction) | width / frame w | outer frame |
|---|---|---|---|---|
| open-house (942x1670) | 305,805 to 523,1014 | (.4395, .5446) | .231 | 293,790 to 534,1022 |
| open-mid (941x1672) | 238,572 to 700,1013 | (.4984, .4740) | .491 | 204,534 to 728,1041 |
| open-window (941x1672) | 164,503 to 771,1089 | (.4968, .4761) | .645 | 125,460 to 807,1131 |

The boundaries this gives (log zoom at which the next drawing is exactly full frame): **mid 0.749** (code has 0.77)
and **window 1.027** (code has 1.055).

## Fix (prototyped in scratchpad `proto.py` / `proto2.py`, all 83 frames rendered)

1. **Lock the window in world space.** Each drawing k has its glass centre c_k and boundary B_k (0, 0.749, 1.027).
   For the log zoom L, set z_k = exp(L - B_k) and choose the window's screen position
   `p(L) = lerp((.4395,.5446), (.503,.502), L/1.52)`. Then crop centre `C_k = c_k - (p - .5)/z_k`, with **no clamping**.
   This replaces `house()/mid()/win()` and their fixed centres.
2. **Blend only after the incoming drawing overfills the frame.** That means house to mid over L in
   [B_mid+0.10, B_mid+0.30] and mid to window over [B_win+0.10, B_win+0.30], eased. Each blend then lasts about
   0.25 s and no crop leaves the picture (zero out-of-bounds frames in the prototype).
3. **Interior lock.** Paste the window drawing's glass interior (164,503 to 771,1089) into the house and mid glass
   rects. Scale it to each rect, match its mean to the original interior and feather the edge by 2 px. The people are
   then the same drawing in all three, so nothing doubles.
4. **Colour match.** Apply per-channel gains, mid x (0.972, 0.944, 0.932) and window x mid gain x (1.006, 0.910,
   0.793), to bring all walls to the house palette. If the lilac end look is wanted instead, invert the gains onto
   house and mid.

Prototype result: the max resid across both swaps is **6.2** (was 11.3 and 14.2), brightness never moves more than
0.6 per frame, and there are no black edges or doubled people. The remaining ghost is a faint wall and leaf-shadow
dissolve.
