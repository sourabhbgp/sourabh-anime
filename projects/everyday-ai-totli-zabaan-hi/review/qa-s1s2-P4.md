# QA: render/s1s2-polish-P4.mp4 (Scenes 1 and 2, 42.1 s)

Reviewer: independent QA (reel-qa skill), 2026-11-08. Build read: `build/s1redo/make_s1p.py`.
Frames: scratchpad `qa-p4/` (all 1263 frames at 540 px, face strips at full size).

## 1. Verdict: FAIL

Why: 1 continuity break (the call button changes hands twice), 1 continuity break (the blister strip is missing in
the knock shot), and 6 majors (head and face doubling in crossfades, open mouths on silent faces, a camera
reversal). The technical side is clean.

Counts: blocker 2, major 6, minor 8.

## 2. Issues (ranked by severity)

| # | Time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 18.97-21.97, then 24.97 | BLOCKER | continuity, story order | In `09W-down` (18.97) the son already holds the call button out to her. By `09W-friend` (20.45) it is in her hand. In `08a` (21.97-24.97) both her hands are empty at her chest. Then in `10c` (24.97) he presses it into her palm again, with the "button" foley at 25.28. So the handover happens twice, and the first time comes before "Haan bhai", which breaks the script order. Frames f0575, f0641, f0666, f0756. | Take the button out of all of shot 7. Use a `09W` set where his right hand hangs empty or holds only the phone, and her left hand rests on the bed with no button (redraw `09W-down`, `09W-mid`, `09W8` and `09W-friend` without the device, or paint it out). The button should first appear in `10c`. |
| 2 | 13.57-15.60 | BLOCKER | continuity, prop | In `07g1`, `07g4` and `07g8` the tray has no blister strip. It is on the tray in `04*` (3.27-6.70) and back again in `09W`, `12p` and `05bF`. Frames f0410 and f0450, compared with f0150 and f1000. | Redraw `07g1`, `07g4` and `07g8` (or paste the strip from `K-04p1`) with the white blister strip between the glass and the pill box, in the same place as in `04p1`. |
| 3 | 20.45-20.62 | major | smoothness, crossfade | `09W8` to `09W-friend` is a 5-frame blend over a head turn plus an arm lift. Two heads, two right arms and a ghost earbud hand show in f0615 to f0617. | Add an in-between drawing: "head half turned toward the door, right hand halfway up from the phone toward the ear, fingers loose". Then use `09W8` -> in-between (3 frames) -> `09W-friend` (3 frames). Or cut hard (nf=0) on the earbud tap. |
| 4 | 31.60-31.87 | major | smoothness, crossfade | `11c` to `11d` is an 8-frame blend, so the son fades out of the doorway like a ghost (f0950 to f0956). | Do not dissolve a person away. Add an in-between: "son one step past the door frame, only his back shoulder and backpack visible, hand still on the door edge". Then hard-cut to `11d` on the door creak. Or hold `11c` and hard-cut to `11d` at 31.60 (nf=0). |
| 5 | 38.10-38.37 and 40.60-41.00 | major | smoothness, face over face | The `04aF` -> `02aL-close` dissolve (8 frames) and the `02aM-close` -> `05bF` dissolve (12 frames) put two faces of her at different sizes on top of each other: a double head in f1146-f1150 and f1222-f1228. | 38.10: hard cut or at most 2 frames (XF_SHOT[14]=2). 40.60: keep it soft but dip through: fade `02aM` to about 60 % dark over 8 frames, then rise into `05bF`. Or XF_SHOT[15]=3. |
| 6 | 9.40-9.53 and 21.97-22.17 | major | smoothness, face over face | The 4-frame dissolve `05b` -> `06Rb` puts two different mother faces over each other (f0284 to f0285). The 6-frame dissolve `09W` -> `08a` lays the son's ghost over her face (f0661 to f0663). | XF_SHOT[3]=0 (clean hard cut on "Ab kya chahiye"). XF_SHOT[8]=2. |
| 7 | 2.55-3.27 and 8.60-9.40 | major | lip sync | Open mouths on silent faces. After each TALK window ends, `mouth()` returns the base drawing, and that drawing is the open mouth. Son: speech ends 2.43, mouth wide open until the cut at 3.27 (f0078 to f0098). Mother: speech ends 8.53, mouth open until 9.40 (f0262 to f0282). The `09W-friend` mouth also reopens inside the 21.97 dissolve (f0660 to f0661). | In `mouth()`: outside a TALK window, return `{base}__closed` whenever that file exists. Extend the TALK windows to the shot ends (03t6 to 3.27, 05b to 9.40, 09W-friend to 22.20), so the envelope drives "closed". |
| 8 | 7.62-7.81 | major | lip sync, pose pop, say-see | `05p5` is a different full drawing, swapped in for 6 frames. At zoom 1.55 with cx .32 the patting hand (at x about 0.75 of the drawing) is off frame, so the viewer gets no pat. They get a 0.2 s face pop with a different mouth (not from the mouth sheet), during her silent gap, while the pat foley sounds at 7.82. | Drop the `05p5` states (keep `05b` throughout). Or show the pat: re-frame shot 2 to zoom 1.30 with centre (.45,.48) -> (.43,.47) so the hand is in frame, and give `05p5` lip-flap variants. |
| 9 | 2.00-2.07 | minor (close to major) | camera stutter | Shot 0 pushes with centre (.5,.55) at zoom 1.00. The crop is clamped until about 2.03 s, then the vertical drift reverses (+1.36 to -0.76 px/f), which reads as a camera bump. | Shot 0: c0 = (.5,.5). At zoom 1.0 any centre other than .5 is clamped. |
| 10 | 3.27, 13.57, 16.97 | minor | cut | The 2-frame dissolves leave one ghost frame each (f0099, f0408, f0510). | Make them clean hard cuts (XF_SHOT 1, 4, 6 = 0), or at least 6 frames. |
| 11 | 4.90-5.07 | minor | smoothness | `04b` -> `04p1` is a 5-frame blend over a hand moving about 60 px. A faint double hand shows in f0148 to f0150. | nf for 04p1 = 2, or add an in-between "hand lifted halfway from the plate to the bed". |
| 12 | 15.40-15.53 | minor | smoothness | `07g4` -> `07g8`: the tilted pill box fades away instead of falling (f0463 to f0464). | Shorten to nf=1, so the box leaves on a cut and the hit lands on the 15.60 cut to the floor. |
| 13 | 28.25-28.95 | minor | smoothness | Finger slide `10r3` -> `10r6` -> `10r8`: a double finger in f0849, and the hand curls as a ghost in f0866. | nf 3 for 10r6 and 10r8. |
| 14 | 24.97-25.30 | minor | SFX, say-see | The "presses button" foley at 25.28 plays over a static `10c`, where the press is already done. | Once fix 1 is in, open `10c` 0.3 s earlier on a drawing of his hand pushing the button into her open palm, or move the foley to 24.97. |
| 15 | 20.62-21.77 | minor | lip sync | "Haan bhai, aa raha hoon": the mouth stays in "open" or "slight" for about 1.1 s, with no close on the b, h or m. | Lower the "closed" threshold for 09W-friend (e < -30) or force closed on 2 frames at local envelope dips (about 20.95 and 21.35). |
| 16 | 9.40-13.57 | minor | framing, life | `06Rb` is one drawing held for 4.2 s under his whole rant. Her face is about 26 % of the frame width (below the 40-50 % target). | Push to zoom 1.55 -> 1.65 with centre (.35,.45), and add one second drawing (a blink, or her hand sinking a little) at about 11.5. |
| 17 | 29.90 | minor | continuity | Her hand is a closed fist around the button in `10r8`, and open with the button lying on the palm in `11c`. | Accept it (a new angle, time has passed), or use an `11c` with the fingers closed. |

