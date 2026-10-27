# QA: hook-v2.mp4 (YouTube intro, first 8.5 s)

Reviewer: independent QA (reel-qa skill, adapted for a 16:9 YouTube film: no Instagram safe zones, no check_framing).
Render: `projects/youtube-01-intro/final/render/hook-v2.mp4`, frames `render/hook2-frames/0000.png` to `0254.png`.

## 1. Verdict: FAIL

1 critical, 7 major, 8 minor. Fails on the critical (the clang at 8.40), on more than 3 majors, and on continuity
breaks at the grip/spoon cut (the spoon flips direction; pot and left hand change).

## 2. Issues (by time)

| # | timecode (frame) | severity | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 0.00 to 0.43 (0 to 13), 2.37 to 2.63 (71 to 79) | minor | camera | The push steps in whole pixels: during the ease-in and ease-out, many frames do not change at all (frames 1 to 3, 5, 8, 10, 13, 71, 74, 76 to 78), so the move stutters at start and end. The same happens in S1-01 (81 to 86, 146 to 153) and S1-01a (156, 157, 160, 163, 188). | Render the push with sub-pixel sampling: a float crop box resized with LANCZOS, or a PIL affine transform, never an integer crop. |
| 2 | 2.57 to 2.66 (77 to 79) | minor | lip flap | Mummy's mouth closes into the smile 3 frames early, while her cut-off "ka..." is still loud (-11 to -13 dB until the shout at 2.66). The interruption should catch her mouth open. | Hold state 2 (or 3) through frame 79 so the shout cuts her off mid-word. |
| 3 | 2.66 to 5.16 (80 to 154) | major | lip flap / ghosting | The pasted Beta mouths leave the base face's lower lip showing beneath them. On every closed frame (105 to 116, 149 to 154) there is a frown line plus a separate pink lip shape under it: two mouths. A faint lower-lip highlight also shows under the open mouths (86, 98). Frames: `hook2-frames/0110.png`, `0150.png`, `0098.png` (crop x 1200 to 1400, y 400 to 560 at 2x). | Paint the original mouth and lower lip out of the base S1-01 frame (fill with the cheek and chin skin) before pasting, or redraw the closed state as a frown with no pink lip. Then re-check at 2x. |
| 4 | 2.66 to 5.16 | minor | sound | The game gunshots are about 30 dB below his shout (residual -36 to -47 dB against voice near -8 dB): inaudible. The board asks for game gunfire and key clacks in his room. | Raise the gunshots to about 12 to 16 dB under the voice, mainly in his pauses (3.5 to 3.85, after 5.0). |
| 5 | 5.10 to 6.95 | major | sound | Pure digital silence (-240 dB) for 1.85 s on her hurt face. The board asks for "true silence, faint simmer"; the rubric forbids digital silence in a pause. The simmer from part 1 audio.py is not in this wav. | Add the faint simmer (band-limited brown noise, slow random wobble, about -45 to -50 dBFS) from 5.16 to the end of S1-01c, plus very faint room tone. |
| 6 | 5.16 to 6.36 (155 to 190) | major | style rule (no tears) | S1-01a has a drawn tear drop at the outer corner of her eye (picture-right eye, a blue-white droplet). Rule: no tears; sadness in the face only. Frames `hook2-frames/0156.png`, `0172.png`, `0189.png` (crop x 840 to 1120, y 260 to 520). | Paint the droplet out of `art/local/S1-01a-al.png` (skin and lash line only), re-render. |
| 7 | 5.16 (155) | minor | continuity | Pot: in the wide (S1-00, S1-01a) it is a small saucepan with a heaped white top and one side loop held by her left hand; in the close-ups it is a wide two-handle pot of runny kheer with nuts, and no left hand on it. Reads as a different pot. | Accept as an insert, or make the close-up pot match (one loop, her left hand on it). Note it for the next grid. |
| 8 | 6.76 (202 to 203) | major | continuity (prop) | The spoon flips across the cut: in the grip frame the handle runs from top-left down-right into the kheer, the bowl inside the pot; in the first spoon frame the handle runs top-right to bottom-left and the bowl is already outside the pot, in front of its wall, full of kheer and dripping. Frames `0202.png`, `0203.png`. | Mirror the sprite (or redraw it) so its first frame matches the gripped spoon's angle and position, and start it with the bowl at the rim so it visibly tips out. |
| 9 | 6.76 to 7.70 (203 to 230) | major | spoon reads | It does not read as slipping from her fingers. At frame 203 the handle top is about 300 px from her open fingertips and the spoon is already falling outside the pot. It then slides down the front of the pot and over the burner, a path a released spoon in a pot would not take. The kheer drops are glued to the sprite and fall with it at the same speed. | Start the sprite touching the fingertips (handle top in the hand), 2 to 3 frames of tilt before the fall, a slight rotation while falling, and let the drops fall a little faster than the spoon (their own sprites). |
| 10 | 6.80 to 7.20 (205 to 217) | minor | sprite edges | Where the handle crosses the pot rim, the motion blur leaves a translucent, doubled band beside the handle (the pot shows through half the handle). Frame `0212.png` crop x 640 to 900, y 480 to 780 at 2x. No halo or background slivers inside the outline otherwise. | Use a lighter blur on the sprite, or blur along the motion only with the alpha kept solid. |
| 11 | 6.76 (203) | minor | cut | Grip frame to empty-hand frame: the camera, pot, stove, saree and bangles line up (phase shift 0,0), but the steam plume vanishes, the kheer nuts are redrawn and the plant leaves shift: a small pop. | Composite the grip frame's steam layer and pot top onto the empty-hand frame, or add a 2-frame dissolve. |
| 12 | 6.36 to 7.70 | major | sound | The slow-motion swell is inaudible: -50 to -87 dB through the whole fall. A big slow-motion event plays on dead air, so 5.0 to 7.9 is about 2.9 s of near-silence. | Rebuild the swell for this cut so it is audible from 6.36 (about -30 dB) and rises to about -18 dB by 8.4, where the tap cuts it. |
| 13 | 8.40 to 8.50 (252 to 254) | critical | sound / story | The part 1 CLANG (impactMetal pitched down; in this wav it lands at 8.40, not at 8.56 as in timeline.json) plays at -17 dB over the S1-01b room wide. The spoon is not on screen, and the board says "the clang never comes until the pause lifts". The payoff is spent before the tap. Its bounces would follow at 8.8 and 9.2 if the film runs on. | Cut part1-hook.wav at 8.30 (or mute everything after 8.30 except the swell and game) and place the clang only at the S1-08 pause-lift. Check the full film audio for the bounces. |
| 14 | whole render | major | loudness | True peak -0.5 dBTP (limit -1). Integrated -11.4 LUFS (target about -14; flagged as you asked, to be set in the film mix). The audio is part1-hook.wav at +0.9 dB gain. | Use a true-peak limiter at -1.0 dBTP now; set the level in the film mix to about -14 LUFS. |
| 15 | 7.70 to 8.50 | minor | continuity (room) | Old Sourabh in S1-01b vs S1-01: hair dark brown (black in S1-01), track pants with white side stripes (plain grey in S1-01), brown eyes (black), an extra dresser with a box on it, three wall frames (two). The headphones, navy tee, chair, lamp, pen cup, second mouse, bed, window and door match. | Recolour the S1-01b hair to the S1-01 black, remove the pant stripes; take the rest as a different angle. |
| 16 | 2.66 to 5.16 | minor | framing | He fills about half the frame and grows past it with the push (x 740 to 1920, y 180 to 1080 by the end). | Keep the push under about 4%, or start slightly wider. |

