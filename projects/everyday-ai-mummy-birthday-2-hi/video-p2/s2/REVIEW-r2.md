# S2 review r2 (fresh reviewer, 2026-10-05)

Render: `render/s2.mp4`, 1080x1920, 30 fps, 7.60 s, foley only (music and voice absent on purpose).
Method: frames every 0.2 s (contact sheet), full-size frames at 0.7, 1.6, 1.8, 2.0, 2.9, 3.8, 3.9, 5.1, 6.6 s; face crops
across the pose swap; phone crops before and during the glow; monitor luma per frame across the switch; a difference
image across the reflection swap for background stability; audio peak envelope per 30 ms against `foley.txt`.

## Score: 6 / 10

The craft is good: the grade sits as one night, the switch-off is clean (monitor luma drops from 145 to 21 between
1.83 and 1.93 s, 0.03 s after the click, and the blue glow on his face dies with it), the background holds still across
the reflection swap (the difference image shows only the push and the face), there are no tears, and the down-cast
reflected face is the best frame in the scene. But two of the five story beats do not read at phone size: "he sees his
own face in the black screen" reads as his face shown ON the screen, and "he looks toward the door" reads as him
looking at the desk. A silent scene lives only on the picture, so those cost the most.

## Does it read?

| Beat | Reads? | Why |
|---|---|---|
| Comes back guilty | Mostly | head down, slumped, but he is standing, not walking (both feet planted) |
| Switches the PC off at once | Yes, barely | the screen going black happens at the right edge, partly under the IG buttons |
| Sees his own ashamed face in the black screen | Weak | the reflection is opaque, sharp and front-lit: it looks like a webcam / video call / photo on the monitor |
| It is 11:10 | Yes | the stamp is clear; the phone glow is near invisible on the warm desk |
| Looks toward the door, must do something | No | in `p2s2-door-look` his head and eyes turn screen right, toward the desk and plate; the door is behind him in the back wall. The open-mouth, wide-eye face reads "startled by a sound", not "I have to do something" |

## Faults (ranked by cost to the viewer)

1. **6.00 to 7.60, shot 4: he does not look toward the door.** His eyes and head point right (desk, monitor, covered
   plate); the doorway is centre-back, behind him. The push goes to the doorway, so the camera and the boy disagree.
   His face (mouth open, eyes wide) reads as startled. Fix: redraw `p2s2-door-look` with him turned (head and upper body
   three-quarter away from camera) toward the doorway in the back wall, so we see the side/back of his head and the
   doorway beyond; expression from the side: brows knit, lips pressed then parted on the out-breath. Or move him so the
   doorway is screen right of him and he looks right. Keep the push origin on the doorway.

2. **2.50 to 6.00, shot 3: the reflection does not read as a reflection.** It is full-contrast, sharp, warm-lit and
   centred, with clean line art like the rest of the panel, so it reads as an image on a screen (a video call). The
   `GLASS_LIFT` brightening makes this worse. Fix: drop the reflection layer to about 55 to 65 percent strength over the
   black glass (mix it toward #05070C), cool and desaturate it (it is lit by the hall light), soften it (0.6 to 1 px
   blur), and lay one faint diagonal glass sheen across the whole screen (a soft white band at about 6 percent, top-left
   to bottom-right, fixed to the panel so it rides the push). Keep the eyes the brightest thing in it so they still
   read. Optionally let the real head at the left edge overlap the bezel a little so "him in front, him in the glass" is
   one read.

3. **3.85, shot 3: the pose swap is a hard pop.** Eyes jump from wide-on-camera to down in one frame: a comic snap in
   the quiet sad mode, right in the scene's key moment. Fix: put a drawn blink between them (a third face-only edit,
   eyes closed, lids heavy) for 4 frames (3.85 to 3.98), then reflect-down. A blink hides the swap with no double
   pupils and reads as "he cannot hold his own gaze".

4. **0.00 to 2.50, shots 1 and 2: the PC-on and screen-off cue sits on the right edge.** Shot 1: the lit monitor is a
   white sliver at x 1015 to 1080 (inside the 60 px side margin), so "the PC is still on" is easy to miss. Shot 2: the
   monitor (x 960 to 1080, y 700 to 1060) goes black partly inside the right UI zone (x > 940, y 900 to 1500) and the
   right margin. Fix: set the shot 1 and 2 push origins and x drift so the monitor moves in, about 120 px left (whole
   panel translate, monitor fully left of x 940 above y 900 at least), or recrop wider on the desk side. The switch is
   the scene's one sound cue; the screen must be in clear frame when it dies.

