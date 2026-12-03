# Day-two transition: Scene 1 end to Scene 2 shot 1 (director, 2026-12-02)

What I looked at: Scene 1 v4 ends on the class wide S1-07a (the group laughing at the far desks) and its own 0.5 s
fade to black (luma 78 down to 16 from 27.5 to 28.0 s). Scene 2 opens on the same close lid lift that opened Scene 1,
with the same two side-clip sounds. The reference does nothing here: a hard cut from the gossip wide to the lid
(ref 27.9). So the reference gives no help; anything we add sits between the scenes and Scene 2 keeps its own clock.

## Options (each about 1.0 s, inserted after Scene 1's black, Scene 2 untouched)

**A. Empty classroom, morning (my pick).** Out of Scene 1's black, the same classroom with no one in it, grey early
light lifting a little, rain on the window glass, slow push; a distant hand-rung school bell; dissolve into the lid.
Cost: no new drawing (approved place sheet `S0-class-desk`, already 9:16 in our style), plus one free bell sound.

**B. Longer black with the bell.** Scene 1's black held 0.6 s, the bell over black, Scene 2 fades up from black.
Cost: nothing. Weak: a black second is the likeliest skip point in a reel, and the lid shot that follows still looks
like a replay of the opening, only later.

**C. The Scene 1 wide, emptied.** S1-07a dissolves to the same camera with every child gone and morning light, then
to the lid. Strongest "same place, new day" (a picture that answers the last one), but it needs a new edit of an
approved frame (kids removed, light changed), a Studio approval round and a continuity check. Not worth it for 1 s.

## Pick: A, and why

- It says "next morning" with no text: the room we just saw full and laughing is empty and quiet; the bell is the
  school day starting. The lid lift after it reads as lunch on a NEW day, not a replay.
- It answers the last picture (crowd at the far desks, then the empty desks from the same end of the room, windows on
  the same side, screen direction kept) without drawing anything: `S0-class-desk` looks down the room from the back
  with the windows on the left, like S1-07a.
- It is a pillow shot (Ozu, cinematic skill 3): an empty place as the hinge between scenes, the cheapest strong shot
  we have. Cool grey morning after Scene 1's dim afternoon is the colour turn into the shaming day.
- Kept away from: Maa or the kitchen (Maa is not shown until home; her eyes are the reveal), any unapproved place
  (class-window, class-top, kitchen-sun), any text or "Day 2" mark, any hard swap.
- Known compromise: the room is fully in for 0.5 s only, under the 1 s "fully in" rule and the 3 s minimum move. His
  cap is about 1 s, so the shot is a flash of a place, and the fade and dissolve carry it. If he finds it too quick,
  stretch the clean middle to 0.8 s (total 1.3 s) before adding anything else.

## Build recipe for A

Timeline (reel time = Scene 1 end + T; 30 fps; T = 0 is frame 1 after Scene 1's last frame, Scene 1 v4 unchanged):

| T (s) | Picture | Sound |
|---|---|---|
| 0.00 to 0.25 | `board/frames/S0-class-desk.png` fades up from black (eased), 8 frames | rain bed continues sample for sample from Scene 1 (no break); bell stroke 1 at T 0.10, leading the picture |
| 0.25 to 0.75 | room fully in: push continues, light lifts, rain streaks on the window glass | bell strokes 2 and 3 (hand bell, about 0.25 s apart), far, from the corridor outside |
| 0.75 to 1.00 | dissolve 8 frames from the room into Scene 2 shot 1's first frame (held still for those 8 frames) | bell tail rings on; rain bed on |
| 1.00 on | Scene 2 starts at its own 0.00 exactly as built (side clips, lid lift) | Scene 2 mix; bell tail ducks under the first clip at S2 0.0 and is gone by S2 1.0 |

Picture, one small script `s1anim/day2_transition.py` reusing `s1anim/build.py` helpers (`ease`, `view`, `rain`):
1. Plate: `S0-class-desk.png` (941x1672) upscaled to 1188x2112 (10% over the frame, Lanczos), centred.
2. Push: zoom 1.000 to 1.030 across the whole 1.0 s, smoothstep eased, centre fixed at the far wall (x 0.5, y 0.42),
   so the eye sits on the empty desks where S1-07a's group sat (the eye trace stays in the upper middle).
3. Light (time passing on a held frame): brightness from -6% to 0 and a slight cool lift in the shadows (blue +3)
   across 0.0 to 0.75, eased; no warm source (it is morning grey rain).
4. Rain: add a RAIN entry for the transition plate with the left window band, about (0.0, 0.04, 0.20, 0.52) and the
   back windows about (0.22, 0.18, 0.30, 0.40); the builder measures the exact glass boxes on the plate. Same streak
   layer, speed and opacity as Scene 1 so the weather runs on one clock.
5. Fade in: frames 0 to 7 blended from black with `ease`. Dissolve out: frames 22 to 29 blended into Scene 2's first
   frame (`ease`). Render 30 frames to `s1anim/out/day2-transition.mp4` (1080x1920, 30 fps, same encoder settings as
   build.py).
6. Join for review: concat Scene 1 v4 + transition + Scene 2 (when built) with the concat demuxer, no re-timing.
   Until Scene 2 is built, preview with Scene 1 v4 + transition + `board/frames/S2-01a.png` held 1.5 s.

Sound:
- Bell: one CC0 hand-rung brass school bell from Freesound (a "ghanti" struck with a rod, not an electric buzzer;
  never ElevenLabs). Three strokes, tail kept. Place it far: high-pass about 300 Hz, low-pass about 6 kHz, the
  classroom impulse response from `sound/s1/build_s1.py` at a wetter mix, peak about 14 dB under the Scene 1 voice
  level. Credit it in `media/` notes like the other sources.
- Rain: the beds keep running through the extra second; in `sound/s2/build_s2.py` the "continue sample for sample"
  offset for Scene 1's rain, roof rain and murmur moves 1.0 s later (the transition audio is the bed's next second).
  Murmur stays out during the empty room (no children yet), back in under Scene 2 as briefed.
- Scene 1 music placeholder: let its tail ring into the black, no new music cue on the bell.
- Loudness: the joined reel still measured to the Scene 1 target (-14.4 LUFS integrated area), phone check on the bell.

Checks before he sees it: 30 frames exactly; no frame of Scene 2 consumed (Scene 2 frame 1 equals the dissolve's last
target); rain streaks only on glass; the empty room shows no person or tiffin; bell audible on a phone speaker but not
louder than the lid clips.
