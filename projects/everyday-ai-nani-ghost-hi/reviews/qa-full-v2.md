# QA: out/full-v2.mp4 (hook to S11, expression pass, new CTA), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. Scope: all scripted checks over the 4575 frames; every frame from 45.3 s
(S5) to the end extracted at full size (frames 1360 to 4574) plus S2 (580 to 1359); a per-frame face-region difference
over every expression span (every swap found by number, not by sampling), then each swap looked at full size with a
difference image; every lip-flap span strip-checked frame by frame against the audio envelope (30 fps bins).
Frames 0 to 1359 are identical to s10-v1 (PSNR inf on 1352 of 1360 frames), so hook to S4 carry qa-s10-v1, except the
S2 lip strips, re-checked here at Sourabh's request.
Evidence: `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/qafv2/`
(`all/NNNN.png` every frame; `fd.txt` per-frame diff; `sheet01-11.jpg` 2 fps; `s5all.jpg`, `p1429.jpg`, `p1622.jpg`
S5 swaps; `mum1.jpg`, `beta5b.jpg` S5 lips; `s2a.jpg`, `s2b.jpg` S2 lips; `s6a.jpg`, `s6b.jpg` S6 lips; `c67a.jpg`,
`p23.jpg`, `p2500.jpg`, `p2517.jpg`, `q12.jpg` S6 states; `c7.jpg` S7; `s8m2.jpg`, `s8m3.jpg`, `c8.jpg` S8; `zip.jpg`,
`snap.jpg`, `f9m.jpg` S9; `s10c.jpg`, `p3888.jpg`, `p3931.jpg`, `y1m.jpg` S10; `s11.jpg`; `beat.jpg`; `hands1/2.jpg`).

## 1. Verdict: FAIL (0 critical, 11 major, 9 minor; no MISMATCH line)

Every fix asked by qa-s10-v1 landed (see section 6). The fail is the new expression pass and the lip closures: several
face states are not matched to their base (light, face contour, mouth style), some whole-body and face swaps pop in
the same framing with no cover, and "Mummy" / "number" / "baje" never close on m or b.

## 2. Issues (by time; frame ranges are frame numbers at 30 fps, 0-based)