5. **4.60 to 7.40: the "11:10 pm" stamp sits on the monitor glass** (left 80, top 260, inside the black screen and over
   the reflection's frame), so for a second it reads as the dead monitor showing the time. It also has no link to the
   phone, which is at the bottom. Fix: use the storyboard's fallback, top 1330 left 80 (over the dark foreground
   shoulder, bottom edge about y 1410, safe), right beside the face-down phone, so the glow and the time read as one.
   In shot 4 it can stay at the same place (it lands on the rug/bed side there; check contrast).

6. **4.60 to 5.85: the phone glow reads as an outline halo, and is nearly invisible.** It is an even rim of light round
   all four edges, including the top face, so it looks like a selection glow; warm-white on a warm amber desk barely
   shows at phone size. Fix: cool white #E8F0FF instead of warm, spill only onto the desk (under and out from the long
   edges, stronger on the side away from camera, about 40 px soft falloff), nothing on the phone's top surface; peak a
   little brighter for 0.3 s then settle.

7. **Foley levels are not as written.** Measured peaks in the render: step -30 dBFS, clock ticks -32, button -23, fan
   -26 falling to -50, cloth swish -26 to -31 for 0.35 s. The clock (meant "felt, not heard") is as loud as the
   footstep, and the "barely there" swish at 6.40 is the loudest sustained sound after the fan. Fix: clock 6 dB down
   again (gain 0.0063) or more, swish 8 dB down (gain 0.016); recheck that the step and the button stay the clear
   events. The tock at 1.95 is buried under the button and fan; fine.

8. **0.30 and 6.40: sounds with no action.** The slide step at 0.30 plays over a standing still (both feet planted);
   the breath-out swish at 6.40 plays with no shoulder drop on screen. Fix: either redraw `p2s2-walk` mid-step (one foot
   lifted, heel up) so the scuff belongs to it, or cut the step; for the swish, draw a `p2s2-door-look-exhale` pose
   (shoulders lower, lips parted) swapped by a 0.5 s dissolve at 6.40, or drop the swish.

9. **1.50 to 2.50, shot 2: the hand never presses.** The finger sits on the button for the whole shot; the click at
   1.80 has no motion. Fix: a second `p2s2-switch` drawing with the finger pushed in (hand 2 to 3 px lower, knuckle
   bent), hard-swapped 1.78 to 1.86 and back (the same panel otherwise, so the room stays pixel-stable).

10. **Continuity, shots 1, 2, 4.** The desk chair is pulled out in shots 1 and 4 but tucked behind him under the desk
    in shot 2; the monitor is a different size/position in shot 4 than shot 1 at the same angle. Minor at phone size;
    fix in the art if any panel is redrawn. Also check against S3: her door at the end of the hall shows no thin line
    of light in S2; S3's script asks for one at 11:12. Decide one and keep it.

11. **2.50 to 3.85: the first reflected face reads as "scared" more than "meeting his own eyes".** Very round eyes,
    raised brows. Fix (with fault 3's redraw): eyes less round, upper lids slightly lowered, lips pressed: guilt, not
    fright.

## Safe zones

Reflected face (y about 450 to 1000, x 400 to 820): clear. Stamp: clear. Face-down phone (y about 1420 to 1620): in the
caption zone, accepted by Claude. Monitor in shots 1 and 2: right margin and right UI zone (fault 4). Nothing important
above y 230.

## Pacing

7.6 s is right for this beat with no voice: 1.5 walk, 1.0 switch, 3.5 reflection, 1.6 door. The switch is tight but
the screen-black plus the fan sell it once the monitor is in clear frame. Shot 4 at 1.6 s is too short only because
the beat does not read; with a clear turn to the door it is enough. No shot is still beyond the push, and the push
speeds are calm.

## What works (keep)

The switch-off timing and the glow dying on his face; the down-cast reflected face (the best frame); background
stability across the swap; the night grade matching S1; no tears; the fan wind-down under the hold.
