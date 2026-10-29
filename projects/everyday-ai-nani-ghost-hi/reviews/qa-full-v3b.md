# QA: out/full-v3b.mp4 (hook to CTA, S4 one tilt, new CTA, qa-full-v2 folded), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. All 4582 frames extracted at full size; every frame of v3b compared with
full-v2 (offset 0 before S4, +9 after) to find what changed; inside every changed range a per-frame difference over
the face, bag or body region found every swap by number, and each swap was looked at full size (with a difference
image where needed). Every lip-flap span strip-checked frame by frame against the audio envelope (30 fps bins).
Frame numbers are 0-based at 30 fps (time = frame / 30).
Evidence: `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/qafv3b/`
(`all/NNNN.jpg` = frame NNNN-1; `sh/cta1.jpg`, `sh/cta2.jpg` CTA every 4th frame; `p4294.jpg` CTA dissolve;
`p4560.jpg`, `cuts_cta.jpg`, `sz.png` CTA3 / safe zones; `sh/rim.jpg` S6 rim; `sh/zip5.jpg`, `sh/zip1.jpg` S9 zip;
`sh/s5m.jpg` "Haan Mummy"; `sh/s5e.jpg`, `sh/s5n.jpg`, `dsw.png` S5 eyes; `sh/s2l1.jpg`, `sh/s2l2.jpg` S2 lips;
`sh/s4a.jpg`, `sh/s4c.jpg` S4; `sh/drop2.jpg` phone dim; `sh/s7.jpg`; `sh/s8m.jpg`; `sh/s10m1.jpg`, `sh/s10m2.jpg`,
`sh/s10e.jpg` S10; `hands.jpg` CTA hands at full size). Labels on `sh/cta1.jpg`, `sh/cta2.jpg`, `sh/ov1.jpg` and
`cuts_cta.jpg` are file numbers (frame + 1); all other sheets and every number below are 0-based frames.

Changed vs full-v2: S2 611-698, S4 1205-1354 (new), S5 1355-1953, S6/S7 2059-2913, S8 2931-3142, S9 3432-3564,
3635-3680, 3754-3802, S10 3826-3999, CTA 4190-4581 (new). Everything else is v2 to the grain.

## 1. Verdict: FAIL (1 critical, 6 major, 6 minor; no MISMATCH line)

Most qa-full-v2 fixes landed (section 6). The fail: the S6 rim still pops (the unmasked swallow state), the new CTA loses the "Follow karo" card on its cut, two cross-dissolves show double bags/hands, the pointing
finger sits under Instagram's button column, CTA3 is a dead still under her lines, and the middle m of "Haan Mummy"
still does not close.

## 2. Issues (by time)

