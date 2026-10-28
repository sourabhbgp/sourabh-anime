# QA: opening-v2.mp4 (YouTube intro opening, 16:9)

Reviewer: independent QA agent, 2026-10-28. Render `final/render/opening-v2.mp4` (34.233 s), timeline
`render/opening-v2-work/timeline.json`, board `board-opening/cuts.json` (S1-00, S1-01a, S1-01g, S1-02c, d, l, e, f,
g, i, ib, j, jb, S1-03, S1-03b). Earshot sheet `render/opening-v2-sheet.png` read. Adapted to 16:9 YouTube: no
Instagram safe zones, no check_framing. Temporary hero voice (Chinku) not judged; no lip flap is known (minor).

## 1. Verdict

**FAIL.** Three continuity breaks (the frozen spoon is a different object at a different height after S1-01g;
OLDBOY's chair is empty through the door in S1-02ib; OLDBOY's tee is black in S1-02jb and mid grey in S1-03/03b)
and more than 3 majors. The tech is clean (no black, frozen, flash or dropout frames; -14.4 LUFS; -1.4 dBTP).

**Watchability: 6.5/10** (v1: 6). The self-freeze with no tap and no word is cleaner and more mysterious, every
frozen cut now dissolves, the hallway walk (S1-02i) finally walks, and the grey world is neutral and light. It loses
points on a spoon that changes, a 17 s silent walk where two of the walk shots still glide in one pose, and two
talking shots that stand still.

