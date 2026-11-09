# Independent QA: render/s1-s5-E2.mp4, re-check against qa-E1-independent.md (2026-11-05)

Same method as E1. Frame = absolute film frame (film x 30), t = film - 49.90. Peak measured in plate coordinates; E2's push is 1.15 over 14.85 s (not 13.70), confirmed by fitting the room frame by frame. Build notes treated as unverified.
Not done: QuickTime playback. Sound is measured only; the MP4 audio decodes bit-identical to E1, so E1's sound results stand.

## Verdict: FAIL

3 major, 5 new minor (8 E1 minors carried, left or his call), 0 say-see mismatches. It fails on one rule: N2 is a light continuity break. All E1 majors are fixed. **Scene 4's picture has one major left (N3). The other two come from the new hall grade.**

## E1 majors

| E1 | Result |
|---|---|
| M1 double face | **FIXED.** Frames 1578 to 1592: heads land on each other, one face at phone speed. Far arm and plate still ghost softly for 0.4 s (see n1). |
| M2 cord | **FIXED**, rough patch (n2). Cord now on the arm and over the rail through shot 11. |
| M3 warp | **FIXED.** Tile lines straight, nightstand corner intact on 1872 and 1880. The small scratch on the cord remains (about x 755, y 1259), freeze only. |

## MAJOR

| # | Time | Category | What is wrong | Phone speed? | Exact fix |
|---|---|---|---|---|---|
| N1 | Film 99.10 to 106.10, frames 2973 to 3183 | Hall grade, plate damage | The grade's region caught things that are not glow. **N5-01 (99.10 to 100.80):** the lower wardrobe door has gone pale grey-white under a brown upper door, with a hard seam, and the bag handle is grey (compare frame 3000 with E1 at 100.0). The floor spill became a milky haze. **N5-03 (102.40 to 106.10, a 3.7 s hold):** a yellow dash and a dark smudge at the threshold (frame 3120), and pale arcs on the floor. | **Yes.** The wardrobe is plain to see. The threshold marks show on the hold. | In `make_hf_e2.py` (HALL, reg): keep the wardrobe, bag and door out of the region; on the floor pull the spill down to the neighbouring tile values, no lift. Clone floor over the dash and smudge. Check 3000 and 3120 at full size. |
| N2 | Film 106.10 on, N5-04 to N5-08, worst 111.40 to 112.90 | Continuity, light | The grade stops at N5-03. Her door's bright gold slit is back on the fall shot, and N5-08, which has N5-02's framing, shows the door strip, wall glow and floor spill warm again. The hall is dim and cold at 100 to 106 and warm at 106 to 113 with nothing changing. Shot 15 said night-bulb level. This is outside the 99 to 105 you asked about, but it is caused by that grade. | Yes on N5-08 against N5-02: same framing, different light. | Apply the same gains to the door slit and glow on N5-04 and N5-08, and to any later plate showing her door. Also the slit on N5-01, still bright gold over a cold floor. |
| N3 | t 29.67 to 30.00, film 79.57 to 79.90, frames 2388 to 2396 | Hand, ghost | The lowering is 9 frames, not 6 (0.3 s). A see-through arm slides over the rail and cord in overlapping steps. On 2390 to 2393 the raised hand, the sliding arm and the resting hand all show: three far arms. The tablet fades at her lips. Same fault as D4's M7, a major there. | **Yes**, as an arm melting downward for 0.3 s, though it moves with the action, so it is not ugly. Clean hand at lips lasts only 2382 to 2388 (0.2 s); it reads above half strength for about 0.5 s. | Shorten the dissolve in (28.90 to 29.30) and hold the clean plate to about 29.85, so the key action is seen. Lower the arm in fully opaque steps over the clean plate, no alpha, resting hand appears only on the last step. Or one drawn in-between, full panel. |

## New material, as asked