## 3. Say-see table

| time | words (romanized) | on screen | verdict |
|---|---|---|---|
| 0.15 to 0.40 | "Beta!" | Mummy at the stove, mouth open on the word, closed in the 0.4 to 0.6 gap (frames 13 to 18) | MATCH |
| 0.80 to 2.66 | "Aaj kheer banaun ya gajar ka..." | Mummy, flap on syllables, closed in the 1.0 to 1.15 dip; closes 3 frames early at the cut-off (issue 2) | MATCH (minor) |
| 2.66 to 5.00 | "Kya hai yaar Mummy! Subah se dimaag kha rahi ho!" | Old Sourabh twisted round, eyes toward the door (picture-left); flap open on syllables, closed in the 3.5 to 3.87 gap (frames 105 to 116), closed again from 4.97 | MATCH |
| 5.16 to 6.36 | (silence) | her hurt face, eyes lowered, mouth closed, no motion except the push | MATCH (tear: issue 6) |

## 4. SFX table

| cue | time | visual event | offset / verdict |
|---|---|---|---|
| her call | 0.15 | S1-00 lip flap | 0 |
| his shout | 2.66 | cut to S1-01 at frame 80 (2.667) | 0 |
| game gunshots | 2.4 to 5.0, 7.9, 8.2 | his monitor | present but inaudible under the shout (issue 4); faint in S1-01b, OK |
| simmer | 5.16 to 6.76 (board) | steam on the pot | missing: digital silence (issue 5) |
| slow-motion swell | 6.36 onward | the spoon falling | inaudible, -50 to -87 dB (issue 12) |
| clang | 8.40 | none: the room wide | sound with no cause, and wrong story point (issue 13) |
| stir clinks (board S1-00) | 0.0 | her stirring | not heard; minor, part 1 audio had none here |

