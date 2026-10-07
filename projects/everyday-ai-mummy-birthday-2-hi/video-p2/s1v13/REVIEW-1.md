# S1 v13 draft 1: review 1 (strict, fresh eyes)

File: `render/s1v13-draft1.mp4` (22.67 s, 1080 x 1920, 30 fps). Frames pulled at 4 fps plus single frames on both
sides of every cut, full-size face/hand crops, a 60-frame mouth strip over her call. Audio measured with ebur128,
silencedetect, volumedetect and 33 ms RMS traces.

**Score: 5.5 / 10.** **Continuity verdict: FAIL** (three blocking breaks: the sit-up room is mirrored, the hands jump
on the startle swap, the flashback room's door and desk move between its two shots).

## Continuity table (one row per shot)

Room layout reference (shot 1, wide): left to right on the walls = framed pictures, headboard (bed runs from the
back-left corner toward camera-right), lamp on a small table at the head of the bed, grey wardrobe with plant, DOOR in
the back wall, WINDOW (narrow, floral curtain) on the right wall, a second small table with a plant under it.

| # | Time | Panel / room | Who, where | Pose / position | Outfit / hair | Blanket, pillow | Light | Door | Props | Flag |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-1.80 | room-wide, her room | Mummy small (about 1/4), lower left | lying on her right side, head on pillow screen-left, facing camera, hands at chin | lavender nightie, braid behind her neck falling screen-right (her left side) | maroon checked blanket to shoulder over floral sheet | dark blue, window right; face reads warm | back wall, shut, dark | lamp OFF at headboard left; plant table under window | face warm vs blue room (see M1) |
| 2 | 1.80-3.20 | window | nobody | | | pillow + blanket corner lower left | moon in sky, light on table | not in shot | lamp + plant on ONE table directly under a large double window, right beside the pillow | lamp location and window size differ from shot 1 (M4) |
| 3 | 3.20-4.60 | bed-foot | Mummy small at far end, centre | same lying pose as 1 | same, braid screen-right | same | moonlit band on sheet from lower left; face warm | back wall right of wardrobe, shut | wardrobe left of door, curtain far right | consistent with 1 |
| 4 | 4.60-6.60 | bed-side + E1/E2 | Mummy, left half, face upper middle | same pose; one hand at chin, bangle on lower wrist; blink then eyes close | same, braid screen-right | blanket to shoulder, hand resting on top | blue room, bright band on sheet, face warm-orange | right, shut | | axial cut-in from 3 is clean; face grade warm (M1) |
| 5 | 6.60-7.20 | B/W P1 s5r-door, HIS room | Mummy in his doorway, centre; son's back in foreground right | standing, hand on door, small hopeful smile | part 1 saree, hair in bun (day) | | B/W grade | his door is IN FRONT of him | LAPTOP on his desk facing the door | see B3 |
| 6 | 7.20-9.85 | B/W P1 s5r-angry-b, his room | son at desk, Mummy NOT in frame | turned to camera, shouting, lip flap | black tee, track pants, headphones | | B/W | his door is now BEHIND him (back wall, open, empty) | DESKTOP monitor + keyboard + mouse, desk on right wall | **B3**: door moves, desk turns, laptop becomes desktop, she vanishes from the doorway |
| 7 | 9.85-10.20 | B/W hk-grip, kitchen | her hand + saree | hand on spoon in kheer pot | saree, two bangles | | B/W | | pot, stove | ok |
| 8 | 10.20-10.70 | B/W hk-open rig | her hand | fingers open, spoon slips | saree, bangles | | B/W | | | ok, five fingers |
| 9 | 10.70-11.25 | B/W hk-floor | her bare feet + saree hem | standing | saree | | B/W | | spoon in kheer splash on tiles | ok |
| 10 | 11.25-13.10 | E3 bed-wet | Mummy, left half, same camera as 4 | BOTH hands now clutch the blanket edge under chin; eyes open, glassy | same, braid screen-right | blanket pulled up over the hands | blue; face warm | right, shut | | change from 4 is motivated (rustle, 4.6 s apart) |
| 11 | 13.10-13.90 | E4 bed-startle | same, same camera | eyes snap right, lips parted; HANDS BACK to shot 4's resting pose, blanket edge drops, lavender sleeve reappears under the hand | same | blanket back to shot 4 state | blue; face warm | right, shut | | **B2**: hands and blanket teleport on a same-framing hard swap |
| 12 | 13.90-14.50 | door-dark, her POV | nobody | | | blanket foreground | moon patch on floor before door | centre, shut, no light under it | wardrobe LEFT of door, window + plant table RIGHT | matches shot 1 |
| 13 | 14.50-16.20 | sit-talk + lip flap | Mummy centre-left, about half the frame, face upper third | sitting up, left hand on mattress, right hand on blanket, turned to screen right | lavender nightie (different neckline: placket with pink embroidery vs gold trim in 1 to 11), bangles both wrists, **braid now over her RIGHT shoulder, in front** | blanket on lap (motivated) | WINDOW + MOON directly BEHIND the bed, upper left; face lit from the front, cooler than shots 4 to 11 | door at far RIGHT | lamp (OFF) and plant now on a table at the RIGHT, between wardrobe and door; wall order window > pictures > wardrobe > lamp > door | **B1**: the room is mirrored versus shots 1, 3, 12; braid flips (M2); face grade shifts (M1) |
| 14 | 16.20-22.67 | freeze of 13 | same | same, mouth closed | same | same | desaturated freeze grade | same | | ok |

## Issues, ranked

### Blocking

**B1. 14.50 to 22.67: the sit-up shot puts her in a different (mirrored) room.** In shots 1, 3 and 12 the door is in
the back wall with the wardrobe to its LEFT and the window to its RIGHT; the lamp is at the head of the bed. In
`p2s1v13-sit-talk` the window and moon are directly behind the headboard on the far left, the lamp sits by the door
on the right, and the wall order runs window, pictures, wardrobe, lamp, door. Door-dark (13.90) just showed the door
straight ahead of the bed with the window to its right; one cut later the window is behind her. This is also the
freeze frame under PART 2, so it is on screen for 8 s.
Fix: redraw sit-talk (and re-cut its mouths, update `FACE` and the `tk` origin) from the bed-side camera axis: she
sits up at the pillow on screen-left, wardrobe and door behind her on the right exactly as in shot 4, window
off-frame right (moonlight from screen right). Upload `p2s1v13-bed-side-hd` and `p2s1v13-room-wide-hd` as the
layout references and say "same camera as the uploaded bed panel, she has just sat up". Keep "braid over her LEFT
shoulder" (see M2).

**B2. 13.10: the startle swap teleports her hands and the blanket.** E3 (wet) has both hands clutching the blanket
edge pulled up under her chin; E4 (startle) was made from the original bed-side, so on the clang frame the hands
jump back to resting, the blanket edge drops and the lavender sleeve reappears. Same camera, same framing, so only
the face should change and the eye catches the jump even under the jolt.
Fix: make E4 from `p2s1v13-bed-wet-hd` with the face ellipse only (or paste E4's face onto the wet panel with
`edits/fitpaste.py`), so the clutching hands carry through the startle. Blend-test wet vs startle: only the face may
ghost.

**B3. 6.60 to 9.85: the flashback's two shots of his room disagree.** In `s5r-door` the camera is behind him and his
door is in front of his desk, with a laptop; in `s5r-angry-b` his desk is against the right wall, the door is behind
him, open and EMPTY, and he types on a desktop monitor and keyboard. A new viewer sees her at the door, then him
shouting at a doorway she has left. (The B/W grade lowers the visibility but does not hide the empty door.)
Fix (cheapest first): (a) drop `s5r-door` and open the memory on `s5r-angry-b` itself with her composited
small in his doorway (B/W makes the paste forgiving), or (b) replace `s5r-door` with a P1 panel shot from the
angry-b axis showing her in that back-wall doorway, or (c) cut the angry-b shot tighter on his face (push origin
740,720 up to 1.08 hides most of the empty door; it still shows a desktop, so (a) or (b) is better).

### Major

**M1. 0.00 to 13.90: her face is warm orange in a room with every light off.** In shots 1, 3, 4, 10, 11 her skin is
warm and front-lit while the room is deep blue and the drawn moonlight hits the sheet, not her. It reads as a lamp
that is not there, and it does not match sit-talk, where her face is cooler. Fix: in the `COLD` set (bs, wt, st) and
rw/ft, add a face-ellipse cool layer (multiply rgba(120,150,220,.25) or hue/saturate drop) so skin matches sit-talk;
let the MOON glow ellipse sit on her face.

**M2. 14.50: braid changes side.** Lying (shots 1 to 11) the braid runs behind her neck to screen right (her left
side); sitting up it hangs over her RIGHT shoulder in front. With only a 0.6 s door shot between, it reads as a
change, not a swing. Fix: in the sit-talk redraw (B1) ask for the braid over her LEFT shoulder, toward the door side.
Also match the nightie neckline (gold trim) and give her the single bangle of the lying panels.

**M3. 14.73 to 21.12: her loud call is not louder than the narrator, and the rustle is as loud as her call.**
Measured: scold -12.8 LUFS, Mummy call -13.5 LUFS, narrator -13.0 LUFS (should sit about 5 dB under dialogue as in
v12). 33 ms RMS peaks: call -12 to -14, narrator -10 to -11, sit-up rustle -10. So "Beta? Kya hua?" does not land as a
called-out line; the narrator after the freeze is the loudest voice. Fix: narrator -5 dB (to about -18 LUFS
integrated over its section); rustle -6 dB (peaks near -16); keep the call where it is or +1 dB.

**M4. 1.80 to 3.20: the window shot does not match the room.** The wide shows a narrow window on the right wall with
the lamp at the head of the bed by the wardrobe; the window shot shows a large double casement with the lamp AND the
plant on one table right under it, beside the pillow. Third lamp location after sit-talk. Fix: if sit-talk is
redrawn to match, this alone is a minor geography wobble; cheapest repair is to crop/push the window shot onto the
window and moon only (origin about 720,440, start 1.06) so the lamp table falls out of frame.

**M5. 12.60 to 13.10: the music has already faded before the "hard stop".** Music RMS falls from -31 to -40 dB over
12.6 to 13.1, then the clang hits at -9. There is almost nothing left to cut, so the stop on the crash is not felt;
the effect is "quiet then bang", not "music then silence". Fix: pick a Sad Trio passage that is sustaining a note at
13.10, or lift the bed 6 to 8 dB over 12.3 to 13.1 (to about -26 LUFS short-term) so the cut is audible.

**M6. 0.00 to 4.60: frame 0 and the first three shots are weak for a hook.** Frame 0 is a dark, low-contrast wide
with her face about 60 px tall; then an empty window, then another wide-ish shot. 4.6 s pass before a readable face
or an event. Fix: open on the bed-side close (shot 4, eyes open, sad) at frame 0 with the Part 2 pill, then the wide
(1.2 s) and the bed-foot; cut the window shot to 1.0 s or remove it (it also fixes M4).

**M7. 10.72: the "soft muffled" spoon tink peaks at -2.2 dBFS.** RMS -16 vs the clang's -9: only about 7 dB under
(spec 14 dB) and the transient is near full scale. It pre-empts the crash. Fix: -7 dB on the tink and a 2 kHz
low-pass as specified.

### Minor

- m1. 6.60 to 7.20: `s5r-door` is on screen 0.6 s and the first 0.2 s is the grey dip, so her hopeful smile reads
  for about 0.4 s. If kept (see B3), give it 0.9 s.
- m2. 14.15 to 14.46: true silence is 0.32 s (the clang tail runs to 14.15); storyboard asked about 0.5 s. Start the
  rustle at 14.60 or shorten the lid settle by 0.15 s.
- m3. Moonlight direction: the window is screen-right in the wide, the bright band on the sheet in shots 3, 4, 10, 11
  comes from lower left, and in sit-talk the moon is behind her. Settle on screen-right moonlight in the redraw.
- m4. The 6.45 s freeze tail has 1.55 s of total silence after the narrator (21.12 to 22.67) with "Ek ghanta pehle"
  at 21.30. Fine if S1b enters on a sound; otherwise trim 0.4 s.

### Passes

- Anatomy at full size: eyes, ears, earrings, brows clean in bed-side, wet, startle and sit-talk; hands have five
  fingers, bangles drawn correctly; kitchen hand and feet clean. No tears anywhere: wet panel shines inside the eyes
  only.
- Lip flap on her call: starts 14.73, four mouth states, closes at 16.17, mouth closed on the freeze (16.20). Good.
  Scold flap runs on angry-b.
- Clang: loudest moment (-7.9 LUFS over 0.5 s, true peak -1.9 dBFS), jolt on the frame, music stops on it.
- Pushes all at or under 1.09 (MOVES table), every shot moves, freeze creeps 1.04 to 1.08. No part warps, pose
  changes are hard swaps.
- Safe zones: Part 2 pill at y 250 to 340, title block y about 1000 to 1420, her face on the freeze about y 780; nothing
  in x > 940 between y 900 and 1500. No em-dashes in the composition.
- Story read: a new viewer gets "he shouted at her, she dropped the spoon, she lies awake hurt", and the worried
  sit-up plus "Beta? Kya hua?" carries "hurt but still cares". It will read much harder once M3 makes the call loud.
