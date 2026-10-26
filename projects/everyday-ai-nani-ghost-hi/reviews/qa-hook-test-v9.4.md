# QA: hook-test-v9.4.mp4 (2026-10-27, re-QA after Sourabh's three changes)

Independent QA (reel-qa skill). Render `out/hook-test-v9.4.mp4` (10.567 s, 317 frames, same clock as v9.2/v9.3). All
317 frames dumped. Every frame from 3.2 to 6.4 s looked at (f96 to f191, 2x gain), full size at every K cut and at
K8 -> P1. Room registration by phase correlation on three regions (top wall, window, bed). Jamb edges per frame. Every
frame scanned for warm flame-coloured pixels. Opening f0 to f45 at 1x, 4x and 5x. Hit, black, rewind and card diffed
against v9.2. Frame sheets: `reviews/qa-v9.4-frames/`.

## 1. Verdict: FAIL on one new continuity break (0 critical, 1 major, 3 minor)

Sourabh's three changes all work. The hand is now the same size and has the same bangles across K8 -> P1. The new L1
reads. No diya, flame or glow is left anywhere. The blocker is new: the K panels' room has a **lit blue window** on the
right that the P room does not have. It vanishes at the K8 -> P1 cut (5.03 s), and the lamp and the bed edge change
there too.

## 2. Issues

| # | timecode | severity | what | fix | blocks? |
|---|---|---|---|---|---|
| 1 | 5.00 -> 5.03 s (f150 -> f151) | **major, continuity break** | From before K1 (f96) through K8 (f150), a moonlit window with leaves sits at x about 950 to 1080, y about 620 to 1000. It is the brightest thing in the room after the hand. At P1 it is gone: in its place are a dark wardrobe edge and a table lamp, and the bed's lit edge moves from about y 1300 (K) to about y 1240 (P) with a different shape. The jamb, the top wall and the left part of the bed hold to within 1 to 2 px. Only this lower-right part of the room changes. Frames: `qa-v9.4-frames/f150-170-window-vanishes-2.5x.png`, `f105-151-K-cuts-and-K8-P1.png`. | Make the K and P rooms agree on the right: paint the window out of K1..K8 (and out of the area before K1) so the wardrobe and lamp match P, or paint the same window into P1..P4. Or extend the old-K-room fill over the right side of the P panels with the soft seam, so one room shows throughout. | **Yes** (rubric: any continuity break) |
| 2 | 0.00 to 1.00 s (f0 to f29) | minor | The empty room is now readable (mean luma 15.5, no longer black: blackdetect is clean), but it is still **still**: phase correlation f0 vs f10, f20, f29 gives 0 px on every corner. The "slow push" is not there. | Add a real push (about 3% over 1 s). | No |
| 3 | 3.43 to 3.50 s (f103 to f105) | minor | Safe zone: K1's fingertips rise at x about 75 to 180, y about 1460 to 1650. That is mostly under Instagram's bottom 420 px (the caption and buttons), so the first sign of the hand may be hidden on a phone. K2 (f106) and later are clear. | Raise K1 about 150 px, or accept that K2 is the first readable hand. | No |
| 4 | held | minor | The eye halo (the "not glowing" rule) and the 7 px far-wall shift (now gone: K cuts hold to within 2 px) are carried. Only the halo is left. | As before (his call). | No |

## 3. What was asked, checked

**3.2 to 6.2 s, K cuts and K8 -> P1**
- Room (top wall, window, bed) holds to within 2 px across every K cut (f103, f106, f108, f109 and on) and across K8 -> P1
  for the top wall and bed. The window region holds through K, then changes at P1 (issue 1).
- Jamb: left/right edge x 67 to 68 / 117 on every frame from f100 to f151 (no step at any cut). After P1 it drifts
  smoothly with the push (64/114 at f165, 58/108 at f185).
- **Hand size across K8 -> P1: matched.** Same position on the jamb, same finger length (reach about 170 px), 3 thin red
  bangles in both. Sourabh's change (1) works, and the v9.1 to v9.2 held continuity item is closed.
- Seams: no line or brightness step at the soft seam in any frame, including the lit frames f159 and f161.
- Nothing doubled: every frame is one drawing (K1 tips, K2 open palm away from the jamb, K3, then the grip).
- **Diya/flame:** no warm flame-coloured pixels in any forward frame (f0 to f250), including H4 0 to 1 s and every K and P
  frame. The only warm hits are fingernails and VHS colour fringing in the rewind (f251 to f264, f275), looked at: not a flame.
  The v9.2 candle at the P room's right is gone.

**First strike (1.00 s)**
- f29 (empty H4) -> f30 (L1b-2, lit) is registered to 0 px on the wall and bed: the room does not jump, and she simply
  appears in the dark doorway on the flash frame. Thunder rises at 1.02 s with the crack at 1.07 to 1.08 (+1 to +2 frames).
- Readability: on the flash (f30, mean luma 33) she reads as a grey robed figure with hair over the face, standing back in the
  black doorway. She is small (about 130 x 330 px), which is right for "far". In the dark frames f31 to f40 she is faint
  but still there at 5x, in the same pose and place (the lightning rule holds). Strike 2 (f41) moves her on a flash.

**Hit, rewind, card: unchanged**
- Hit onset 7.16 s on f215, cut dead at 7.37 (f221). Frames f211 to f221 differ from v9.2 by mean 0.8 to 1.3 (grain, and the
  candle removed from P), and the eye stays centred. Card f281 to f316, "3 din pehle...", 1.2 s, no em-dash. The rewind (f251
  to f280) replays the new grab and peek and is clean.
- Sound identical to v9.2: "Beta" -14.7, hit -6.3 (+8.4 over "Beta", rule 8), thunder -13.1 (hit +6.8, rule 6).
  ebur128 -15.0 LUFS, LRA 12.2, true peak -1.4 dBTP.

## 4. Scripted results

ffprobe 1080x1920, 30 fps, H.264, AAC 48 kHz, 10.567 s, 317 frames. blackdetect: 1.67 to 2.07, 2.40 to 3.43, 7.37 to
8.37, 9.37 to 10.53 (designed). The opening is no longer black. freezedetect: none. flicker_scan: 2.067 (strike 3,
designed). dropout_scan: f30 to f32, f41 to f44, f66 (strikes), f160 (peek dip), f216 (shake), f275 (rewind strike): designed.
silencedetect: none.

## 5. Good (keep)

- One layout for all 12 panels: the hand never changes size, the jamb never moves, and the room top and bed hold to within 2 px.
  This is the cleanest the grab-to-peek has been.
- L1b-2 in the dark doorway is a better first sight than the lit doorway: you have to look for her.
- No diya anywhere, as Sourabh asked.
