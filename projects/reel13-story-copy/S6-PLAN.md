# Scene 6 plan: copy of the reference 2:06.5 to 2:31.2 (the tears, the end card), 24.7 s

**DROPPED (Sourabh 2026-12-02): the end card S6-03 and its black hold.** "We do not need this last frame, we plan
something else": the ending is planned separately, no card is built. Also no red under the boy's eyes when crying
(tears only; S456-DECISIONS.md "Changes"). The card text below is kept only as the record.

Same approach as Scenes 1 to 3 (Sourabh 2026-12-01): copy the reference shot by shot, made Indian, our cast, poor.
Planned only: nothing drawn. Page: `scene6.html`.

## Borders (scene detection, `select='gt(scene,0.12)'` on the band crop `crop=1080:608:0:654`)
Detected cuts from 118 s: 122.47, 125.57, **126.50**, **138.57**, then none to the end (file ends at **151.2**).
A finer pass (`gt(scene,0.03)`) and brightness (YAVG) show the rest is not a cut but one continuous move:
- 126.50: hard cut from the flashback egg to the school close. **Scene 6 starts here.**
- 138.57: hard cut to the wide two-shot (first frame soft, a quick focus pull).
- 139.9 to 143.5: the camera dollies straight back from the two-shot to a deep wide of the room; the card text fades
  in over the picture at 139.9 to 140.3.
- 143.3 to 144.5: the picture fades to black under the text (YAVG 92, 78, 54, 32, 27).
- 144.5 to 151.2: black card, text held to the end. **Scene 6 ends at 151.2 (end of the reel).**
Reference frames: `ref/copy/c127.5, c130.0, c133.0, c137.5` (the close), `c139.5, c142.5` (the wide and the pull back),
`c147.0` (the card). Each is the band crop then 1080x555 (`crop=1080:555:0:0`), like the others.

## Cut table
| Cut | Ref time | Picture (copy exactly) | Line (ref) | Hindi (proposal) |
|---|---|---|---|---|
| S6-01 | 126.50-138.57 (12.07 s) | Long close on the boy at his desk, over the bully's shoulder (the bully's white sleeve and shoulder big and soft in the right foreground, as in S1-03). Gold sun through the barred window on the picture left, classmates and the blackboard soft behind. Open dabba on the red checked gamchha: golden parathas and aloo. He eats slowly, eyes down at the food the whole time. 127.5: chewing, dry eyes, brows soft. 130: he speaks, the rims of his eyes red, eyes start to fill. 133: eyes squeezed shut, mouth pressed, first tear. 134 on: eyes open and wet, he keeps eating; 137.5: tears run down both cheeks while he speaks and lifts the next bite. Camera locked, very slow push. | 128.4 "It doesn't taste burnt anymore." 131.5 "Thank you, Mom." 134.2 "You're still doing your best, even though you can't see anymore." | BOY: "Ab jala hua nahi lagta..." / "Thank you, Mummy." / "Aapko dikhta bhi nahi... phir bhi aap itni koshish karti ho." |
| S6-02 | 138.57-144.5 (5.93 s) | Wide two-shot at desk height, the S1-02 setup in gold: boy left at the window desk, a calm small smile, hands either side of his dabba; bully right, arms on the desk, sulking, eyes down and away (his "nothing to say" face), his three-tier box open in front of him. Classmates behind. 139.9: the camera dollies straight back into a deep wide of the whole room (rows of desks, blackboard, fan, window light); the two of them get small in the middle. Card text fades in over the picture at 139.9; the picture fades to black 143.3 to 144.5. | none (music dips 138 to 140, returns with a soft hum) | none (card dropped; ending planned separately) |
| ~~S6-03~~ DROPPED | 144.5-151.2 (6.7 s) | Black card, the two lines of white handwritten-style text, upper middle, held to the end. | (card) "She lost her sight. Never her way to you." | Card proposals below |

Note: Whisper wrote "Thank you." at 150.0 to 151.0; the voice stem there is silent (-81 dB), so it is a Whisper
error. There is no line under the card.

