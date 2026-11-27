# Technical QA: ep 01 "Ghar Ka Naya Boss", step 2 v1 (2026-11-27)

Render: `step2/out/step2-v1.mp4` (step 1 v4 cuts, timing and camera + drawn motion from `step2/shots/<id>/`, glint
overlay on 03). Reviewer did not build it. Evidence: `reviews/qa-tech-step2-v1/` (`t<seconds>.jpg` = full frames,
`strip-*.jpg` = frame-by-frame strips, `drawings-*.jpg` = source drawings at full size).

Method: all 1378 frames extracted; every cut stepped 6 before to 12 after; every unique drawing diffed against its
neighbour in `seq.json` (to find what moves outside the intended part); every swap that changes a pose, face or
mouth stepped frame by frame in the render; every talking shot's mouth state compared frame by frame with the voice
stem (`audio/stems/A2/voice.wav`, identical to A3 for the first 40 s, correlation 0.99999); every SFX onset measured on
`audio/stems/A2/sfx.wav`; the build's frame selection (`from <= t + 1e-6`) re-run on every seq.

## 1. Verdict: FAIL

0 critical, 7 major, 11 minor. No MISMATCH in say-see. Format, black, freeze, flicker, loudness and silence are clean.
Lip sync timing is good on every talking shot (mouths open on the words, closed in every pause, never move on the other
person's line). The fail comes from: a timing bug in how seq times are read (29 drawings play for one frame), the
slide landing early on its sound, one wrong mouth style at the start of 11, two drawings that redraw far more than the
moving part (12 snort, 17 "o" mouth), two head tilts done as one hard swap, and the 03 kick feet.

## 2. Issues (by time)

| # | Time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | whole reel (29 swaps) | **major** | timing / build | 29 drawings are on screen for **one frame**, not the "at least 2 frames" the brief asks. Cause: seq times are rounded to 2 decimals (1.07 for frame 32 = 1.0667) and `build.py` shows an entry only when `from <= t + 1e-6`, so every ".x7" entry starts one frame late while the next ".x3" entry starts on time. Examples: 01 hand-up 1.10 and 1.30, the 01 blink's closed eyes 1.50, 03 feet-up 6.10, 05 slide pose s04 7.60, 05 blink 8.60, 16 Mummy in-between p23 28.50, mouths in 03, 08, 11, 16b, 17, 18 (full list in section 6). On mouths it reads as twitching; the 01 blink closes for one frame. | In `step2/build.py` `render()`: select with `e["from"] <= t + 0.5 / FPS` (nearest frame), or write `from` as exact `frame / 30` in every seq. Rebuild; re-run the check in section 6 (expect 0 one-frame holds). |
| 2 | 5.87-6.17 | **major** | anatomy | 03 kick drawing `03_feet-up_head-chin-closed.png`: both feet become lumpy blobs with the toes drawn on the soles (left big toe sits mid-sole). They are the largest thing in the low-angle frame, 2 x 3 frames (`drawings-03-feet.jpg`, `t5.90.jpg`). | Redraw the kick as feet tipped up at the ankle, toes still on top and pointing up/out (heels down toward camera), in-place on the chin-up plate; or drop the kick (the chin lift already carries "boss"). |
| 3 | 7.43-7.97 | **major** | sfx sync | 05 slide lands early. The squat landing (s08) is on screen at 7.63, but the chair-slide sound starts 7.88 and peaks 7.90 (measured; `timing-A3.json` says 7.75, which the builder used). The scrape plays while he is already rising (s11 7.90) and standing (8.00). Picture leads its key sound by 0.25 to 0.27 s (`strip-05-slide.jpg`, `t7.63.jpg`). | Shift the slide 0.27 s later: s03 7.70, s04 7.80, s08 (landing) 7.90, s10 8.03, s11 8.17, plate 05 8.27, bounce 8.47, blink 8.60. Shot ends 8.70, so it fits. |
| 4 | 9.30 and 36.70 | **major** | pose pop | Head tilts done as one hard swap of a fully redrawn head. 06 (9.30): the foreground boy's whole back of head jumps about 60 px left, rotates and changes its hair silhouette in one frame (`strip-06-tilt.jpg`, `t9.27.jpg` > `t9.30.jpg`). 17 (36.70): Mummy's head jumps up and tilts, hair redrawn, in one frame (`strip-17-tilt.jpg`, `t36.67.jpg` > `t36.70.jpg`). Both read as a jump, not a tilt. | One in-between (half tilt, same hair) held 2 frames before the end pose; or put the swap inside a blink of the same character. For 06, an alternative is to cut the tilt (the beat reads without it). |
| 5 | 17.80-18.47 | **major** | lip sync / mouth style | 11 opens on the board plate's own mouth: open, with a dark smudge and a pink blob under the lip (`11_mouth-closed_palm-back.png` = plate, `strip-11-mouth.jpg`, `t17.80.jpg`). It is open in silence for 6 frames (17.80-18.00, voice starts 18.00), and from 18.47 the shot switches to the clean sheet mouths: two mouth styles in one shot. | Paste the sheet's closed and slight mouths into the three palm-back drawings (same patches as `11_mouth-closed.png` / `11_mouth-slight.png`). |
| 6 | 21.20-21.47 | **major** | part-warp | 12 snort drawing `12_face-snort.png` redraws her whole torso, not only the face: dress print, dupatta pattern, neckline and pendant all change (484k px differ against the base). In and out, it reads as the clothes boiling for 8 frames (`strip-12-snort.jpg`, `t21.17.jpg` > `t21.20.jpg`, `t21.43.jpg` > `t21.47.jpg`). Breaks "head locked, features only". | Rebuild the snort from `12_face-press.png` with a feathered face-only patch (cheeks fuller, eyes squeezed); if a shoulder lift is wanted, move the shoulders as one rigid piece with the print unchanged, or drop it. |
| 7 | 36.10-36.57, 37.10-37.23 | **major** | expression / mouth set | 17 Mummy's "o" mouth patches (`m-o` in d04, `t-o` in d09) also change her eyes, brows and blush: wide round eyes and raised brows, a surprised or startled face. On "boss... to... ho" it alternates 3 times with the smiling d05, so the expression flickers between playful and shocked (`drawings-17-faces.jpg` d04 vs d05, `t36.53.jpg` vs `t36.60.jpg`). The line is "playful, warm". | Redraw the two "o" mouths as mouth-only patches on d01's face (eyes and brows of d01 / of the tilted d08). |
| 8 | 15.43 | minor | sfx | 09 phone touches the table at 15.43 (hand-c), the set-down hit peaks 15.54: 3 frames early. | `09_hand-c` from 15.50. |
| 9 | 14.90-17.80 | minor | background | 09: the table's front edge and light stripes are redrawn slightly in each hand drawing (1-2k px change per swap), a faint shimmer on the edge. Plate, biscuits and phone (after it is down) hold. | Paste the arm patches with a mask that stops above the table edge (y > 1250 board px from the plate). |
| 10 | 1.07-1.33 | minor | hair | 01 pat: the hair top changes silhouette between base, hand-up and hand-lift (builder notes it). With fix #1 it lasts 4 frames. | Accept, or keep the base hair outside the hand's own footprint. |
| 11 | 22.53-23.43 | minor | drawing | 13 shadow: the lean drawings have a soft, blurry hair edge where the plate shadow is crisp; the lean is basically one step (d03 and d04 nearly the same). | Match the edge sharpness to the plate; acceptable at phone size. |
| 12 | 26.50-27.57 | minor | lip sync | 15 "Mummy...": one open mouth held 1.07 s on the long call (from behind). | Accept (seen from behind), or one open/half-open change mid-word. |
| 13 | 28.30-28.73 | minor | continuity / pose | 16: in the arrival poses p1 and p2 her hair claw clip is missing (it appears from p23); dress print jumps between poses (builder notes it). His peek at 28.73 is one hard swap (head and shoulder shift). | Add the clip to p1 and p2; one half-peek in-between. |
| 14 | 31.57-33.70 | minor | expression | 16b "ee" mouth (d05, d10) is a wide open whine shape, big for "quietly, a little scared". | Use a narrower ee (half the opening) or the slight mouth on those vowels. |
| 15 | 38.73-39.00 | minor | gesture | 18: the in-between `k-mid` shows an open palm raised beside the head, fingers spread: it reads as a little wave, not a hand going to scratch his head (`t38.73.jpg`, `strip-18-open.jpg`). | Fingers half curled, hand already touching the side of the head. |
| 16 | 43.33 | minor | pose pop | 19: his hand appears already a quarter into frame (no entering drawing), so it pops in. | One drawing with only fingers and part of the palm at the bottom-left edge, 43.20-43.33. |
| 17 | 24.20-25.63 | minor | drawing | 14: the planted right foot's toes are redrawn slightly at each swap; b-heel has a blotchy shin (builder notes it). | Accept or paste the right leg from the plate in every drawing. |
| 18 | gate | minor | tooling | `check_framing.py` prints "ok (all <= 1.1)" but does not read `step1/build.py`: shot 18 runs at 1.14-1.20 (approved in step 1, so not failed here). False pass, as in step 1 v2. | Make the gate read the MOVE table. |

Not failed (checked at full size): finger counts are right in 01 (Papa), 08 (finger, every wag), 09 (all 8 arm drawings;
one bangle in each), 11 (stop palm and palm-back), 18 (k-mid five fingers), 19 (all 7 drawings, both hands);
the gold eye stays on his right eye in 01, 03, 05, 08, 11, 16, 16b, 17, 18; the phone and biscuits keep their place in 09
after the set-down; biscuits are flat dotted crackers in 09 and 11; patch boxes on the night faces (16b, 17, 18) leave no
visible edge (mean step on the box border under 2.2 levels).

## 3. Say-see (voice measured on the stem; mouth state per frame)

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 0.14-1.80 | Beta, ghar ka dhyan rakhna. | 01 Papa's hand pats on "dhyan" (1.07-1.33), boy blinks 1.40-1.60 | MATCH (pat 0.14 s before "dhyan" 1.21) |
| 2.75-5.81 | Mummy, aaj se is ghar ka boss main hoon! | 03 lip sync, chin lifts on "boss" (4.87, word 4.84) | MATCH; mouth opens 2.73, closes 3.27 / 5.80 |
| 10.35-14.45 | Mummy, zyada phone nahi dekhna. Aankhein kharab ho jayengi. | 08 finger rises on "Mummy" (10.37-10.50), wags on "zyada" (11.23, 11.50) and "nahi" (11.97, 12.23), her smile from 14.10 | MATCH |
| 18.00-20.05 | Pehle khana, phir biscuit! | 11 palm snaps out on "khana" (18.47, word 18.47), her fingers pull back on "biscuit" (19.60, word 19.54) | MATCH, except the plate mouth 17.80-18.47 (#5) |
| 26.55-27.59 | Mummy... | 15 lean out 26.43, small mouth open 26.50-27.57 | MATCH |
| 28.94-30.26 | Kya hua boss? | 16 her lip sync 28.90-30.23, "o" on "boss" 29.57 | MATCH |
| 30.82-33.83 | Bathroom jaana hai... saath chalo na. | 16b lip sync 30.83-33.80, blink 32.43 in the pause, brows up for "saath chalo na" | MATCH |
| 34.56-37.52 | Lekin is ghar ke boss toh aap ho na? | 17 her lip sync 34.57-37.50, his eyes drop on "boss" (36.10, word 36.12), tilt on "aap" (36.70, word 36.74) | MATCH (face flicker #7, tilt pop #4) |
| 39.81-42.17 | Raat mein aap boss ho. | 18 his lip sync 39.77-42.13, her smile grows after "ho" (42.23) | MATCH |

No mouth moves on the other person's line (16, 16b, 17, 18 all checked). Visual change at least every 2 to 3.5 s now
in every shot; the longest still stretches are 18 39.0-39.77 (silent, plate held, 0.8 s) and 19 44.47-45.95 (into the
fade), both fine.

## 4. SFX (onsets measured on `audio/stems/A2/sfx.wav`)

| Cue | json | Measured (peak) | Picture event | Offset / verdict |
|---|---|---|---|---|
| glint | 2.38 | 2.38 | cut 2.40; glint sweep visible on the lenses 2.47-2.70, clipped to the lenses | OK |
| chair slide | 7.75 | 7.88 (7.90) | landing 7.63, rising 7.90 | picture 0.27 s early (#3) |
| phone set down | 15.45 | 15.45 (15.54) | hand flat on the phone, phone on the table 15.43 | 0.11 s early, minor (#8) |
| rim tick | 16.85 | 16.85 | fingertip on the rim 16.83 (hand-g) | OK |
| cloth: step | 24.40 | 24.42 (24.66-24.72) | foot lifts 24.37, hovers over the threshold 24.53 | OK |
| cloth: retreat | 25.35 | 25.35 (25.41) | foot back down 25.37 | OK |
| cloth: Mummy | 28.28 | 28.45 | she slides in 28.30-28.57 | OK |

Music and beds are unchanged from step 1 v4 (same `A3-bholu.wav`).

## 5. Scripted results

| Check | Result |
|---|---|
| ffprobe | 1080x1920, 30 fps, H.264 yuv420p, AAC 48 kHz stereo; 45.933 s (1378 frames) for 45.95 s: inside 0.1 s. Pass |
| blackdetect d=0.2 | only 45.70-45.90, the designed end fade. Pass |
| freezedetect n=0.003 d=1.5 | none. Pass |
| flicker_scan | 1378 frames, 0 flash frames. Pass |
| dropout_scan | 12 suspects (58, 59, 64, 65, 177-183, 258): all are designed swaps (02 leg swing, 03 kicks, 05 blink) that the scanner sees as flashes because several are 1 frame long (#1). No missing panel or overlay |
| ebur128 | -14.1 LUFS integrated, true peak -1.8 dBTP, LRA 10.3. Pass |
| silencedetect -45 dB 1 s | none. Pass |
| check_framing.py | "ok": false pass (#18) |
| Every cut, 6 before to 12 after | all hard cuts single-frame and clean; 18 > 19 is the approved 3-frame dissolve (a faint ghost of her hand over the boy for 2 frames, as in step 1). Every shot's first drawing starts on its cut |
| QuickTime play-through | single encode, not a join; all 1378 frames decode in order |

## 6. One-frame holds (from the build's own selection rule)

01 1.10 hand-up, 1.30 hand-up, 1.50 eyes-closed; 03 3.90, 4.50, 4.90, 6.10 (feet-up); 04 6.50 face-half; 05 7.60 s04,
8.60 blink; 08 10.40, 12.00, 12.40, 13.00, 13.20, 14.40; 11 18.10, 18.50, 18.70, 19.90; 13 23.40 d02; 16 28.50 d03
(arrival in-between), 29.60 d08; 16b 31.60, 33.00, 33.20; 17 34.60, 35.00; 18 39.80. Total 29.

## 7. Good: keep it

- Lip sync is right on every talking shot: opens on the first syllable within a frame of the voice, closes in every
  pause, holds the closed mouth in every silence, and never moves under the other character's line.
- One mouth set per shot everywhere except the 11 opening (#5); the 03, 08, 16, 16b and 18 sets match their faces.
- The 09 hand travel (phone held, lowered, laid flat, hand lifts, travels, fingertip on the rim on the tick) is clean,
  and the plate, biscuits, glass and phone hold still behind it.
- 19's grip reads at phone size: five fingers on every hand, the small fist closing round her finger, her fingers
  closing back after it.
- 14's foot (lift on the first rustle, hover, back on the second) and 16's arrival land on their sounds.
- The 04 brow lift inside the blink, the 08 finger wags on "zyada" and "nahi", the 11 palm snap on "khana" and her
  fingers retreating on "biscuit" all land on their words.
- The glint is clipped to the lenses and sweeps left to right on its SFX.
- Rooms stay pixel-still behind the in-place edits in 01, 03, 04, 08, 11, 16b, 17, 18, 19.