## 3. Say-see table

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.15-2.44 | BETA: Khana kyun nahi kha rahi ho aap? Dawai bhi khaani hai! | Son on the phone, lip flap 0.15-2.55 | MATCH. The mouth stays open after 2.43 (issue 7). |
| 5.55-6.16 | MUMMY: Be.. be.. | Tray insert, her hand pats the bed | MATCH (off screen) |
| 6.74-8.55 | MUMMY: bai.. bai.. | Her face (`05b`), lip flap | MATCH. Open mouth 8.6-9.4 (issue 7), face pop at 7.62 (issue 8). |
| 9.40-13.37 | BETA: Ab kya chahiye aapko? Kya be-be... Kuch samajh nahi aa raha! | Her open palm, his hair and phone at the edge | MATCH (listener), but long and static (issue 16) |
| 20.60-21.81 | BETA: Haan bhai, aa raha hoon! | Son touching his earbud, lip flap | MATCH. Few shapes (issue 15). |
| 22.03-23.12 | BETA: Yahan toh roz ka yahi hai. | Her ashamed face, eyes down, mouth closed | MATCH |
| 25.46-27.96 | BETA: Kuch chahiye toh ye button dabao. Nurse didi aa jayengi. | Hands, button in her palm | MATCH (but the button was already handed over at 19-20.5, issue 1) |

