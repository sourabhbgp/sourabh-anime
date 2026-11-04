# Reel eight hook test (S1, about 0 to 8.5 s): plan v1 (2026-11-02)

Sourabh's asks: start with the outside world (a top view, the camera travelling in, "like anime"), the environment
bigger than one room, keyframes and in-betweens so motion is fluid (not two very different frames pasted), smooth.
No Nani's bag. S1 text approved as written (merged-v2.md S1).

## Scene plan (reel-direction)

1. **Point:** the whole colony is celebrating; the camera goes looking for the one person not in it. She offers her
   hand; he gives her a bell instead.
2. **Floor plan:** her bedroom in the family home (NOT a hospital): a new motorised hospital-type bed, medicine boxes,
   file, oximeter, empty chair. Camera at the foot-side corner looking into the corner. Mummy in bed, her head toward
   picture-left and further back (higher, smaller). Her right side is slack; her working hand is her LEFT hand, which
   is on picture-RIGHT. Beta stands on picture-right, nearer the camera (lower, bigger), beside her working hand.
   These sides never flip.
3. **Setups:** aerial colony plate; the house wall with her window; room wide master; hand insert; Beta single (from
   her eye line, slightly low); Mummy single (slightly high).
4. **The one move and its motive:** one continuous descent from the sky into her room, looking for her. It lands as
   the conflict starts.

## Skip-rate constraint (my push-back, written down)

Our rules say a face in frame 1 and conflict at second 0; skip % is the hook's one number (reel seven trial: 45 %).
A slow outside opening risks it. So the exterior is in motion from frame 0 and takes about 1.8 s, and her hand on his
lands by about 2.4 s, the CLICK at about 3.1 s. The meaning is visible at once: every window in the lane has Diwali
lights except hers. If Sourabh wants it slower, we lengthen it after he sees this.

## Timeline (30 fps, 1080x1920)

| t (s) | Shot | Picture | Sound |
|---|---|---|---|
| 0.00 to 1.00 | A1 aerial | High top-down view of a Delhi colony lane at Diwali dusk: flat roofs with light strings, a terrace party, a rocket bursting low. Camera already descending and tilting forward (eased), centred on one house whose first-floor window is the only one without lights. Parallax layers: smoke/sky, far roofs, near roofs. | crackers, far film song, street chatter |
| 1.00 to 1.80 | A2 window | The house wall: light strings on every window but hers; her window glows dim lamp-yellow. The push continues into it; the string lights at the frame edge slide past (near layer faster). The room is drawn inside the window opening: we dive through (one transform wrapper, the room plate nested in the window region). | outside dips and muffles as we pass the glass; the fan comes up |
| 1.80 to 2.60 | A3 room wide | Lands on the room wide master (camera eases to a stop over 0.5 s): Mummy in bed, Beta standing at her working side, phone in hand, college bag on one shoulder. Her hand holds his free hand. | fan tick, the house party through the door (muffled) |
| 2.60 to 3.30 | B insert | Her hand on his, thumb strokes his cuff (keys + in-betweens, on twos); he pulls free and presses the plastic call bell into her palm. CLICK on the bed rail at 3.10. | the CLICK (dry plastic, close) |
| 3.30 to 5.40 | C Beta single | "Haath kyun pakad rahi ho? Bell hai na, bell bajao!" (irritated, fast), lip flap, eyes on her. | his line, dry and close |
| 5.40 to 8.50 | D Mummy single | Her fingers let go of nothing: the hand opens; a small apologetic half smile before any word; held (blink, tiny breath). | room only, silence held 2 s |

Then S2's narrator starts (not part of this test).

## Motion (the fluidity asks)

- Camera: one transform per plate, keyframed with eased curves (no linear), velocity matched across the A1 to A2 to
  A3 hand-offs so the move never stops or jumps; nested plates scale together (reel-direction "diving through a
  screen" rule). Parallax: each exterior plate is split into 2 to 3 depth layers that move at different speeds.
- Hands (B): our 3 keys (holding with thumb on cuff; pulling free; bell pressed in her palm) and ChatGPT draws the
  in-betweens in ONE image on our fixed plate (inbetween method). On twos. Background never redrawn per frame.
- Talking (C): per-line expression set, 4 distinct mouths (closed, slight, aa, o), exact words given to ChatGPT.
- D: one held drawing plus 2 to 3 tiny in-betweens for the smile forming and a blink. No camera shake ever.

## Art list (count first: 5 images)

1. Aerial plate, tall (larger than 9:16 for the descent), colony at Diwali dusk, her window centred and unlit.
2. House-wall plate with her window, the room visible through it (so the dive is drawn, not faked).
3. Grid of 4: room wide master (the landing frame, larger than frame); Beta single; Mummy single; hand insert key 1.
4. Hand keys + in-betweens sheet (B), drawn inside the insert plate.
5. Beta mouth set (4 mouths, irritated) + Mummy smile/blink frames, on one image.

Characters: Mummy from `brand/characters/mummy-saree-sheet.png` (a soft plain cotton saree, unwell, hair loosely tied,
no tears); Beta from `brand/characters/beta19-kurta-costume-sheet.png` face and hair, but a casual tee and a college
backpack (no kurta, no lanyard). Characters at most about half the frame except the inserts.

## Gates

Voice line judged (heard.txt) -> art contact sheet checked by me (hands at full size) -> render -> reel-qa -> Sourabh.
One question to him with the MP4: does the dive into the hook work, yes or no.
