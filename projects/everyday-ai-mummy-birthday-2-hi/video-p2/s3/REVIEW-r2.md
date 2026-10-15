# S3 review, round 2 (fresh reviewer, 2026-10-05)

Render: `video-p2/s3/render/s3.mp4`, 10.70 s, 1080x1920, 30 fps. Frames checked at 4 fps plus every frame around
both pose swaps (0.8 to 1.3 s, 9.7 to 10.2 s); hands, faces, labels and light lines cropped at full size; frame
differences measured on background regions; audio peaks measured in 33 ms windows, EBU R128 for the whole track.

## Score: 6.5 / 10

The middle works: the torch shot, three fast inserts and the box shot, where "Neha" and "Sourabh" are large,
sharp and readable at phone size. That is the best part of the scene. The two ends are weak. The hinge lift (the
script's one specific action) does not read. "He takes his" is never shown. The last shot is a near-empty dark
hall in which the door snaps shut in one frame, and her warm line sits under Instagram's caption area. At phone
size the story reads as "he searches with a torch, finds two named boxes, walks off with a box, door shuts". The
fact that he chose HIS box and left Neha's is the point of the beat, and it does not land.

Passes: backgrounds are pixel-stable across both pose swaps (background difference at 1.167 s and 10.03 s is at
noise level, about 1.3 to 2.2, the same as every other frame of the push); no part warps; the character is at most
half the frame in every wide; no stickers, pops or comic sounds; the time stamp sits inside the safe area (top 260,
left 80) and fades out 7.7 to 8.1; no em-dashes; Latin only; hands in all inserts and the box shot are anatomically
fine at full size (the bags-insert hand has thumb below and curled fingers above, which is plausible); faces match
the careful mood.

## Faults (ranked by cost to the viewer)

1. **1.17 to 2.80, the hinge lift does not read.** The open pose shows him with one hand on the edge of the
   still-closed LEFT door and one on its handle, while the RIGHT door is the one swung open. Nothing rises, no
   strain, no upward pull. The cut-off squeak at 1.16 to 1.26 (peak about -24 dBFS) is the only clue, so a muted
   viewer sees "he opened it and stands there". The 1.6 s freeze after it is a held drawing plus a push, and the
   script's "breathes out" is not shown.
   Fix: redraw `p2s3-alm-open` so both hands are under or on the edge of the door that is OPEN, palm up under it,
   shoulders raised, lips pressed, eyes cut toward her door (screen right). Add a third pose for 2.2 to 2.8:
   shoulders dropped, cheeks just released (the breath out), joined by a 0.4 s dissolve.

2. **8.10, "he takes his" is missing.** The cut goes from his hand resting on the sarees beside the two boxes
   straight to him standing in the hall holding a box. We never see his hand on the "Sourabh" box, and Neha's box
   staying behind is not shown. In the 8.1 to 9.3 wide, the box left on the bottom shelf is about 40 px with a
   BLANK slip, so it cannot be read. This is the beat that answers the "beta hi pyaara" comments, and it is lost.
   Fix: add a 0.7 s insert at 8.10 (take it from the 1.8 s box shot, which can drop to 1.3 s): same framing as the
   box shot, his hand gripping the "Sourabh" box and drawing it forward, with "Neha" still on the shelf in the
   frame. Alternatively, put the "Neha" word on the remaining box's slip in the take shot and push in on it.

3. **4.00 to 6.30, the two boxes are visible in the cards and gift-paper inserts with BLANK slips.** The slips are
   big (about 200 px) at the bottom of both inserts. That spoils the "at the very bottom, behind the sarees" find
   two seconds early. It also breaks continuity: the same slips are blank here and written on at 6.30.
   Fix: in both inserts, darken or crop the bottom shelf (push origin higher, or a dark vignette on the lower 25
   percent so the boxes sit out of the torch beam). Or carry the same Gaegu "Neha" / "Sourabh" on those slips. The
   first is better, because the find should be a surprise.

4. **9.30 to 10.70, the last shot does not read well, for three reasons.**
   (a) The ajar-to-shut change is a hard swap at about 10.03: the door goes from ajar to fully shut in one frame.
   On screen that reads as a snap or slam, the opposite of "eases his door shut". (b) He is a 30 px wide sliver at
   the far end (about 11 px on a phone), so most viewers will not see a face. (c) Her warm line runs from about
   x 915 to 1080, y 1500 to 1830, all of it inside the bottom UI zone, so on Instagram the caption covers it and the
   "two lines of light, both awake" idea is lost. The last 0.65 s is an empty dark hall.
   Fix: return to a 0.5 s dissolve, or better, an in-between pose with the door a hand-width open, so the door
   visibly closes over 0.6 s and the latch at 10.05 lands at the end. Reframe the wide (scale and origin) so her
   warm line sits above y 1450 and left of x 940. Or set the shot from closer: his door at about 35 percent of the
   frame height, her door edge at the left, her line at y 1300 to 1400.

5. **Audio, 4.13 and 8.61: the paper sounds are the loudest things in the scene** (paper riffle about -22.0 dBFS,
   loose things settling about -22.1, gift paper about -22.7). The cut-off squeak is about -23.6, and foley.txt's
   intent is that the squeak stays loudest. The clock ticks also peak at -27 to -29 dBFS, as loud as the torch
   click (-29.7). Foley.txt says "about 10 dB under the foley", but the measured gap is 0 to 5 dB. Something in
   `mix_silent.sh` (gain or normalisation) is raising everything.
   Fix: measure the stems after `mix_silent.sh`, not the gains in the list. Riffle 0.05 to 0.03, settle 0.035 to
   0.02, gift paper 0.06 to 0.04, clock 0.019 to 0.012. Target: squeak loudest at about -24, paper at -28 to -30,
   clock at -34 to -36, torch at about -32.

6. **4.00 to 6.30, the inserts have no hand action.** Each 0.8 s insert is one still drawing with a 4 percent push.
   The storyboard's "fingers lift a corner and let go" and "fingertips slide the top sheet" do not happen. Together
   with the static hand in the 1.8 s box shot, the search reads as calm browsing, not "pushing things aside without
   a plan", and the "everything moves" rule is met only by the push.
   Fix: give each insert two drawn hand poses (lift, release) with a hard swap at about 0.4 s, or a 6 to 10 px
   whole-panel drift in the hand's direction (cards up, paper right, bags left), so each one has a direction.
   In the box shot, swap to a second pose at about 7.0 (hand pulling back off the sarees, fingers opening) so the
   "he stops" has a moment.

7. **9.30, geography flips.** In shots 1 and 7 the steel almirah stands beside her door, on her side of the hall,
   with his lit room at the far end. In shot 8, taken from beside her door looking the same way, the almirah is on
   the OPPOSITE (left) wall, farther down, and looks darker green-grey rather than steel. The torch shot's far end
   shows a dark shut door, while shots 1 and 7 show his lit open room.
   Fix: mirror or redraw `p2s3-door-ajar` and `p2s3-door-shut` so the almirah is on the right wall near the camera
   (open or just closed, in steel). In the torch shot, keep the far end as the same lit doorway, or keep it out of
   frame.

8. **6.30 to 8.10, the "Sourabh" slip enters the right rail.** By 8.05 the push carries the slip's right edge to
   about x 970 and the final "h" to about x 935, at y 1150 to 1300, which is inside the x > 940, y 900 to 1500
   zone. The like/comment buttons will touch the name.
   Fix: move the push origin about 60 px left, or end the push at 1.04 instead of 1.06, so the whole slip stays left
   of x 900.

9. **0.00 to 2.80, minor: her warm line in shot 1 sits at about x 880 to 990, y 1320 to 1400,** partly under the
   right rail.
   Fix: with the same reframe, keep it left of x 940, or accept it because it is secondary here.

## Pacing

10.70 s against the script's "about 8 to 10". The inserts at 0.8 s are the right speed. The 2.8 s opening is fine
once the lift reads (fault 1). The 1.8 s box hold is long for one still drawing, so take 0.5 s from it for the
"takes his" insert (fault 2), which keeps the total the same. The ending needs the extra 0.3 s that the hard swap
saved, given back to a visible slow close.

## Audio (silent scene, no music by design)

Integrated -44.8 LUFS, true peak -22.0 dBFS, LRA 3.4 LU. Heard by waveform: clock tick/tock at about x.33 every
second all the way through (peaks -27 to -29); handle 0.55 (-25.5); squeak 1.16 to 1.26 (-23.6, audibly cut off,
good); torch click 2.73 (-29.7), 2 frames before the cut (works); riffle 4.13 (-22.0); gift paper 4.96 (-22.7);
polythene 5.64 to 5.82 (about -30, soft, good); silence except the clock 6.3 to 8.1 (good, the stop lands); box slide
8.18 to 8.45 (about -28); settle 8.61 (-22.1); latch 10.05 (-37, almost nothing, right). Nothing comic, no hum, no
room tone. The only problem is the balance (fault 5).