## Hindi lines (PROPOSALS for Sourabh; boy = LEADKID, Adik M)
1. 128.4 (1.9 s): BOY: **"Ab jala hua nahi lagta..."** (ref "It doesn't taste burnt anymore.")
2. 131.5 (1.0 s): BOY: **"Thank you, Mummy."**
3. 134.2 (4.0 s), two options:
   - A (full, like the ref): **"Aapko dikhta bhi nahi... phir bhi aap itni koshish karti ho."**
   - B (half, my pick): **"Aapko dikhta bhi nahi, Mummy..."** The tears and the food already say the rest;
     the reference's full line explains the feeling aloud (ANALYSIS weak spot). B also leaves 2 s of silent crying
     before the wide.
   - "aap" vs "tum" to his mother: I used "aap" (no earlier line fixes it); "tum" is just as natural if he prefers.
Delivery: low, breaking, through tears, said to the food, not to anyone. A crying voice, not a whisper (our rule:
no whisper for emotion). Not cheerful: in Scene 3 he faked a happy voice for her; here nobody is listening, so the
voice finally breaks. That contrast is the scene.

## End card (DROPPED 2026-12-02; was a proposal, kept as the record)
- A (my pick): **"Nazar chali gayi. Par tum tak ka raasta nahi bhooli."** (Her sight went. But she never forgot the
  way to you.) Plain, and it reads in one look.
- B (closest to the ref): **"Aankhein chali gayin. Tum tak ka raasta nahi."**
- C (the English, kept as is): **"She lost her sight. Never her way to you."**
Look: white, soft handwritten italic like the ref but large and readable at phone size, two lines, upper middle
inside the safe zone. It fades in over the pull back (139.9), stays on black to the end.

## Push back (his call)
- **The 6.7 s black hold is an exit point.** Our rule since 2026-11-17: viewers leave when the ending turns into a
  narrator or lesson, end on the picture. The card is text, not a voice, so copying it is fine, but 6.7 s of black
  at the end costs watch time and delays the loop. I would keep the card over the pull back exactly as the ref and
  hold the black only about 3 s (scene 21 s instead of 24.7 s). The konte cut keeps the reference 6.7 s until he
  decides.
- **Tear continuity in S6-02.** The ref's wide shows a dry, calm face right after the tears. Our continuity rule
  says a crying face does not dry in a cut: I would keep red rims and faint wet cheeks in S6-02a under the small
  smile.
- **Butter cube.** The approved perfect-tiffin cell (S0-tiffins, middle right) has a butter cube on the parathas.
  For a poor home a little ghee shine reads truer; this follows whatever Scene 4 shows at the third lid lift.

## Sheets
Approved and used: **S0-boy**, **S0-bully** (his "nothing to say" face for S6-02), **S0-class** (classmates behind),
**S0-tiffins** (perfect state: golden parathas and aloo, middle right cell; the bully's three-tier box),
**S0-class-desk** (the set: desks, barred window on the left; but it is in cold rain light).
Not approved and not used here: S0-class-top (overhead bench top; Scene 4 only), S0-maa, S0-maa-dawn,
S0-kitchen-* (no kitchen in this scene; the konte tags S0-maa, S0-kitchen-counter and S0-kitchen-sun list S6 from the
old director plan, they are stale for the copy plan).
**Missing, propose (shared with Scene 4):** **S0-class-sun**: the same classroom in day-three warm gold afternoon sun
through the bars, matte and poor (no shine), two panels: (1) the S0-class-desk frame relit, (2) a deep wide from the
front of the room for the end of the pull back (all rows, blackboard, fan, window light on the floor). Every Scene 6
frame needs it; nothing is drawn until he approves it. The tears need no sheet: draw S6-01 dry first, then the wet
versions as in-place edits (the Scene 3 tears method, `S3-TEARS-BRIEF.md`; faces per the reel-expression skill:
welling eyes, brows up, glistening).

## Frames to draw: 6
S6-01a (dry, chewing), S6-01b (speaking, rims red, filling), S6-01c (eyes shut, first tear), S6-01d (tears running,
speaking): 01b to 01d as in-place edits of 01a, head locked. S6-02a (two-shot), S6-02b (deep wide, end of the pull
back; same room, same light, the two small in the middle). S6-03 (the card) is dropped.
Gold eye: the boy's gold RIGHT eye on the picture LEFT. Eats by hand (right hand), no chopsticks. Lid flat LEFT of
the dabba. No backpack straps. Bully's watch as in Scene 1.

## Sound notes (from the stems)
Music: full under the close (about -20 dB on the music stem), drops hard 138 to 140 (to about -40) for one beat after
the last line, returns 140 to 148 with a soft wordless hum on the voice stem (139 to 144, about -30 dB), fades out by
151. Room: quiet sunny classroom, far kids, a fan; no rain (day three is sunny).
