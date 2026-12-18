# Reel 16, SCENE 1, round 5: the way in, and his hands on the bat (2026-12-16)
Two repairs on `video/s1r2/hook-plus-s1-r4.mp4`. **Frame numbers are NEW film frames (30 fps) unless "r4" is written. Everything from S1-01 on shifts by exactly +30 frames (1.00 s): r4 frame 198 becomes 228.** Film: 918 frames, 30.60 s.
Unchanged, frame for frame: 0 to 119, 228 to 494, 588 to 917. New: 120 to 227 (A) and 495 to 587 (B). The SAFETY block of v4 binds. LEFT and RIGHT in capitals are the person's own hands.
## A. S1-00, the glide (120 to 227, 4.00 to 7.60, 3.6 s)
**Feeling:** we lower our eyes from the phone, and when we look up the family is whole again.
### Five faults in the idea as told, and the cure (close to what he approved)
1. **The wood grain runs the same way as the glide,** so a sideways glide would look like a still. Cure: the camera also turns 14 degrees left, so the grain runs away from us, and the wood has marks to pass: two knots, one long old scratch, one pale ring from a cup.
2. **A truly flat, low camera sees the sofa.** Then the same two laps would change clothes again. Cure: the camera goes low but looks down into the wood. The winter laps leave through the top edge by frame 136, and no lap is seen again before S1-01.
3. **Bars of the grille moving fast would flicker.** Cure: wide bars, 12 cm apart, so only one or two are in frame, with soft edges and motion blur.
4. **Ending in the hook's framing would be r4 again.** Cure: the glide ends somewhere else (32 cm further left), higher, and looking down at 62 degrees: only wood, words, cup.
5. **Going left, the end of the words comes in first.** Cure: they come in while we brake, and are whole from 176 to the slap.
**How it is made.** The table is a true flat plane in code: wood, phone, words and light lie on it, seen by one moving virtual camera. So the perspective is real and nothing is zoomed. Laps: one upright layer 3 cm behind the far edge. Cup: one upright layer, 8 cm high.
Camera, fitted to frame 119 (phone 8.0 cm wide, focal length 1844 px at 1080 x 1920, centre of frame): x to the right, y away from us, height over the wood. The first row must reproduce frame 119 within 2 px at the table edge and the phone's corners.
| Frame | x cm | y cm | height cm | looks down | turned left | What we see |
|---|---|---|---|---|---|---|
| 119 | 0 | 0 | 30.1 | 39.4 | 0 | the hook's last picture |
| 125 | -0.2 | -0.6 | 28.3 | 44 | 0 | the gaze sinks, hands and ball rise out of frame |
| 133 | -1.0 | -4.5 | 22.2 | 55 | 2 | the phone large and near; far edge at the top rim |
| 148 | -12.5 | -9.5 | 17.7 | 57.5 | 14 | lowest; the phone slid out on the RIGHT at 142, still lit, its glow a moment later |
| 165 | -24.5 | -14.5 | 20 | 59.5 | 11 | the words come in from the left, the steam too |
| 184 | -30.5 | -18.5 | 28 | 62 | 3 | braking; words whole, cup in the upper left corner |
| 206, then 227 | -32 | -20 | 33, then 32 | 62.5 | 0 | the rest; still 1 cm closer by 227, it never stands quite still |
- Smooth monotone curve through the rows (PCHIP), no stop in between. Fastest wood about 105 px a frame (131, 141 to 145), under 15 px from 176, under 5 from 185. Motion blur: half a frame, at least 8 samples.
- The table is 60 cm deep: far edge at y = +34.8 cm, near edge at y = -25. Neither edge may be in frame after 136. The table's left end is at x = -50 or further.
- **Depth near the lens:** the phone's thick blue rim, sharp then soft as it passes; 6 to 8 soft dust specks 5 to 12 cm above the wood, lit only in daylight (they pass faster than the wood); then the steam and the rim of the cup.
### The light (one window, upper right, behind where Papa sits; it falls toward us and to the left)
A soft bright patch with the grille's shadow: squares 12 cm, bars 1.2 cm, edges 1 cm soft. It runs over the wood **from right to left on the screen, against the flow of the wood,** so the eye separates our movement from the light's.
| Frames | Time running back | Wood colour, middle of frame | Patch and bars |
|---|---|---|---|
| 120 to 126, then falls to 137 | this winter day, then the night before | 120, 84, 67 as frame 119, then 80, 66, 72, blue and dim | flat light; then a pale patch slides off, 25 px a frame |
| rises to 147, falls to 157 | a day, a night | 140, 104, 80, then 82, 64, 66 | bars slant +35 degrees, 35 px a frame |
| rises to 167, falls to 177 | a day, a night less dark | 148, 100, 66, then 96, 66, 56 | slant -10 degrees, 55 px a frame |
| 177 to 192 | an evening: low gold comes over the words, stops, and is lamp light | 137, 74, 47 as `S1-00.png` | slant -30 degrees, slows from 70 px to 0 and melts into the lamp's round pool |
- Three nights stand for a hundred days. Never more than 3 light changes a second: every rise or fall takes at least 10 frames and travels across the frame as an edge. The whole picture never changes colour at once, and nothing changes colour after 192. No star, moon, sun, clock, calendar, fast cloud or light streak. The phone stays lit until it is out of frame.
### The words, the cup, the sheet
- **"100 din pehle"** lies on the wood, parallel to the table's edge: 12.8 cm wide, 2.1 cm line height, middle at x = -31, y = -2.5. Same font, warm white (240, 232, 215), about 92 % solid so the grain shows faintly. It takes the light, but never below 85 % of its brightness. In frame whole 176 to 212 = **1.23 s**, x 25 to 85 %, y 46 to 51 % at rest. No glow, no fade, no pop.
- **Mummy's cup** (the cream cup with steel rim, full of chai) stands at x = -40.5, y = +13, cropped by the left and top edge, its handle pointing out of frame. Steam drawn in code, rising to the right, thin. In S1-01 that spot is behind the boy's shoulder, so nothing jumps; by S1-02 she holds it.
- **198 "Papa!"** from far off left. The picture rests and waits: steam only. **208 to 213:** sheet and hand come in from the left edge in 5 frames, flat and low. **213 the slap,** over the words, which stay covered. The steam leans away for 8 frames, one ring runs through the chai. **223** "Eighty-two". **228** straight cut to S1-01.
- The sheet at rest: 16.5 cm wide, x 22 to 88 %, y 33 to 87 %; the 82 (same vector mark) with its centre at 72 %, 43 %. It must cover every letter.
**Is it still a wallpaper change? Test before any art.** Build a grey blockout first (checkerboard wood, flat colours, words, box for the cup). Show frames 119, 126, 134, 142, 150, 160, 170, 180, 200, 213 side by side: no two neighbours may have the same framing, except 200 and 213. Then play it without colour: if it does not read as a glide now, no painting will save it.
If the plane then looks like a computer floor beside the drawn pictures: more marks and soft ink lines in the wood, never a video model and never a dissolve.
## B. His hands on the bat (S1-04 and the start of S1-05)
**Feeling:** he takes it the way he has taken it a thousand times, and for half a second he is going out to play. Then Papa's hand is there.
The rule behind all drawings: the boy faces picture left, so his **LEFT arm is the near one (picture right), his RIGHT arm the far one.** In 05 Papa's watch hand lies on that near shoulder; in 05h (facing us) his RIGHT is on picture left. It all agrees. A right-handed batsman: LEFT hand above, on the handle; RIGHT below, on the blade.
- **LEFT:** closes round the LOWER handle, just above the blade's shoulder, forearm coming up from below: we see the BACK of this hand, knuckles on top, thumb on the side of the handle's END (picture right). When the bat stands up, the same grip has the thumb on top and the knuckles to picture left, as on a torch. The upper half of the handle stays free.
- **RIGHT:** under the blade near its shoulder, palm up, fingertips on the near edge. When the bat stands up, this hand is behind the blade, with the fingertips round its picture-left edge, as in 05.
- The sister: ball in her LEFT the whole time. Her RIGHT lies under the blade, a third of the way from the toe. The bat weighs about a kilo: she carries it only until his fingers close.
### S1-04 (495 to 566; r4 465 to 536)
| Frames | Bat | His LEFT | His RIGHT | Sister's RIGHT | His eyes |
|---|---|---|---|---|---|
| 495 to 500 | lying, handle toward him, as r4 | open round the lower handle, 2 cm off | under the blade | under the blade | on her |
| 501 to 536 | same | **closed** on the lower handle | same | same; ball hops at 519 | on her; blink as r4; from 531 on the bat |
| 537 to 539, 540 to 542 | 30 degrees, then 62; the toe sinks | same grip, the wrist turns, elbow lower | the blade turns on his palm; the hand slides behind it | off the blade, open | bat |
| 543 to 560 | **stands, toe on the rug,** leaning 13 degrees to him | at the height of his ribs, thumb up | behind the blade, fingertips round the edge | open, as r4 at 536 | on the handle in his hand, held 0.6 s |
| 561 to 566 | **lifted a hand's width,** upright: he is about to get up and play | same, a little higher | same | same | same |
- The small lift is needed: in the approved 05 the toe hangs about 18 cm over the rug. Now we see why, and the cut at 567 falls on the movement. A toe on the floor in 05 itself would mean about 8 new drawings of Papa's arm.
- The bat is the same cut-out in all six pictures: 835 px long in the 941 px still, never longer or shorter. At 543 the toe is at about x 365, y 1645, between her feet and his knee; the top of the handle about x 550, y 830, clear of both faces and of the ball.
- Faces, mouths, blink, ball and room come from r4's layers at the same frame + 30. The push 1.00 to 1.03 is now anchored on the BOTTOM edge, or the toe is cut off.
### S1-05 (567 to 587; from 588 exactly r4 from 558)
- **567 to 573:** Papa's open RIGHT hand beside the free top of the handle. The boy's LEFT is **closed on the lower handle,** just above the blade, thumb up; his RIGHT as r4, fingertips round the blade's left edge.
- **574 to 581:** Papa's fingers close on the top half (fist from 578). The two fists almost touch: for a moment both hold it.
- **582 to 587:** the boy's LEFT **lets go:** the fingers open and the hand slips down to the shoulder of the blade. **588 on, r4:** the bat rises, his hand lies on the blade, the wood slides through.
- So his hand goes handle, blade, toe, nothing. That leads straight into the open hands of 05h, which stay. Eyes, mouths, Papa and sister: r4 at the same frame + 30.
- Limits in the 1080 px frame of r4 537: free handle y 770 to 985. Papa's fist keeps y 757 to 870, the boy's fist fits into y 880 to 980. His forearm passes under his chin and in front of his chest; it never covers his mouth.
## New and changed pictures (12)
All: flat cel line of the neighbours, full size, one job per picture, no text. Edits: "change ONLY ..."; everything outside the arm zone is taken back from the plate. All refs are in `board/frames/` unless written. Second fail on the same fault = new method (one key sheet of the action), never a third patch.
| Id | Kind | What it shows, exact facts | Refs | Must check |
|---|---|---|---|---|
| S1-00-woodR | new still, 941 x 1672 | tabletop straight from above, 30 x 53 cm, grain left to right. Start: the wood of H2-01 flattened in code and laid into the canvas, the rest painted on | flattened wood, H2-01 | grain and colour join the hook's wood; no border, plank gap, light or shadow |
| S1-00-woodL | new still, 941 x 1672 | the same tabletop going on to the left, 2 cm overlap. Two knots, one long thin scratch, one pale cup ring: ring and knots NOT under the words | woodR | even flat light; marks are old and soft; nothing else on it |
| S1-00-cup | new still | the cream cup with steel rim from 40 degrees above, full of milky chai, handle to the left. No steam, plain grey | S1-props (lower cup) | same cup as S1-02; round rim; chai 1 cm under it |
| S1-00-sheet | new still | the test sheet from 62 degrees above, flat, and the boy's hand on its left half: palm down, fingers to the right, bare forearm in from the left edge. Plain grey. No number | S1-00b, S1-01, S1-props | five fingers, thumb at the bottom as in S1-00b (his LEFT, as in S1-01); the hand clear of the 82 place |
| S1-04-take1 | edit on the r4 plate | 495: LEFT open round the lower handle, RIGHT under the blade | S1-04c, S1-04b (a hand on this handle), S0-hook-props | not two palms side by side; LEFT = near arm; arms not crossed |
| S1-04-take2 | edit of take1, LEFT hand only | 501: LEFT closed, back of the hand to us | take1, S1-04b (size of a fist on this handle) | thumb on the handle-end side; upper half of the handle free |
| S1-04-swing30, -swing62 | in-betweens on the same plate | the two tilts; first a small 4 x 4 guide sheet from take2 to stand, then one clean edit for each | take2, stand, guide cell | length of the bat; shoulders do not move; her hand is off the blade |
| S1-04-stand | edit on the plate | 543: toe on the rug, both holds | take2, S1-05b, S0-hook-props | tape at the toe, toe touches the rug with a small shadow; no face covered |
| S1-04-lift | edit of stand | 561: bat 10 cm up, upright, same holds; only bat and arms move | stand | shirt and shoulders as in stand |
| S1-05-hold | in-place edit on the 05 plate, near arm only | 567: LEFT on the lower handle, back of the hand to us, thumb up | r4 frame 552 (free of compression: build it from the layers), stand | nothing else changes; his chin and collar free |
| S1-05-slip | in-between, near arm only | 582: fingers open, hand at the blade's shoulder, between hold and r4 | hold, r4 frame 558 | one shoulder in all three pictures; five fingers |
`S1-00` and `S1-00b` leave the film. In Studio: take2, stand and S1-05-hold first; the in-betweens only after these three pass the hand check at full size.
## The whole scene in frames
S1-00: 120 to 227, 4.00 s (new, 30 longer). S1-01: 228 to 275, 7.60. S1-02: 276 to 347, 9.20. S1-03: 348 to 494, 11.60 (all r4 + 30). **S1-04: 495 to 566, 16.50 (hands and bat new).**
**S1-05: 567 to 615, 18.90 (new to 587, then r4 + 30).** S1-05h: 616 to 692, 20.53. S1-06: 693 to 794, 23.10. S1-07: 795 to 917, 26.50, end 30.60 (all r4 + 30).
Joins: straight cuts at 228, 276, 348, 495, 567, 616; the 8-frame dissolves stay, now at 693 and 795. The long dissolve at 120 is gone.
## Sound (film time)
- 4.00: buzz rings out by 4.15 as now; the first note of the music (music brief). **4.15 to 5.80: only room and music.** No whoosh, rewind, ticking or birds. The light makes no sound.
- 5.80: street and the evening flat come in softly with the gold light. Spoon 5.90 and 6.30 (it moves with the cup's arrival). "Papa!" 6.61, paper and palm 7.11, "Eighty-two aaye!" 7.45. From here every sound and cue is r4 + 1.00 s.
- New, all small: fingers close on the rubber grip 16.70; the toe on the rug 18.10, a soft dull tap, after "over!" has ended (17.99); Papa's hand on the grip 19.15. The wood leaving his skin stays (19.55). No knock and no thud anywhere.
- Music moments for `cues.json`: 12.50 to 16.20, 21.80 to 23.10, 29.00 to 30.60.
**Riskiest first:** the blockout of the glide, then `S1-05-hold` (two fists on one short handle). If that one fails twice: his LEFT hand closes on the shoulder of the blade, right under the handle, in `stand`, `lift` and `hold` alike.