| # | Frames (time) | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 1447 to 1692 (48.23-56.40) | minor | composite | S5 wide eyes on step 3: only the eyes change (brows, jaw, cheek stay: good, `dsw.png`), but the feathered ellipses also lift the skin around both eyes by about +6 levels (43 to 49 in the eye band) and warm it, so a lighter pinkish patch sits around his eyes for the rest of the shot (`sh/s5n.jpg`). His pupils still point picture-right, not at the door. | Match the ellipse's skin to N5g (multiply only the dark lines/whites in, or grade the patch to the surround); optional: pupils up-left. |
| 2 | 1849-1860 (61.63-62.00) | major (carried #4, half landed) | lip flap | "Haan Mummy": the m onset closes (1849, one frame), but the middle mm (1856-1857) is the small-open state, not closed; open 1858-1859, closed 1860 (`sh/s5m.jpg`). The envelope has no dip there (a voiced m), so a dip-finder misses it. | Force state 0 on 1856-1857 by the syllable ("Mu" 1850-1855, "mm" 1856-1857, "y" 1858-1859), not by the envelope; 2 frames on the onset (1849-1850). |
| 3 | 2332-2346 and 2491-2507 (77.73-78.23, 83.03-83.57) | major (carried #5, NOT fixed) | composite (light) | The blue phone rim on his picture-left cheek and jaw still switches off at 2332, on at 2347, off at 2491, on at 2508 (cheek B-R 27 -> 1 -> 27), and the jaw contour changes (`sh/rim.jpg`). The join does carry render_s67v5 (the phone dim and the S7c hold are in it), and fear/fear2 are masked now; these two spans are the 0.5 s **swallow** windows (REACT: T_BREATH+0.75 to +1.25 and T_CUT-1.1 to -0.55), and N6B_SW (like N6B_BL, the blink) is still pasted as a whole face, unmasked. | Build N6B_SW and N6B_BL with the same `_FM` mask as fear/fear2 (eyes, brows, mouth; widen the mouth ellipse for the swallow's throat/lip if needed) and verify cheek B-R stays about 27 on 2332 and 2491. |
| 4 | 2826 (94.20) | minor | expression cut | S7c (on his side, hands over ears) to N5g-hold (on his back, hands at chin) in one frame in the same framing, 2 frames before the door glow starts to die (2828; out by 2836). The flame-out covers it only partly. | Put the swap on 2829 (the first big drop of the glow), or a 4-6 frame dissolve of his body region. |
| 5 | 3479-3481, 3511-3512 (115.97-116.03, 117.03-117.07) | minor | dissolve | Zip pulls 2 and 3: the 3-frame dissolves show 1-2 frames of doubled zip line and doubled hands (`sh/zip1.jpg`). Short, but it is a ghost. | Hard-swap on the pull frame (as in v2) or register the states first; a dissolve only between drawings that overlap. |
| 6 | 3636-3648 (121.20-121.60) | major | dissolve (double exposure) | Pull 5: the 0.4 s dissolve M9z3 -> M9c shows two bags, two pairs of hands and two sets of handles at once for about 8 frames (3639-3645 worst, `sh/zip5.jpg`). Worse than the v2 pop. | Register M9c's bag and hands onto M9z3 (scale/shift) before dissolving, or an in-between drawing; failing that, a hard swap on the pull with a 2-frame camera jolt. |
| 7 | 3843-3874 (128.10-129.13) | minor | expression | Y1-confusedL's drawn mouth is ajar with teeth while he is silent (static, not flapping; Mummy starts at 3875). | Optional: mouths-Y1 state 0 on confusedL too. |
| 8 | 4286-4303 (142.87-143.43) | major | dissolve (double exposure) | S10c-open -> CTA1: the bag moved in the edit, so the 0.6 s dissolve shows two zippers, two pairs of handles and a ghost bag edge at the right (`p4294.jpg`). | Register CTA1's bag onto S10c-open's before the dissolve, or keep the bag region from S10c and dissolve only her face in. |
| 9 | 4338-4352 (144.60-145.07) | minor | audio | Digital zero (-180 dB) for 0.5 s in the pause before Nani's "Beta". | Keep the room tone under the pause (about -60 dBFS). |
| 10 | 4355 / 4396 (145.17 / 146.53) | critical | continuity (prop) | CTA2 (its own closer shot): she holds the "Follow karo" card in her picture-left hand in front of the bag. CTA1 before it and CTA3 after it (the wide of the same moment) have no card anywhere, and in CTA3 a hand points from the far side of the bag. The card appears on one cut and vanishes on the next (`cuts_cta.jpg`). | Put the card in CTA3 too (the same card, perspective-mapped, held in her near hand while the other points), or keep CTA2 to the end of "follow karo" and drop CTA3's wide; at least the card must still exist in the wide. |
| 11 | 4396-4581 (146.53-152.73) | major | safe zone | CTA3: her pointing finger tip sits at about x 1000-1075, y 960-1000, inside Instagram's right button column (x > 940, y 900-1500) and touching the frame edge (`p4560.jpg`, `sz.png`). Her eye is at x about 65, on the 60 px side margin, half her face off frame (minor part). | Frame CTA3 so the hand ends by x 900 and above y 880, or move the shot left (cx lower) and accept less of the bag; keep her eye beyond x 120. |
| 12 | 4447-4529, 4540-4580 (148.23-151.03, 151.27-152.70) | major | dead still | CTA3 does not move: the drift ends at 4333, so between pill pops the picture is a still for 2.8 s and 1.4 s under "Comment karo... aur follow karo" and her laugh (freezedetect at n=0.01). Also 4220-4285 (140.6-143.0, S10c frozen under the narrator, designed). | Keep a slow push through CTA3 (z 1.14 -> 1.20 over its 6 s), and a small life cue on the laugh (a 1-frame eye flicker or a 2-3 px hand tremble). |
| 13 | 4355-4395 (145.17-146.50) | minor | text / say-see | The card reads "Follow karo" (1.37 s on screen, readable) while she says "Beta..." and then "share karo": the card asks for the last thing first. | Optional: card "Share karo", or show it on "follow karo". |

Carried minors, unchanged: digital zero 94.98-97.40 (designed silence after the diya), near-silence 112.70-113.94 at
S9's start, the S9 buckle reads as a camera sink, not a slide.

Checked and clean (changed ranges):
- S4 (1205-1354): one smooth eased tilt (per-frame motion 7 to 14, no step), photo to charpai; at 1307 the band swap
  lands on one frame: diya lit AND bag gone (a darker patch where it sat), no seam at the band edges, the room above
  the band identical; the wick catch is on 1307 (43.567 s). The cobwebs change shape with it (reads as part of the
  moment). Hard cuts 1204/1205 and 1354/1355 clean.
- S2 lips: closed on "number" (642-643, the -27 dip) and "baje" (685-686); open on onset, closed after (692). Fixed.
- S5: brows, cheek and jaw stay put on all three changes (1447 eyes, 1559 held-breath mouth, 1613 flinch mouth);
  difference images show only the eyes or the mouth.
- S6 phone: N6c-panic's screen dims over 2524-2534 (screen p99.5 158 -> 86), then dark on the blanket at 2535. Fixed.
- S7: S7c held from the first slam to 2825 (no swap on the dead stop), S7d1 gone. Fixed (see #4 for the swap frame).
- S8: B8 in silence on mouths-B8b-fear state 0 (3018-3028, closed to the cut). Fixed. Second "Mummy" closes on both
  m (3002, 3005-3006).
- S9: pull 4 holds M9z3; thud F9b on the onset (3786); flickers and snap unchanged.
- S10: YC gone; eyes open on the waking breath (3843); the glance right on Mummy's call (3879, +4 frames); Mummy's
  line under a closed mouth (3872-3914); reply on confusedR + mouths-Y1: closed on the "M" onset (3962-3963) and the
  mm (3974-3975), pauses closed (3946-3952), closed at the end (3987). Fixed. No pop at 3922 any more.
- CTA: pills spelled SHARE / COMMENT / FOLLOW, Latin, amber on dark, x 502-1005, y 410-863 (inside every safe zone,
  75 px from the right edge); each pops on its word (share 4397, comment 4437, follow 4530) and stays to the end
  (FOLLOW 1.7 s, the shortest); no pill over a face. Last frame (4581) black.
- Hands at full size: CTA2 card hand (four fingers over the card, thumb behind, bangles clear) and CTA3 pointing
  hand (index out, three curled, thumb plausible) are clean.
- Dropout scan: 16 suspects, all designed (hook flash 108-111, slam shakes, S9 flicker dips). Flicker scan: 0.

## 3. Say-see (changed lines; others as qa-full-v2)

| Frames | Words | On screen | Verdict |
|---|---|---|---|
| 624-691 | BETA: Nani ka number... teen baje? | Y8 + mouths, closures on number / baje | MATCH |
| 1833-1860 | BETA: Haan Mummy. | N5g-r + mouths | MATCH in timing; middle m open (#2) |
| 2954-2967, 3002-3017 | BETA: Mummy...? ...Mummy... | B8b-fear + mouths, closed after | MATCH |
| 3872-3914 | MUMMY (off): Beta, idhar aana! | Y1-confusedR, mouth closed | MATCH (off screen) |
| 3928-3986 | BETA: Haan, aata hoon Mummy. | Y1-confusedR + mouths-Y1 | MATCH |
| 4190-4206 | NARRATOR: laugh | S10c frozen, darkening | MATCH (voice-over) |
| 4218-4336 | NARRATOR: Aur mat bulao Nani ko... Nani kuch kehna chahti hain. | S10c frozen; CTA1 dissolving in on "Nani kuch" (4285) | MATCH (dissolve ghosting #8) |
| 4355-4395 | NANI: Beta... | CTA2, her eye + the card | MATCH (#13) |
| 4398-4436 | NANI: share karo. | CTA3 + SHARE pop | MATCH |
| 4438-4520 | NANI: Comment karo... | COMMENT pop at 4437 | MATCH |
| 4521-4552 | NANI: aur follow karo. | FOLLOW pop at 4530 | MATCH |
| 4553-4580 | NANI: laugh | CTA3 still | MATCH (still, #12) |

The ghost echo on her voice was not judged by ear here.

## 4. SFX on picture (changed)

| Cue | Audio frame | Visual event | Offset |
|---|---|---|---|
| S4 wick catch | 1307 | diya lit + bag gone at 1307 | 0 |
| S7 flame-out | about 2828 | glow dies 2828-2836; body swap 2826 | -2 (#4) |
| zip pulls 1-3 | 3445, 3478, 3510 | 3-frame dissolves from the pull | 0 (#5) |
| zip pull 5 | 3636 | dissolve 3636-3648 | 0 (#6) |
| thud | 3786 | F9b at 3786 | 0 |
| pill pops | share 4397, comment 4437, follow 4530 | pops | 0 to 1 frame |

## 5. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 152.733 s, 4582 frames (S4 150 + CTA 392 as built).
- ebur128: -14.8 LUFS integrated, true peak -1.7 dBTP, LRA 18.1. Pass.
- blackdetect: 56.43-59.90, 66.20-67.47, 100.97-101.20, 108.07-109.53, 110.77-111.63, 112.67-113.23, 126.77-127.50:
  all designed (as v2, shifted 0.3 s). The old S11 black is gone.
- freezedetect (n=0.003, d=1.5): none. At n=0.01, d=1.0: 140.60-143.00 (S10c freeze, designed), 148.23-151.03 and
  151.27-152.70 (CTA3, #12); 113.23-114.23, 119.63-121.13, 124.43-125.47 (S9 holds, carried).
- silencedetect (-45 dB, 1 s): about 8.52-10.18, 94.98-97.40, 112.70-113.94 (carried). Plus 0.5 s digital zero at
  144.60 (#9, under 1 s).
- flicker_scan: 0 flash frames. dropout_scan: 16 suspects, all designed.
- check_framing: ok. Safe-zone sheet over the CTA: finger in the right column (#11), pills and card clean.
- Not done here: playing end to end in QuickTime (the builder must).

## 6. qa-full-v2 fixes

| v2 # | Status |
|---|---|
| 1 S2 m/b closures | landed |
| 2/3 S5 eye-only changes | landed (brows/jaw stay); new skin lift in the ellipse (#1) |
| 4 "Haan Mummy" | half: onset closed, middle mm open (#2) |
| 5 S6 rim light | fear/fear2 masked, but the swallow state still kills the rim (#3) |
| 6 phone lit/dark | landed (dim 2524-2534) |
| 7/14 S7 same-framing pops, S7d1 | landed (swap moved to the flame-out, #4 timing) |
| 8 B8 mouth in silence | landed |
| 10/12 zip pops | replaced by dissolves that ghost (#5, #6) |
| 13 buckle | camera sink added |
| 15/17 S10 head jump / pop | landed (YC dropped, reply on confusedR) |
| 16 confusedR mouth | landed (closed) |
| 18 middle m of "Mummy" | landed |

## 7. Genuinely good (keep)

- S4: the one-frame vanish (diya lit, bag gone) on the wick catch after a slow tilt from her photo: clean and eerie.
- The CTA idea: the frozen bag shot, her eye, the card in marker that reads as written on cardboard (ink multiplied,
  perspective right, readable on a phone in 1.37 s), and the pills popping exactly on her words.
- S10's reply is now one face with real closures; S8's closed silent mouth; the phone dimming before the drop.
- Loudness is even across the reel and the new CTA (-14.8 LUFS, -1.7 dBTP).