| # | Frames (time) | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 624-660, 673-691 (20.8-23.0) | major (carried, never flagged) | lip flap | "Nani ka **number**... teen **baje**?": the mouth never closes inside the line; the m and b of "number" (about 640-645) and the b of "baje" (about 677-679) sit on small-open states. Open on onset (+1 frame) and closed after: fine. `s2a.jpg` | In the S2 mouth plan force state 0 for 2 frames on each m/b (find them on the take's envelope dips), as done for "Mummy" in S8. |
| 2 | 1429, 1456, 1499, 1522, 1561 (47.63-52.03) | major | expression cut | The S5 step swaps (N5g-dart on steps 1/3/5, N5g's own face on 2/4/6) change the whole face, not the eyes: brows go from heavy frown to thin worried and back, the left jaw/cheek contour shifts about 6-8 px, the face gets paler and flatter (`p1429.jpg`, diff panel). Five hard swaps in 4.4 s read as the face flickering between two drawings. Nor does "dart" look at the door: in both states his pupils point picture-right, away from the door (upper left). Sync is right: each swap is 0-1 frame on its step. | Keep one face and move only the eyes: limit the dart mask to the two eye regions (no brows, no cheek), so only the pupils move, and make the dart pupils point up-left at the door. Or drop the alternation and use one dart on step 3, held. |
| 3 | 1622 (54.07) | minor | expression cut | The flinch on the creak (1-2 frames after the creak onset, good, reads as fear) also shifts the jaw contour slightly (`p1622.jpg`). | Same mask fix as #2 (eyes, brows, mouth only). |
| 4 | 1858-1869 (61.93-62.30) | major | lip flap | "Haan **M**u**mm**y" (S5, N5g-r): "Haan" opens and closes right (1842-1853, closed 1854-1857); the m onset is open at 1858 (the voice starts there) and there is no closure on the middle mm (open 1858-1868, closed only at 1869). | Closed state on 1858 and for 2 frames on the middle m (about 1862-1864, the envelope dip), as in S8. |
| 5 | 2341-2355 and 2500-2516 (78.03-78.53, 83.33-83.90) | major | composite (light) | N6b-fear2 is pasted without the phone's blue rim light on his left cheek and jaw: the rim switches off at 2341, on at 2356, off at 2500, on at 2517 (measured: cheek B-R +9..+28 on N6b/N6b-fear, -1 on fear2; `p23.jpg`, `p2500.jpg`, `p2517.jpg`). The jaw contour also moves and the skin warms on fear2. Four visible light pops on the close-up. | Re-key fear2's paste to exclude the cheek/jaw edge (mask the eyes, brows and mouth only) so N6b's rim stays, or add the rim back onto fear2 before pasting. Recheck the B-R value is constant across all S6 states. |
| 6 | 2533 to 2544 (84.43-84.80) | major | continuity (prop) | N6c-panic: the phone is lit, in his hand on his chest (2533-2543); 11 frames later (S7b, 2544) it lies dark on the blanket. The screen dimming was dropped in v2, so the light vanishes on a cut. | Bring back a 0.3-0.5 s dim of the screen before 2544 (or hold N6c through the drop on the S7 framing, then dim). |
| 7 | 2695 and 2775 (89.83, 92.50) | major (2775), minor (2695) | expression cut, motion | S7's full-body states swap in the same framing: S7b (hands at chin) to S7c (hands over ears, face turned) in one frame at 2695, back to S7d1 (hands at chin) in one frame at 2775. 2695 lands on the first slam with the shake, so it reads as a flinch. 2775 lands on the dead stop, in silence and with the camera dead still: his arms jump from his ears to his chin with nothing to cover it. Room behind is stable (door region diff at grain level). | 2775: a 4-6 frame dissolve of the body region (arms) from S7c to S7d1, or one in-between drawing; or hold S7c 0.5 s into the silence and move the swap onto the flame-out (2835). |
| 8 | 3031-3037 (101.03-101.23) | major | lip flap, composite | After "...Mummy..." ends (3025) the mouth is closed (3026-3030, the mouths-B8b-fear closed state), then at 3031 it switches to B8b-fear's own drawn mouth (lips apart, teeth): the mouth opens in silence for 7 frames before peek 1, and the drawn mouth does not match the mouth sheet's style (`s8m3.jpg`). | Keep mouths-B8b-fear state 0 to the cut at 3038 (or use a sheet state 1 for a parted "fear" mouth, so the style stays one). |
| 9 | 3238-3250 (107.93-108.33) | minor | staging | Preact2 is its own wider shot (ChatGPT reframed it); he backs off the door with one hand still on the handle, then peek 3 starts on his POV. Reads fine; only the change of camera distance is noticeable. | None needed. |
| 10 | 3454, 3487, 3519 (115.13, 116.23, 117.30) | minor | motion | The zip in-betweens (M9z1, M9a, M9z3) land on their pull sounds (0-1 frame), but each is a one-frame hop of both hands and the slider. Reads as stop-motion, acceptable at this size. | Optional: 3-frame dissolve of the bag/hands region per pull. |
| 11 | 3577 (119.23) | minor | SFX on picture | Pull 4 is heard with no picture change (ZSTATE after pulls 3 and 4 is M9z3 twice). | Show a 1-2 frame hand tremble on the pull, or split M9z3 / M9c with an in-between. |
| 12 | 3645 (121.50) | major | motion, continuity | Pull 5: M9z3 to M9c in one frame: the bag balloons wider and sits lower, both handles and both hands jump, and the contents (folded saree, bundle) appear at once (`zip.jpg`, last row). It is the biggest single pop in S9, right before the snap. | Dissolve the bag/hands region from M9z3 to M9c over the pull (about 0.4 s, eased), or register M9c's bag onto M9z3's outline first (scale/shift so the bag does not grow). |
| 13 | 3773-3794 (125.77-126.47) | minor | expression | F9-laugh (the buckle) reads as him standing at the door in a wide shot, knees barely bent; nothing slides. Then F9b on the floor on the thud (3795, exactly on the impact onset): the body still jumps from standing to lying between two frames of the same framing. | Optional: a slow 6-10 px downward drift of his figure over the 0.7 s hold so the buckle reads. |
| 14 | 2775-2834 (92.50-94.47) | minor | expression read | S7d1 ("eyes half open, frozen") reads as a side-eye: one brow up, eyes to the side, lips pressed; closer to suspicious than frozen fear (`hands1.jpg`, 4th). | Use N5g-hold (eyes open, frozen) from the dead stop instead, or accept. |
| 15 | 3872 (129.07) | major | head jump | YC (groggy, head up and right) to Y1-confusedL: hard swap in the same framing, the head moves down-left and rotates (`s10c.jpg`, row 1). The hook does the same YC to Y1 swap, but here it is the 2nd time and on silence. | Dissolve YC to Y1-confusedL over 6-8 frames (the faces are close in pose), or cut to Y1 on the waking breath. |
| 16 | 3888-3930 (129.60-131.00) | minor | expression read | Y1-confusedR (from Mummy's call): mouth ajar with teeth while Mummy speaks off screen. It does not move, but a teeth-showing mouth under her line can read as him speaking. | Use a closed, pressed mouth for confusedR (or mouths-Y1 state 0 on it). |
| 17 | 3931 (131.03) | major | expression cut | Y1-confusedR to Y1 (+ mouths-Y1) 3 frames before his reply: brows go from a frown to neutral, both eyes jump left/down about 40 px and widen into a blank stare (`p3931.jpg`). Reads as a pop, and the confused look he had is lost exactly when he speaks. | Play the reply on Y1-confusedR (put mouths-Y1 on it; the face outline is the same), or dissolve 4-6 frames. |
| 18 | 3973-3995 (132.43-133.17) | major | lip flap | "Haan, aata hoon **M**u**mm**y": the onset m closes (3971-3972, on the envelope dip, good), but the middle mm (about 3983, the dip to -18) stays open. The mouth patch itself matches well: skin tone, angle, size, no seam or ghost lips. Pauses closed (3955-3961), open on 3937 (onset 3937), closed 3996 (end 3995). | Closed state for 2 frames at about 3982-3984. |
| 19 | 4199-4372 and 4574 (139.97-145.77, 152.47) | minor | CTA | S11: 5.8 s of pure black under the narrator (designed; freezedetect flags it), the face from 4373 (0.3 s before her line), no lip flap needed (mouth under hair), the laugh 4548-4573 on a still face. The last frame (4574) is her face, not black: the "hard cut to black" is just the end of the file. On Instagram it loops straight to the hook, which may be fine. | If black was meant: make 4574 (or the last 2 frames) black. Optional: a 1-frame eye flicker on the laugh's first burst (4548). |

Carried minors from qa-s10-v1, unchanged: digital zero 95.28-97.70 (designed silence after the diya), near-silence
113.01-114.24 at S9's start (room tone or breath at about -70 dBFS would remove the dropout risk).

Checked and clean:
- No ghosting or double faces in any expression paste (difference images at 1429, 1622, 2319, 2341, 2450, 2453,
  2500, 2517, 3888, 3931); no visible feather seams; no tears anywhere (all face states at full size); nothing reads as
  possessed (F9-drain is not used; F9-terror at 3742-3772 is a wide-eyed scream on the laugh, correct).
- Expression cues: dart swaps on steps (0-1 frame), hold at the music cut (1568), flinch on the creak (1622, +1-2),
  S7a flinch on the soft knock (2571), S7c on the first slam (2695), Preact1/2/3 after the peeks, F9-terror under the
  laugh (3742), Y1-confusedR on Mummy's call (3888). The emotions read right on their cues except #14 and #16.
- Background stability: the S7 full-frame edits keep the room (door region diff at grain level on every swap); the
  blanket folds change with his arms, as drawn.
- Hands at full size (S7a/b/c/d1, Preact1, Preact2, F9-terror, F9-laugh): five fingers, thumbs plausible, the handle
  held in Preact2.
- Safe zones: no text; faces, the bag (S10c), her eye (S11 at about x 660, y 780) all inside the UI bands.

## 3. Say-see (one row per spoken line; frames)

| Frames | Words | On screen | Verdict |
|---|---|---|---|
| 623-660, 672-692 | BETA: Nani ka number... teen baje? | him reading the phone (Y8), mouths | MATCH (timing +1); no m/b closures (#1) |
| about 901-1005 | OPERATOR / MUMMY (off) | phone at ear / him | MATCH (carried) |
| 1024-1063 | BETA: Aa raha hoon! | Y7, mouths open 1026-1063, closed 1064 | MATCH |
| 1726-1763, 1777-1806 | MUMMY: Phone rakho, so jao. / Kal Diwali hai. | her in the gap, mouths-N5j: open 1727, closed in the pause 1764-1777, closed 1804 | MATCH |
| 1840-1869 | BETA: Haan Mummy. | N5g-r, mouths | MATCH in timing; m closures missing (#4) |
| 2262-2272, 2293-2301 | BETA: Hello...? Kaun? | N6b, open 2262-2272 and 2293-2301, closed between | MATCH (2256-2257 ajar on the gulp, fine) |
| 2416-2434 | BETA: Hello...? (whisper) | N6b-door, open 2416-2434 | MATCH |
| 2963-2975, 3011-3025 | BETA: Mummy...? ...Mummy... | B8b-fear + mouths: 2nd "Mummy" closed on both m (3011, 3015) | MATCH; first one starts inside the fast push (face small); mouth pops open after (#8) |
| 3543-3559 | BETA: Nani...? | F9 push, open 3545-3559, closed 3560 | MATCH (+2 at the end of a fast push) |
| 3605-3631 | BETA: Nani... (louder) | F9 close, open 3608-3609, 3613-3631, closed at the n dip and 3632 | MATCH (+3 on a quiet onset) |
| 3881-3923 | MUMMY (off): Beta, idhar aana! | Y1-confusedR | MATCH off screen (#16) |
| 3937-3995 | BETA: Haan, aata hoon Mummy. | Y1 + mouths-Y1 | MATCH in timing; middle m open (#18) |
| about 4214-4370 | NARRATOR: Aur mat bulao Nani ko... / Nani kuch kehna chahti hain. | black | MATCH (designed voice-over) |
| 4382-4530 | NANI: Beta... share karo. Comment karo... aur follow karo. | her face emerging, mouth under hair | MATCH (no lip flap needed) |
| 4548-4573 | NANI: laugh | her face, still | MATCH (#19) |

## 4. SFX on picture (S9 and S11; earlier carried from qa-s10-v1)

| Cue | Audio frame | Visual event | Offset |
|---|---|---|---|
| zip pull 1 | 3454 | M9z1 at 3454 | 0 |
| zip pull 2 | 3487 | M9a at 3487 | 0 |
| zip pull 3 | 3519 | M9z3 at 3519 | 0 |
| zip pull 4 | 3577 | no change | #11 |
| zip pull 5 | 3645 | M9c at 3645 | 0 (pop, #12) |
| flickers 1-3 | 3436, 3505, 3574 | cut + flash | 0 |
| crack / snap | 3689-3690 | hard cut close on her lifted head, 3690 | 0 to 1 frame |
| body thud | 3795 | F9b + jolt at 3795 | 0 (fixed) |
| black | 3812 | black | 0 |

## 5. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 152.50 s, 4575 frames.
- ebur128: -14.6 LUFS integrated, true peak -1.2 dBTP, LRA 18.5. Pass.
- blackdetect: 56.73-60.20 (dark S5, known), 66.50-67.77 (the new dark dip of the time-passing beat, designed),
  101.27-101.50, 108.37-109.83, 111.07-111.93 (peeks, known), 112.97-113.53 (black after the hit), 127.07-127.80
  (black after the faint), 139.97-147.70 (S11 black and the face emerging dark). All designed.
- freezedetect: 139.97-145.77 only (S11's black under the narrator, designed).
- silencedetect (-45 dB, 1 s): 8.52-10.18, 95.28-97.70, 113.01-114.24 (all carried).
- flicker_scan: 0 flash frames. dropout_scan: 15 suspects (108-111 hook flash; 2722-2769 slam shakes; 3438/3439,
  3505/3506, 3576/3577 S9 flicker dips): all designed; none is a missing panel.
- Not done here: playing end to end in QuickTime (the builder must).

## 6. qa-s10-v1 fixes: all landed

- S9 colour: saree off-white with the maroon border, hair grey, bag dusty blue (`zip.jpg`, `snap.jpg`). Fixed.
- S9 timing: zip states on their pull frames (0 frames off), snap instant on the crack, F9b on the thud onset (3795 =
  3795). Fixed.
- Time-passing beat: now a dark dip; one face at a time, never two (`beat.jpg`). Fixed.
- S10 reply mouth: real mouths-Y1, clean patch, 4 states, true closed lips in the pauses; only the middle m of
  "Mummy" is still open (#18).
- S10c-open: the bag under the bed with its zip half open and a fold of the saree showing; matches S9's unpacking.
  Fixed.

## 7. Genuinely good (keep)

- The snap: hard cut close on her lifted head on the crack's own frame, the hard cold light decaying, the laugh full
  from the first frame. The strongest moment of the reel.
- S6/S7 fear states read as rising terror on their cues (N6b-fear on the breathing, the eyes to the door on the clink,
  S7a's flinch on the soft knock, S7c on the first slam).
- Mummy's S5 lip flap and the S8 "Mummy" closures are the standard the other lines should match.
- The S9 grade: the costume and bag now match the peeks and S10c, and the room never wobbles under the flashes.
- S11: the face rising out of black just before her first word, the eye the only bright thing; loudness even across
  every join.