## 5. Scripted results

- ffprobe: 1920x1080, 30 fps, 255 frames, H.264 High yuv420p, AAC LC 48 kHz stereo, 8.500 s. Pass.
- blackdetect (d=0.2, pix_th=0.10): none. freezedetect (n=0.003, d=1.5): none. Pass.
- flicker_scan: 255 frames, 0 flash frames. dropout_scan: 0 suspect frames. Pass.
- Cuts found by frame difference at 80, 155, 191, 203, 231: exactly the intended 2.66, 5.16, 6.36, 6.76, 7.70. Pass.
- ebur128: I -11.4 LUFS, LRA 8.8 LU, true peak -0.5 dBTP. Fails the peak; level deferred to the film mix.
- silencedetect (-45 dB, 1 s): silence 4.99 to 7.35 (2.36 s), of which 5.10 to 6.95 is digital zero.
- Audio vs `voice/part1-hook.wav`: the same audio, 5 ms later (AAC priming) at +0.9 dB; the added game layer is 30+ dB down.

## 6. Genuinely good (keep it)

- Every cut is on its frame; no black, frozen, flashing or dropped frames.
- Mummy's lip flap is clean: no seams, no ghosting, mouth locked to the face through the push, closed in both gaps.
- His flap timing is right (open on syllables, closed 3.50 to 3.87 and from 4.97); only the leftover base lip is wrong.
- S1-00 and S1-01a are the same kitchen and camera: fridge, window, shelves, light, saree, bindi, bangles and steam all
  hold. Her hurt face is a strong drawing (lowered lids, brows up, mouth flat) once the tear is removed.
- The grip and empty-hand frames line up exactly (pot, stove, saree, bangles): only the spoon and steam need work.
- Hands at full size are clean: the grip fist wraps the handle, the open hand has 4 fingers plus a hidden thumb, natural.
- The new Sourabh in S1-01b matches the brief: straight black hair, navy tee with mustard collar and cuffs, black shorts,
  white flip-flops, lit by the hallway, well under half the frame. The old one back at his game reads instantly.
- No music; no text; no em-dashes; no part warps (all motion is pose swaps, pushes and the spoon sprite).
