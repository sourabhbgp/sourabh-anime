# S1 review, round 5 (fresh reviewer, 2026-10-05)

Render: `video-p2/s1/render/s1.mp4` (30.30 s, 1080x1920, 30 fps). Method: frames at 4 fps (contact sheets), full-size
frames at 18 key times, mouth crops at 10 fps (20 fps on the shout) set against a 0.1 s voice RMS envelope, a 30 fps
pixel diff across the hall pose swap, whisper large-v3-turbo on the render audio (and on the shout window raised 12 and
25 dB), per-window RMS and peak levels.

## Score: 7.6 / 10

What works: frame 0 is strong, the faces carry the lie, the lip flap is in sync, the audio is clean, and the backgrounds
are stable (the hall swap changes only his arm and head, x 500 to 900, y 450 to 800; the room is pixel-stable). It is
not an 8.5 because the shout cut still reads as him yelling at his game, the two recap groups are made of 0.25 to
0.55 s flickers, the spoon vanishes from the pot without falling, and "his hand comes down slowly" is a one-frame snap.

## The five questions

1. **Does her face say she is lying and hurt?** Hurt, yes, on every lie line: brows up and pinched, eyes heavy and
   shining, eyes down. The lie reads as a brave closed smile under sad eyes, best on "Subah subah" (b-talk2, head tilted,
   braid in hand). On "Haan... haan, kiya na" (a-talk2) the smile is wistful, not a bright put-on smile, so there is
   less contrast. The same is true of c-talk2, and so the smile drop at 24.45 is soft (see F6).
