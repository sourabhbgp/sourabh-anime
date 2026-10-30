# QA full-v4b (out/full-v4-less.mp4, out/full-v4-more.mp4), 2026-10-29

Independent QA of this build's changes (items 1 to 6 of the brief). Frame numbers are global (30 fps, frame = t x 30).
Picture of LESS and MORE is identical (framemd5 of all 4566 frames match).
Frame sheets named below are in /private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/40dec059-aa61-42fb-a612-6b5149915ef7/scratchpad/qaW/.

## Verdict: FAIL (1 major continuity/cut glitch in S9; 1 major mouth-style switch in S6 for his call)

| Item | Result |
|---|---|
| 1. S6 call, one mouth style | PASS for the whole N6b call (2226-2523); FAIL-for-his-call on N6c (2524-2534), see #2 |
| 2. S8 lever + door hand | PASS (no plate jump, no seam, Kaun mouths clean); 2 minor notes |
| 3. S9 one stammered call | Lip sync PASS, on screen the whole call PASS, music cut PASS; FAIL on the cut back to her (#1) |
| 4. S10 no music | PASS |
| 5. CTA pills + lips | PASS (gaps equal, inside y 1500, SHARE clear of the card, pops on the words, lips not legible) |
| 6. Whole file | PASS |

## Issues

| # | Frames / time | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 3634-3636 (121.13-121.20) | major | cut / continuity | The cut back to her (T_D = T_E = T_F = 7.88 local) lands only 2 frames before pull 5 (ZIP[4] = 7.95). We see 2 frames of the old bag (M9z3, dark empty mouth), then the hard swap to M9c (bag open, contents) under the 2-frame jolt. On a phone it reads as a flash cut / glitch, not as her pulling the zip. (Bag state itself is continuous: pull 4, heard off screen at 118.94, changes no drawing, so M9z3 before 3525 = M9z3 at 3634.) Frames: `bag2.png` in the scratch folder. | In `render_s91011v6.py` set T_D/T_E/T_F to 7.40 (120.64 global, just after the stammer ends 120.61) so M9z3 holds about 16 frames before pull 5 swaps it; or, if his face must stay longer, set them to 7.95 so her shot opens ON the pull frame with M9c and the jolt (no old-state frames). |
| 2 | 2524-2534 (84.13-84.47) then 2535-about 2690 | major (his call) | lip / mouth style | After a call where every mouth is the mouth sheet, N6c-panic (phone drop, head to the door) shows its own drawn WIDE-OPEN mouth for 11 frames in silence (audio there is the end tone and the drop, no gasp). Right after, S7b-terrified carries a drawn teeth grimace, also silent, for about 5 s. If "one mouth style, no teeth grimace" means the whole S6/S7 run, both fail; N6c is the obvious one (a mouth-style switch on the very next drawing after the call). Frames: `t5.png`, `s7faces.png`. | N6c: a ChatGPT mouth edit to a closed, pressed mouth (the mouth sheet is frontal, it will not fit his profile), or drop N6c and cut N6b -> S7b on the drop. S7b: ask Sourabh whether the grimace stays (previous fix log listed "the silent grimace" for him); if not, an edit to pressed lips. |
| 3 | 97.13-97.19 | minor | sound | Digital zero (below -90 dBFS) runs 94.99-97.19 in both versions: 0.06 s (2 frames) past S8's first frame at 97.13. Inaudible, but not exactly "only the designed 94.99-97.13". | Start S8's room tone at 97.13 or accept. |
| 4 | 3225-3242 and peek 3 (about 108.07-109.5) | minor | physics | The lever press is animated before peeks 1 and 2 and springs back after peek 1 (3121-3127, on twos). After peek 2 the spring back is off screen (Preact2's wide already shows the lever level, hand on it), and peek 3 opens with no press at all. Not a jump or seam, only a gap in the new logic. | Optional: 3 to 4 press frames on Preact2's last frames before the dark of peek 3, or accept. |
| 5 | 4480-4487 (149.33-149.57) | minor | safe zone | FOLLOW's body peaks at y 1492 in its pop (rest 1481); its soft drop shadow reaches y 1506 for 8 frames. The shadow is faint. | Optional: pop 6 px higher, or accept. |
| 6 | 148.72-149.64 | note | say-see | Could not verify the "follow" onset by measurement: "comment karo" ends about 148.72, then about 0.9 s of soft voice (the compressed "aur" and a soft "f"), the loud "...llow karo" is 149.64-150.04. The FOLLOW pill pops at 149.27 (the clock's w_follow). If, by ear, "follow" lands at 149.6, the pill is 0.35 s early. | Listen once; if early, set w_follow to the heard onset. |

## Item 1, S6 call (2059-2913): checked every frame of his face 2180-2540, lifted, at 1.6x (mouth) and 0.95x (face)
- N6a (2182-2225): its own closed lips, no movement. N6b (2226-2523): one mouth style throughout, the sheet's closed
  line in every silent frame; eye/brow states (fear 2310, fear2 eyes-side 2356, blink 2441-2443, wide 2444, 2491,
  2508) swap only eyes/brows, mouth position and style unchanged, no seam, no double mouth.
- "Hello...? Kaun?": voice 2254-2262 and 2285-2291; mouth open 2254-2263 and 2285-2292, closed onsets, no 1-2 frame slips.
- Whispered "Hello...?": voice 2408-2421; mouth 2408-2425 (half-open run ends easing down). 2427-2432 is the line's
  breathing (loud, phone band): mouth correctly closed.
- No mouth movement anywhere in silence inside N6b. Issue #2 is N6c/S7b only.

## Item 2, S8 (2914-3396)
- Lever press 1: 3023-3028 (100.77-100.93), on twos, then cut to peek 1 at 3029. Spring back after peek 1's shut:
  3121-3127, then level 3127-3131; press 2: 3132-3136, cut to peek 2 at 3137. Plate, keyhole and rose do not move
  (keyhole x 340, y 400 in every frame of the crop); no paste box edge, no seam at 1.5x; fist closes round the lever.
- "Kaun...?" voice 2955-2964, mouth open 2960-2965 (2955-2959 the mouth is still below frame in the push);
  "...Kaun...?" voice 3008-3015, mouth 3009-3016, closed before and after. Clean.
- Blacks 100.97-101.20, 108.07-109.53, 110.77-111.63 are the closed-crack frames, unchanged from v4 (same list as
  qa-full-v4-C).

## Item 3, S9 (3397-3824)
- Cuts: F9 wide -> M9 at 3427 (on the far flicker), M9 -> F9 at 3525 (117.50), F9 -> M9 at 3634, snap at 3681
  (122.70), F9 terror 3733, black 3803, S10 at 3825. He is on screen for the whole call (3525-3633; voice 3550-3616).
- Lip flap: open 3551-3617 against voice 3550-3616; closed 3597-3600 on the stammer's gap; closed 3618 onward and
  before 3551. At 2x no seam, one mouth style. The 3544-3545 breath has a closed mouth (fine).
- Zip: pulls at 114.84, 115.94, 116.99 (on screen, M9z1/M9a/M9z3), 118.94 (off screen, no drawing change), 121.19
  (M9c). See #1 for the cut timing.
- Music (gain-matched residual of full-audio-v4-less minus full-audio-v4): rises from 113.75, about -33 dBFS under
  the call, drops at 122.50 (residual -26 -> -40), 0.19 s before the snap; config M6 113.60-122.50 with a 20 ms out.
  LESS and MORE identical here.

## Item 4, S10 (127.5-139.68)
No music in either version: config sets have no M5a; the residual tracks the base mix 30 dB down (limiter mismatch,
not a cue). Only room sound and dialogue.

## Item 5, CTA (4190-4566)
- Rest positions (frame at 151.5): SHARE y 1148-1241 x 410-671, COMMENT y 1268-1361 x 360-719, FOLLOW y 1388-1481
  x 386-693. Gaps 26 / 26 px (equal). Card bottom edge about y 1121, SHARE top 1148: 26 px clear.
- Pops: SHARE first visible 4392 (146.40, word 146.42), COMMENT about 4430 (147.68), FOLLOW 4478 (149.27, clock
  149.28). Slide-up + fade, eased. Max pill bottom 1492 (see #5 for the shadow).
- Her lips at 145.6 and 148.5, lifted gamma 1.5: sunk in the hair's shadow, not legible.

## Item 6, whole file
- ffprobe: both 1080x1920, 30 fps, H.264, 4566 frames, 152.200 s; AAC 48 kHz stereo 152.200 s. Durations match.
- blackdetect: 45.67-46.03, 56.43-59.90, 66.20-67.47, 100.97-101.20, 108.07-109.53, 110.77-111.63, 112.67-113.23,
  126.77-127.50, 142.70-143.00: all designed and the same as qa-full-v4-C. freezedetect (n 0.003, d 1.5): none.
- flicker_scan: 0 flash frames. dropout_scan: 13 suspects (108-111 hook, 2713/2730/2750/2759/2760 S7 slam crack
  light, 3429-3430 and 3496-3497 S9 far lightning): every one looked at, all designed flashes.
- ebur128: LESS -14.5 LUFS, true peak -1.0 dBTP; MORE -14.9 LUFS, -1.1 dBTP.
- silencedetect (-45 dB, 1 s): 8.52-10.18 (hook), 94.98-97.41 (designed S7 silence), 112.71-113.94 (S8 black,
  -66 dB floor). Digital zero only 94.99-97.19 (#3).
- check_framing.py: not applicable (it reads HyperFrames HTML; this reel renders in Python). Safe zones checked by
  hand on the changed scenes: pills x 356-723, nothing in the right strip, nothing below y 1500 but the faint shadow.

## Good, keep it
- The N6b call is now clean: one mouth, eyes-only reactions, no seams, closed in every silence.
- The lever press and spring back after peek 1 read as real physics; the plate never moves.
- The S9 stammer on his face with the push then creep, and the music's dead stop before the snap, work.
- CTA pills: equal gaps, compact, pop on the words.