| Check | Result |
|---|---|
| Shot 12 to S13-lips, two arms | PASS on the clean frames: near arm curled, far arm at lips, two arms (2384 to 2388). Tablet between the lips, bowl empty. Reads as "she takes it", fixing E1's lost action. Ghost: N3. |
| Join 81.9 | No black, min mean luma 23.8 of about 105. Both eyes shut on both sides, which helps. **Two heads are visible on 2456 to 2458 at about a fifth of brightness.** At normal speed 0.1 s, reads as a dim soft dissolve. Minor (n3). |
| Shot 14 dry start | PASS. Dry to 2494. Tear starts 2496, runs in steps, full at 2514 (film 83.80), before film 84. Stays to the end, no step. Heavy tear reads well at phone size. |
| P-dry to open | Eyes open 2488 to 2496; 2490 and 2491 have iris through lid and a doubled lip, like a blink. Fine at speed. |
| P-hard from film 88 | PASS. Hold 2652 to 2734 is steady: no doubling, jaw max 2.26, hair max 3.71, room 1.04 of 255, no step. **Mouth state matches E1 on all frames 2517 to 2769 (0 differ), so lip sync is intact.** Brows and shut eyes hold. Fades in and out show cloudy grey eyes on about 2642 to 2646 and 2738 to 2742 (n4). |
| Smile hold, fade | PASS. Smile full from about 2828, clear to 2868: 1.3 s (E1 0.48). Fade smooth over 1.5 s, swap in the dark, no double. m7 fixed. Lip double now only 2824 to 2826. |
| Shot 15 | PASS, tight. Steady at luma 38.7 on 2912 to 2955, 1.43 s, about 1.7 s counting the rise. At 360 px wide the head turned to the door reads at once; eyes open reads as a small dark dot, enough on a good screen, marginal on a dim phone. See n5. |
| Hall grade | FAIL: N1, N2. The idea works: the room behind the door now looks like a night lamp. He is untouched. |

## E1 minors

| E1 | Result |
|---|---|
| m1 ghost hands | Unchanged, left. |
| m2 brow wash | Better: 1 frame at 2517, 2763; 2627, 2628 in the blink; 2829 to 2831 gone. Accept. |
| m3 smile lip | Fixed enough. |
| m4 sobs | Moot. Closed frown on P-dry. |
| m5 shot 12 | Still one drawing, now helped by the lips shot. Accept. |
| m7 | Fixed. |
| m8 bowl to glass | Fixed. Face between them 5.43 to 5.93; no longer reads as one object. |
| m6, m9 to m13 | Unchanged, his calls. |

## MINOR (new)

| # | Time | What is wrong | Phone speed? | Exact fix |
|---|---|---|---|---|
| n1 | Frames 1578 to 1592 | Residual dissolve ghost: far arm, plate, tray. | Soft, acceptable. | Leave. |
| n2 | Shot 11, frames 2193 to 2319 | Cord patch is rough at full size: it starts with a square cut at the sleeve, and brought an outlined wedge of nightstand with it. Stripes are harder and darker than the coil elsewhere. | Reads as a cord. The wedge is faint. | Remove the wedge, tuck the start behind the sleeve, soften stripe contrast to frame 1625's. |
| n3 | Frames 2456 to 2458 | Faint two heads (above). | Barely. | One frame shorter, or leave. |
| n4 | Frames 2642 to 2646, 2738 to 2742 | 12 frame eye fades on the biggest face: cloudy grey eyes. | Slight. | 6 frames, like the blink. |
| n5 | Film 97.10 to 98.50 | Shot 15 clear only 1.4 s (E1 2.5). Enough, but it is the scene's last image. | Short. | His call: +1 s moves Scene 5 and its cues. |

Also: chin crease squiggle on P-dry, frames 2470 to 2488, reads as a trembling chin, fine.

## Scripted results

3387 frames, 112.90 s, H.264, AAC 48 kHz stereo. Flicker 0, dropout 0. -16.7 LUFS, peak -2.4. Black from film 46: 49.87, 96.43, 98.80, all designed. The dip at 81.9 no longer registers. Freeze from film 46: none.

Builder's claims: confirmed for M1, M3, smile, P-hard, mouths, tear, shot 15 time. Understated: 6 ghost frames (9, and three arms), the 81.9 blend, "faint warm trace" (N1 is much more). Not mentioned: the wardrobe, N5-04 and N5-08's light.

## Good, do not break

Peak still one head with the mouths on the take. The tear arriving is a real gain. P-hard climbs where E1 stalled. No black at the break. Smile now lands.
