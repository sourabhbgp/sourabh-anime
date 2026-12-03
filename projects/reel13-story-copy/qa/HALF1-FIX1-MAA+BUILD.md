# First half fix round 1: Part MAA+BUILD (worker, 2026-12-02)

Renders: Scene 1 `s1anim/out/s1-step2-v6.mp4` (fan fix only), Scene 2 `s2anim/out/s2-step2-v4.mp4`, Scene 3
`s3anim/out/s3-step2-v2.mp4` (after BOY-FIX-DONE), first half `media/half1/HALF1-v2.mp4`. Audio `HALF1-mix.wav` and
all timing unchanged. Nothing waits for images: every drawing below is in the renders.

## Sourabh's notes during the round
| Note | Done | How |
|---|---|---|
| S3-06: she must cup his cheek with her LEFT hand (far arm), not the near right arm crossing over | yes | New plate `s3anim/fix1/lefthand/plate-new.png` (in-place arms-only edit of the gold-eye S3-06a: left hand cups his right cheek, palm on the cheek, fingers toward his ear, thumb under the cheekbone; right arm down holding the pallu, burn mark on the right wrist; bangles both wrists). New 1 s searching reach, all LEFT hand, as in-place edits of that plate: L1 low at her side 19.05, L2 rising palm up 19.25 (bangles 19.30), L3 searching near the jaw, not touching 19.45, L4 fingertips find the jaw 19.75, L5 palm settling 19.877, cupped 20.01; a left-thumb stroke 20.65-20.917; her "Thank you, beta" mouths and his eye close laid over every state on the same timings. Built by `s3anim/fix1/lefthand/build06.py` (arm-corridor diff mattes; his lower face under her hand comes from one hand-free drawing for L1-L3, tone matched on his own skin, so his jaw never jumps and no ghost of the old hand stays; for L4, L5 and the thumb the drawing's own lower face). BOY's `gold06.py` run last (gold iris). Old drawings in `fix1/lefthand/orig06/`. |
| The fan "has a gap, a little off" (classroom, Scenes 1 and 2) | yes | Every turning fan checked frame by frame at full size and phone size (S1 02 04 05 07, S2 02 03 05 06). `motionfx.py`: blade roots rebuilt from the solid blade so no housing or bracket piece rides round and the blade always meets the hub; housing auto-mask (bounded, with fallback); bracket remnants filled; fan box enlarged (long blades were clipped at its edge); 6 shutter samples. The worst case was S1-05: the fallback hub mask hung below the disc and kept the plate's old front-blade root (a still dark wedge) and ceiling over the blade roots (the gap); fixed with the new `root=0.3` and `cut_hub` options there. Re-rendered Scene 1 v6 and Scene 2 v4. |

## Brief items (QA HALF1-V1-VISUAL and -TECH)
| Item | Done | How |
|---|---|---|
| TECH #3 / VISUAL #12 Maa's "Le beta, tera tiffin" mouth (S3-02) | yes | Re-charted from the stem: new big open `02-AA` on the stressed vowels, smile/aa/slight between (`shots/02/seq.json`, `fix1/bigmouth.py`). |
| VISUAL #13 glossy open mouths in S3-03 | yes | Matte pass on every open-mouth drawing: lip colour taken from the closed plate lips, white gloss removed, teeth kept (`fix1/matte03.py`, originals `fix1/orig03/`). |
| TECH #4 S3-03 late flaps | yes | Opens moved 1-3 frames earlier at 11.08, 11.25, 12.78. |
| VISUAL #5 the touch is rushed | yes | See the LEFT-hand rebuild above: about 1 s of reach that searches, touches, settles. |
| VISUAL #6 frozen blade S2-05 | yes | Cut polygon for the light front blade the mask missed; 12-frame average clean. |
| VISUAL #18 still fans in S2-04 | yes (near fan) | `s2anim/fix1/fan04.py`: the drawn right blade cut out and turned three times on an affine fit of the fan's plane, same speed and shutter as the other fans; ceiling under the drawn blades from the Codex blade-free edit `fix1/fanspin-a.png`; housing on top. Approximate perspective (the fan is very close), hidden by the blur. The far small fan stays still (too small to read). |
| TECH #1 white flash holds, then hard cut | yes | Flash to 232 (not 255), 2 frames held, and Scene 3 fades in from it over 6 frames. |
| TECH #2 / VISUAL #9 the S3-01 door jumps, the boy pops | yes | Five drawings of one swing (crack, q1, half, h1, h2, open) 2.233-2.933, the boy revealed by the door; door crops patched in place (`fix1/door01.py`). |
| Leftover: S3-01 latch bar becomes a handle when open | yes | Latch bar redrawn on the open drawings. |
| TECH #11 / VISUAL #8 S3-07 door does not move, jumps | yes | The door leaf swings closed 22.7-24.2 with an eased edge (one key leaf drawing, compressed), in front of the rain and steam (`door07` in `s3anim/build.py`). |
| Leftover: S3-07 wood texture changes | yes | One key leaf for the whole swing, so the texture never changes. |
| Leftover: S3-04 cheek jump 04a to 04b | yes (Part BOY) | BOY drew the forced smile on 04a; 04b is no longer used. |
| TECH #8 her hands release in two jumps (S3-05) | yes | One in-between of her palms sliding out from under the bundle (`05-slide` 17.5, `fix1/hands05/slide.py`). Also fixed: a hard horizontal seam across her elbow in mid12, grip2, drop (the old hands zone ended at y 1430), elbow band re-pasted from each drawing's own source (`fix1/hands05/elbow.py`, originals `orig-elbow/`). |
| TECH #10 cloth cue with nothing moving | yes | The grip (his hands close on the knot) is at 17.317, on the cloth cue at 17.30. |
| VISUAL #10 bully mouth (S2-02) | yes | "teri" opens; thin slits in "phir koyla bhej diya" replaced by open shapes (`s2anim/shots/02/seq.json`). |
| VISUAL #11 KID2 opens late (S2-03) | yes | Opens moved 2-4 frames earlier on "Oye", "dekho", "Iska". |
| VISUAL #16 double faces in dissolves | yes (the three named worst) | S2-05 to 06: 6 to 3 frames; S3-02 to 03 and S3-04 to 05: 2 frames. The other cuts named (31.2, 36.2, 44.27) are already 3-4 frame dissolves between similar framings and stay. |
| TECH #5 pace (+0.5 s before "Koi baat nahi") | no | The audio and timing are locked for this round; it needs a mix change (Sourabh's call). |
| TECH #12 / #13 music rests and masking | no | Sound items, not in this part; for the sound pass. |
| VISUAL #14 / #15 S2-06 eye colour and the drop on his lid | no | Need Sourabh's yes (the brief says ask first). |
| VISUAL #17 prop continuity S3-03 (no bundle in her hands) | no | Optional, a close shot; left as is. |
| Boy items (VISUAL #1-#4, #7, TECH #6, #7, #9) | Part BOY | See `qa/HALF1-FIX1-BOY.md`. |

## Joins
`media/half1/HALF1-v2.mp4` = Scene 1 v6 + transition (re-rendered for v4) + Scene 2 v4 + Scene 3 v2, audio
`HALF1-mix.wav`: 2400 frames, video 80.000 s, audio 80.000 s (`join_half1.py s3-step2-v2 HALF1-v2 s2-step2-v4
s1-step2-v6`; the script now takes the Scene 1 name as a 4th argument). Checked frame by frame (luma and frame change):
- Scene 1 fades to black at 27.97 (frame 839) and the empty classroom rises; the transition dissolves into Scene 2
  with no step (frames 862-875, change under 5 per frame).
- The flash ramps up over 0.5 s to 232 (frames 1649-1662), holds 2 frames, then Scene 3 fades in from it over 6
  frames (1664-1670) to the dark kitchen: no hard white-to-dark cut.
- The only large one-frame changes are the planned cuts (S1 5.53, 11.77, 15.47, 19.93; S2 33.93 bench scrape) and
  the two shortened 2-frame dissolves (62.23, 72.73).