2. **Frame 0.** It reminds a returning viewer at once: the same class 2 photo with the gap-tooth grin and the crayon
   "Happy Birthday Mummy", in her hand, in the same bed. For a stranger it hooks well enough: a child's photo on an
   incoming call, "Mummy ka birthday, 11:06 pm", and Neha's "Mummy, sach sach batao..." from 0.5 s. Her face is not in
   frame (only the child's grin), so the stranger's hook rests on the voice and the text.
3. **Do the three part 1 cuts read in 1 s each, and does the shout read as him shouting at HER?** Cut 1 (the twirl, then
   s1b-two) reads as "her happy morning". But in s1b-two she is on her own phone too, so "he never looked up" gets
   muddled. Cut 2 does not read as shouting at her. His eyes go screen-right toward his monitor, his back is to the
   door, and she is not in the shot. A stranger reads "angry gamer". Cut 3 reads as "the ladle fell", but only because of
   the floor panel. Its 0.25 s middle panel shows her hand open with the ladle simply gone from the pot.
4. **Every line on the right face, mouth in sync?** Yes. Neha (0.50 to 4.83 and 14.43 to 17.30) plays only over the
   phone insert, the lying-down shot and a-talk2 with its mouth held closed. Mummy's three talking shots open within
   one frame of each voice onset (5.8, 12.1 on the soft S, 17.7, 20.7). They close in every gap: 13.15, 20.42, and
   21.8 to 22.2. The shout flap opens at 9.95 and runs to 10.75, on the shout. There is one 2 to 3 frame lag at 13.35 to
   13.55 ("sabse" onset, mouth still closed). It is invisible at phone size.
5. **Does the ending read?** Mostly. The hard cut to the dark hall, him at a door with a warm line under it and his own
   blue room behind, then the hand-down pose with his head bowed, reads as "he heard, and he could not knock". Two
   weaknesses: the hand-up face is calm and attentive, not stricken (F5), and the hand drops in one frame at 28.95, a
   jump rather than "slowly" (F4).

## Faults (ranked by cost to the viewer)

**F1. 9.80 to 10.95, recap 2: the shout reads as being at the game, not at her.** s5r-angry-b has him glaring
screen-right toward the monitor, with the door behind him and no Mummy in frame. This was an open note from the 8.5
review and it is still open.
Fix: split the 1.15 s window. Use P1 `media/art/s5r-door-hd.png` (her at his doorway, smiling, his back and headphones
in the foreground; it was shown in shipped part 1 S5, `video/compositions/b-s5.html`) from 9.80 to 10.12, with no flap. The muffled shout starts at 9.98 over HER face, which says "he
shouted at me" at once. Then hard cut at 10.12 to s5r-angry-b with the `s5r-angry` flap to 10.95. The shout runs to
10.75, so his mouth still carries most of it. Full colour, push 1.03 to 1.05 on her face. The cut at 10.12 sits inside
the shout (it is sound, not a word boundary). If the cut has to sit in a gap, use 9.80 to 9.98 for s5r-door instead.

**F2. 10.95 to 11.95, recap 3: the ladle vanishes.** hk-grip (0.25 s), then hk-open (0.25 s) shows her open hand with
no ladle anywhere, not even in the pot, then hk-floor (0.5 s). The middle frame reads as a continuity jump, and 0.25 s
panels flicker in sad mode.
Fix: replace `hk-open` with the existing P1 `media/art/hk-release-hd.png` (fingers just opened, the ladle mid-fall
beside the pot). Note: hk-release was never in a shipped part 1 composition. It is a near-match of the shipped spoon
drop, not a recap frame, and the same art as hk-grip and hk-floor. Retime to grip 10.95 to 11.20, release 11.20 to 11.50, floor 11.50 to 11.95.

**F3. 8.80 to 9.80, recap 1: two 0.5 s panels, and the second confuses the beat.** s1b-two (9.25 to 9.80) shows her
looking down at her own phone and handbag (the Ask Maps moment). It reads as "both on phones", not "she dressed up and
he never looked up".
Fix: replace s1b-two with P1 `media/art/s1b-odd-hd.png` (shown in part 1 S1) (same hall, his feet on the sofa at the left edge, her face
faltering as she looks down at him), 9.25 to 9.80, push 1.03 to 1.05 on her face. The beat then goes hope, then hurt,
in two faces. Alternatively, keep only s1a-twirl for the full 1.0 s with the storyboard's 14 px drift toward his feet.

**F4. 28.95, hall: the hand drops in one frame.** The script asks for "His hand comes down slowly". The hard swap
hall-up to hall-down is a pop, and a pop reads as an edit, not a slow drop. The dissolve was rightly dropped because it
doubled his face.
Fix: draw one in-between pose, `p2s1-hall-mid` (same Version B edit of hall-up: forearm at chest height, fist loosened,
head starting to drop). Step up, then mid at 28.80 to 29.10, then down from 29.10, as hard swaps on the cloth whisper
(move it to 28.85). Each swap moves the arm about 1/3 of the way, so it reads as one slow motion. The room is already
pixel-stable across swaps.

**F5. 27.25 to 28.95, hall-up face: attentive, not stricken.** His eyes are normal size, his brows are level and his
mouth is a small neutral line. "He heard every word" is carried only by the cut.
Fix: when making hall-mid, also edit hall-up's face (face ellipse only): eyes wider, brows up and together, lips
parted a little. If no new art is possible, at least start the push tighter on his face (origin 640,570, 1.02 to
1.08) so the face is read before the hand.

**F6. 24.45, the smile drop is soft.** c-talk2's "tender" face already has sad brows and a tiny smile, so the change
to c-drop (lips pressed, corners down) is only a few pixels at phone size. The reel's key "the mask comes off" beat
lands at about half strength.
Fix (cheapest first): hold the drop longer by moving the cut to the pillow from 25.75 to 25.95, so the thump at 25.95
IS the cut. If the cut goes any later, move the thump in foley.txt with it. Then make c-talk2's mouth set a touch brighter (corners up) for "Chalo, so jao" only, so the drop has
something to fall from. Do not touch c-drop. It is right.

**F7. 0.00 to 2.45, frame 0: the call buttons sit on the crayon drawing.** The mute, speaker and end buttons sit over
the card's drawing, and the thumb covers its lower half. The lettering "Happy Birthday Mummy" is clear, but the card
reads as half a card. This was an open note from the 8.5 review.
Fix: move the photo about 90 units up inside the virtual screen (his face still under "0:04") and drop the control
row to just above the thumb tip, so the drawing sits between the lettering and the buttons.

**F8. Continuity of the door light (present-time shots).** Inside her dark room (2.45 to 24.45) the gap under her door
glows warm, which means the hall is lit. In the hall shot (27.25 on) the hall is dark blue and the gap glows warm
from HER side, which means her room is lit, yet her room is lit only by a phone. Few viewers will notice, but the
reel's ending leans on that line of light.
Fix: in the hall keep the warm line (it is the story's image). In her room, cut the drawn warm line's brightness by
about 60 % with a masked darker copy of the panel, or tint it cool, so only the hall side glows.

**F9. 8.80 to 9.25, framing of the twirl.** s1a-twirl at 1.04 to 1.07 puts her at about 80 % of the frame height,
over the half-frame rule. It is part 1's own panel, and the shot is 0.45 s. Fix: run that shot at 1.00 to 1.02 (no
gutter on that panel), or accept it as a recap exception.

**F10. Small.**
- 9.25 to 9.80: in s1b-two her saree and bag sit in the right UI zone (x > 940, y 900 to 1500). This is moot if F3 swaps the panel.
- 25.75 to 27.25: the pillow insert's sleeve border has a faint pseudo-script pattern (x 760 to 1080, y 140 to 330).
  It is barely visible, but it is letter-like. Darken that border band, or leave it.
- 24.70 to 25.20 and 29.40 to 30.30: digital silence (no tick at 30.25). This is fine under the coming bed. Without the
  bed, the last 0.9 s is dead air. Add a 30.25 tick if S1 is ever viewed alone.

## Checks that passed

- Safe zones: the "Part 2" pill is at y 250 to 340 and the time card at x 80 to 695, y 1262 to 1465. Nothing important
  is under y 230 or over y 1500. Faces stay inside x 60 to 940.
- No tears and no cheek dots on any face crop. The bangles, studs and braid are right. His headphones are round his neck
  in the hall with his ear bare, and on his ear in the recap.
- Everything moves: every shot has a whole-panel push, and the call timer counts.
- No warps: the hall swap diff is limited to his arm and head, and the other shots have no part movement.
- Quiet mode: no stickers but the pill and the time card, no pops, no comic sounds, no music (as intended).
- Audio: the voice RMS is about -16 to -17 dB. The shout is at -29 dB RMS, muffled but intelligible (whisper finds
  "dimaag" and "kha"). The call-end tone is at 24.30 and the pillow thump at 25.95. The clock ticks land on 25.25 to
  29.25. The recap window 10.95 to 11.95 is true silence, which works.
- Whisper word times match the storyboard's measured windows. Every hard cut sits in a voice gap.

## Verdict

7.6 is under the 8.5 bar for showing Sourabh. F1 to F4 must be fixed before this goes to him. F5 and F6 are strongly
advised.