## SFX table

| Cue | Audio | Visual event | Offset |
|---|---|---|---|
| plate push | 4.41 | `04b` 4.25 | +0.16 (ok). The plate itself does not visibly slide. |
| pat 1 | 6.02 | `04p1` back down at 6.11 | -0.09 ok |
| pat 2 | 7.82 | `05p5` -> `05b` 7.81, hand off frame | no visible cause (issue 8) |
| box knock | 15.03 | `07g4` 15.03 | 0 |
| floor hit | 15.58 | cut to `07Fa` 15.60 | 0 |
| button press | 25.28 | static `10c` | issue 14 |
| empty-bed pats | 33.36 / 33.98 / 34.64 | `12p1` 33.33 / 33.93 / 34.63 | 0 to +0.05 |
| extra soft bump | 35.04 | cut to `13a` (no pat) | check whether it is a 4th pat. If so, move it before 35.0. |
| give up exhale | about 39.44 to 39.9 | eyes close `02aM` 39.67 | ok |

## Scripted results

- ffprobe: h264 1080x1920 30 fps, AAC 48 kHz stereo, 42.10 s. PASS.
- blackdetect (d=0.1): none (the designed 0.8 s fade-out at the end). freezedetect (1.5 s): none. PASS.
- flicker_scan: 0 flash frames. dropout_scan: 0 suspects. PASS.
- Loudness: -14.3 LUFS integrated, true peak -2.4 dBTP, LRA 17.2. PASS. silencedetect -45 dB: none.
- Clicks: the largest sample jumps are all inside the designed floor hit (15.6-15.9). Splices at 38.1 and 40.6 are
  equal-power and clean. PASS.
- Frame-difference scan: every spike is a planned cut, a planned blend or the end fade. No stray pops.
- No text or overlays, so the safe-zone check does not apply. No em-dashes, nothing private on screen.

## 4. What is good (keep it)

- The pill box is on the tray in every shot before 15.03 and on the floor after it (`07Fa`, `09P`, `12p`, `13a`,
  `04aF`). The knock and floor hit are frame-accurate.
- The son's hair is black and wavy in every shot, the earbud is present, and her blue floral top and grey streak match
  throughout. No tears anywhere. The son reads careless, never angry.
- Her right arm stays curled at her chest in every shot. Only the left hand acts.
- The empty-bed pats are synced to the frame. The `02aL` -> `02aM` give-up close-up (about 50 % face) is the
  strongest beat and the right size.
- The lip flap uses one mouth source per shot, and the eyes-up `05b` face reads well on a phone.