Counts: 3 critical, 7 major, 8 minor.

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 7.57 to 15.87 (S1-01g vs S1-02d, S1-02l, S1-02e) | **critical** | continuity (spoon) | S1-01g freezes a **long-handled ladle**, bowl level, **no drops**, bowl a few inches above the tiles (ankle height, not knee). S1-02d, S1-02l and S1-02e show a **short spoon with a hole in the handle**, tilted, with a **column of frozen drops**, at **knee height**. Different object, height and state. Frames: `opening-v2-work/S1-01g-last.png` (or 8.5 s), `S1-02d-first.png`, `S1-02l-first.png`. | Lock on one spoon: the hook's long steel ladle. Either (a) in S1-01g stop the ladle higher (bowl about knee height, about 2 ft above the tiles: move the freeze 0.15 to 0.2 s earlier in its fall path) and add 4 to 6 frozen kheer drops under the bowl; and (b) repaint the spoon in S1-02d, S1-02l and S1-02e as that long ladle (same tilt as S1-01g's last frame) at her knee height beside her feet. |
| 2 | 21.27 to 22.67 (S1-02ib) | **critical** | continuity (who is where) | Through the half-open bedroom door we see the desk, the lit monitor and the office chair **empty**. Next cut (S1-02jb) OLDBOY sits frozen in that chair. Frame `opening-v2-work/S1-02ib-first.png`. | Paint OLDBOY's frozen back/shoulder and headphones into the chair through the door (grey, small), or reframe so the door gap shows a wall/shelf only, not the chair. |
| 3 | 25.17 to 34.23 (S1-02jb vs S1-03, S1-03b) | **critical** | continuity (costume) | OLDBOY's tee is near-black in S1-02jb and mid grey in S1-03 and S1-03b (`S1-02jb-first.png` vs `S1-03-first.png`). Track pants appear only in S1-03. | Darken OLDBOY's tee in S1-03 and S1-03b to the S1-02jb level (luma about 40), or lighten jb's to match. One value for the tee in all three. |
| 4 | 12.07 to 15.87 (S1-02l, S1-02e; S1-02g reflection) | major | continuity (Mummy's locked pose) | (a) The pot sits on the counter beside the sink; the burners on the left are empty. In the hook it is on the lit burner, and the board says "at the stove". (b) In the S1-02g eye reflection her open hand is raised to chest/face height and she looks at it; in S1-02l/e the hand is at waist height over the pot. | (a) Move the pot onto the burner under her open hand in the S1-02l/e plate (same image, one fix). (b) Repaint the reflection to the S1-02l pose: hand low just above the pot, head bowed. |
| 5 | 15.87 to 18.27 (S1-02f) | major | hero in colour / hide face | The hero's ear, jaw and neck in the soft foreground are **grey** (mean saturation 2), with a bright white edge along the neck: he reads as part of the frozen world, and a blurred grey jaw line is visible before the reveal. A small grey blotch sits on the mustard collar. The collar also reads as a stand-up polo collar, not the ringer tee's crew neck. Crop: `/private/tmp/claude-501/qa2/f17crop.png`, frame at 17.0 s, x 0 to 800, y 0 to 700. | Re-colour the hero layer (skin to his tan, hair black) in S1-02f, thin the white neck edge, clean the collar blotch, and push the head further out of frame (only hair and shoulder) so no jaw line shows. Redraw the collar as the flat ringer crew neck. |
| 6 | 14.07 to 15.87 (S1-02e) | major | everything moves / footsteps | One stride pose for the whole shot; the legs never change while two footsteps play (14.397, 15.137). The camera pan carries him (v1 #4, still open for this shot). | Two stride poses swapped on 14.397 and 15.137 (as S1-02i does now), or keep one pose and drop to one footstep timed to the visible front foot. |
| 7 | 21.27 to 22.67 (S1-02ib) | major | SFX cause (footsteps rule) | Two footsteps (21.617, 22.217) with his feet **off screen** (framed at the hips) and the figure in one still pose. Rule: footsteps only when his feet land on screen. | Drop both steps (let the S1-02i last step tail and room tone carry), or reframe to show a foot landing. Optionally a 1 to 2 px body bob on those beats. |
| 8 | 22.67 to 25.17 (S1-02j) | major | board move / grey level | The board's reveal is "tight, then a slow zoom OUT over about 3 s to the wide". The render pushes slightly IN, then a 10-frame dissolve lays his face over OLDBOY's face (face-over-face double exposure at 25.2 to 25.5). The background is dark grey (luma 80; every other frozen cut is 101 to 160) and shows a bookshelf behind him, while S1-02jb has a bright hallway behind him in the doorway. | Do the zoom out as one continuous move: start tight on the face inside the S1-02jb plate (or a matching higher-res plate) and pull back to the jb framing, no dissolve. If a dissolve stays, keep it short (4 to 6 frames) and offset so faces do not overlap. Lift the bg to the frozen-world level and make it the hallway behind the doorway. |
| 9 | 26.97 to 34.23 (S1-03, S1-03b) | major | everything moves | Both talking shots are held drawings with only a slow push: no blink, no hand motion, and S1-03b's "small awkward wave" never waves. 7.3 s of speech on two still poses (lip flap is pending, see #18). | Add a blink in each shot, a 2-pose head-scratch rub in S1-03, and a 2 to 3 pose small wave (palm side to side, about 2 cycles) in S1-03b under "Chehra naya hai". |
| 10 | 26.97 to 30.97 (S1-03) | major | board / staging | Board: right hand scratching the back of the head. He scratches with his left hand (picture-right) and his right hand is in his pocket. In S1-03b he waves with the right hand. Not wrong anatomy, but against the locked board. | Mirror the arms in S1-03 (right hand up, left in pocket), or accept and update the board. Sourabh's call; flagging because the board is locked. |
| 11 | 9.37 to 10.57 (S1-02c) | minor | SFX on picture | The footstep at 9.637 lands while the foot is already planted from the first frame; no step-down motion. Flip-flop sole is still a thick round disc (v1 #15 open). | Open on the foot 2 to 3 frames above the tile and land it on 9.637; redraw the sole thin and foot-shaped. |
| 12 | 18.27 to 19.67 (S1-02g) | minor | no glow | The gold iris has a radiating yellow sunburst glow and a bright halo ring. The board asks for one glint. | Keep the gold colour and one specular glint; remove the radial rays. |
| 13 | 18.27 to 19.67 (S1-02g) | minor | hide face rule | An eye close-up is shown before the reveal. The board places it there, so it stands; flagging so Sourabh knows the eye is "face" before S1-02j. | None needed if he accepts the board. |
| 14 | 22.67 to 25.17 (S1-02j) | minor | acting | Head tilted, eyes sliding sideways, half smirk: at full size it leans a little smug for "a little shy, never cocky". | Level the head slightly and soften the smirk to a neutral, calm mouth. |
| 15 | 7.57 to 8.0 | minor | sound | 0.43 s of digital silence (-180 dB) after the freeze, then the bed fades up. Designed ("total silence"), but true digital zero sounds like a dropout on headphones. | Keep the hole, but at about -70 dB air instead of zero. |
| 16 | 8.0 to 34.2 | minor | sound | The frozen bed is mostly a 40 to 70 Hz tone (the sheet's band). Inaudible on phone speakers, a rumble on headphones. | High-pass the tone layer around 60 Hz and lift a little of the air layer so the bed is heard on phones. |
| 17 | 30.97 (S1-03 to S1-03b) | minor | board | Board says "same camera, slow push in". S1-03b is a new, closer plate (door and OLDBOY moved) joined by a dissolve. Reads fine, just not the board. | Accept, or crop S1-03b from the S1-03 plate. |
| 18 | 27.3 to 33.5 | minor (known) | lip flap | No lip flap on his two lines (temp voice). | Add with the final voice. |

## 3. Say-see table

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.0 to 2.7 | MUMMY: Beta! Aaj kheer banaun ya gajar ka... | Mummy small at the stove, wide (approved hook) | MATCH |
| 2.7 to 4.95 | OLDBOY (off): Kya hai yaar Mummy! Subah se dimaag kha rahi ho! | Her face drops, then the spoon close-ups | MATCH (approved hook, off-screen voice) |
| 27.3 to 30.2 | SOURABH: Haan... yeh main hi hoon. | S1-03, he is on screen, shy head scratch | MATCH (no lip flap, known) |
| 31.3 to 33.5 | SOURABH: Chehra naya hai, banda wahi. | S1-03b, he looks at us, hand raised | MATCH (hand never waves, #9) |

## 4. SFX table

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| Fall whoosh rising | 6.8 to 7.57 | Ladle drifts down in the floor shot | on |
| Whoosh dead stop + silence | 7.567 | Ladle stops by itself, colour drains over about 0.8 s | 0 frames; no tap, no word (rule met) |
| Frozen bed fades up | 8.0 to 9.0 | Grey world | designed |
| Footstep | 9.637 | Foot already planted | no landing motion (#11) |
| Footsteps x2 | 14.397, 15.137 | One stride pose, no change | no visible step (#6) |
| Shimmer | about 18.3 to 19.6 (high band on sheet) | Gold eye glint | on |
| Footsteps x3 | 19.967, 20.497, 21.027 | Stride poses alternate, feet on screen | on |
| Footsteps x2 | 21.617, 22.217 | Feet off screen, still pose | no cause (#7) |

## 5. Scripted results

- ffprobe: H.264 1920x1080, 30 fps, 1027 frames; AAC 48 kHz stereo; 34.233 s = timeline sum. OK.
- blackdetect (d 0.2, pix_th 0.10): none. freezedetect (n 0.003, d 1.0): none. Every cut has camera motion.
- flicker_scan: 1027 frames, 0 flash frames. dropout_scan: 1027 frames, 0 suspects.
- ebur128: -14.4 LUFS integrated, -1.4 dBTP true peak, LRA 23.9 LU (the long quiet frozen walk; designed).
- silencedetect (-45 dB, 0.5 s): 4.99 to 6.89 (inside the approved hook-v5, same in its source) and 7.57 to 8.42
  (the designed freeze hole; #15).
- Frozen-world grey (wall patches, R=G=B within 2): S1-01g 160, S1-02c 101, S1-02d 124, S1-02l 152, S1-02e 102,
  S1-02f 141, S1-02i 131, S1-02ib 130, **S1-02j 80**, S1-02jb 131, S1-03 158, S1-03b 135. Neutral everywhere;
  only S1-02j is out of the light range (#8).
- Cuts: one hard cut (hook to S1-01g at 6.833, part 1's own); every frozen cut a 7-frame dissolve, 10 into S1-02jb.

## 6. Compared with v1 (`qa-opening-v1.md`)

Better:
- The tap and "Pause." are gone: the ladle freezes by itself and the swell cuts dead (v1 #2 and #3 no longer apply).
- Every frozen cut dissolves (v1 #16 closed).
- Hero face hidden through the whole walk: S1-02d, S1-02l and S1-02ib frame the head out (v1 #2 closed), except the
  grey jaw edge in S1-02f (#5).
- The hallway walk S1-02i has real alternating stride poses with steps on the landings (v1 #4 half closed).
- Eye colours right: gold picture-left, brown picture-right in S1-02j and S1-03b (v1 #7 closed).
- Reflection and frozen world graded grey, light and neutral (v1 #8 closed); spoon close-up saturation now inside the
  approved hook (v1 #9).
- No bared-teeth mouths; the long single S1-03 panel is split into two shots (v1 #5, #6 reworked).
- The S1-02d no-cause footstep is gone (v1 #13 closed).

Still open:
- The frozen spoon is still not one object in one place (v1 #1, now #1).
- S1-02e still glides in one pose (v1 #4, now #6); S1-02ib adds the same problem with feet off screen (#7).
- The flip-flop disc sole (v1 #15, now #11); S1-02c step lands on a planted foot.
- Talking shots still stand still apart from the push (v1 #6, now #9).
- Glow edges: gold-eye sunburst (#12) and the white neck edge in S1-02f (#5) (v1 #14).

## 7. What is genuinely good (keep it)

- The hook into the floor shot and the self-freeze: whoosh dead, half a second of nothing, colour draining. The best
  beat in the piece.
- The hero alone in colour (navy and mustard) against a light neutral grey world reads instantly in S1-02d and
  S1-02l.
- Mummy's frozen face in S1-02f: deep sadness in brows and mouth, no tears.
- S1-02i: low hallway walk with real steps; the door ahead pulls you forward.
- The reveal plate itself (S1-02j) is a strong, likeable face, and S1-02jb's foreground OLDBOY mid-shout with the
  new Sourabh small in the door is a great funny reveal.
- S1-03b's wave hand is correct at full size: five fingers, palm out, thumb toward his face.
- Loudness, peaks and the steady bed (no loops heard).
