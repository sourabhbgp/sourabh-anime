# Scene 4 shot 14, the cry: camera and one insert (director, 2026-11-09)

Watched `render/film-NEW2.mp4` 52 to 68 s at 4 fps. Film = Scene 4 local + 28.4 s. Times below: film (S4 local).

## Verdict on the current plan (one long push, wider to tightest, pull back on the eyes)

- **There is no "wider".** The close is already the whole CRY2-BASE drawing (z 1.00 to 1.045 now) and her face is
  about 63% of the frame width. Any move starts at z 1.00 and can only go in.
- **One 12 s push cannot fix "static".** It is now 4.5% in 12 s (0.4%/s: invisible). Fast enough to see over 12 s
  (about 1.25x) ends face-filling (about 79% of width), which breaks the half-frame rule. A slow push is still one
  picture for 12 s.
- **Keep the idea, change the shape:** move twice, at two speeds, with one 1.85 s insert in her breath. That makes a
  change of picture plus a push you can see, while the face stays on screen for every word that matters.

## Audio anchors (measured from the mix and the MOUTH map)

Blink 53.5 (25.1). Sob 54.4 (26.0). "Be.. be.." 55.27 to 56.4. "bai.. bai.." 56.93 to 58.23. Breath 58.23 to
59.03 (blink 58.57). Stutter "b.. b.. be.." 59.03 to 60.2. Pause 60.2 to 60.73. "Be..." 60.73 to 62.17. "..ta" 62.73
to 63.27. Eyes: WET 55.8, WELL 57.4, ROLL 61.3, tear lines run 61.7 to 63.0, lids half 63.4, closed 63.85. Dissolve to
END-WIDE 65.0 (36.6).

## Timed list (cam() numbers: zoom, crop centre as a fraction of the plate; view() clamps at the edges)

| Film (S4) | Picture | Camera | Why |
|---|---|---|---|
| 52.9 to 58.4 (24.5 to 30.0) | CRY2, as now: silent breaking, blink, sob, "Be.. be.. bai.. bai..", eyes wet then welling | **A. Slow drift in:** `cam(24.3, 30.0, 1.00, 1.08, (.50,.42), (.535,.465))`, top edge pinned, drifting toward her face and the lamp side | 1.4%/s: you can see it, it stays gentle. The welling eyes get bigger as they fill |
| 58.27 to 58.53 | 8-frame crossfade | | Lips are already at REST (58.23). Face to soft background reads like a focus pull to what is behind her |
| 58.4 to 60.25 (30.0 to 31.85) | **Insert: the dark open door behind her**, a crop of CRY-A's soft background: lit lamp and the steel jug at left, the black doorway filling the right. Her stutter "b.. b.. be.." plays over it, off screen | **B. Push toward the doorway:** `cam(29.75, 32.1, 2.00, 2.25, (.79,.27), (.81,.26))` on CRY-A. The crop must stay right of x 0.53 (no cheek at the left edge; a few soft hair wisps are fine as a side-edge foreground) | Her call goes into the dark and nobody comes: the point of the scene ("the house never answers") in one picture. Jug and door together = the water she could not reach and the son who is not coming. Same side as CRY2 (door at right behind her), so no flip |
| 60.12 to 60.38 | 8-frame crossfade back to CRY2 | | Lands in the pause; lips at REST (60.2). Drop the 58.57 blink (it is off screen) |
| 60.25 to 62.8 (31.85 to 34.4) | CRY2: "Be..." then the eyes ROLL and both tears start down the cheeks | **C. The push to the word:** `cam(31.7, 34.4, 1.05, 1.12, (.52,.48), (.555,.445))`, eases out exactly as "..ta" starts | 2.7%/s, twice the speed of A: the build. It ends tightest while the tears run, so the thin tear lines read on a phone. Cap 1.12 (face about 70%): never tighter |
| 62.8 to 63.4 (34.4 to 35.0) | "..ta", tears finish (63.0) | **Still.** | The one moment the camera stops is the word. Stillness after motion is felt, stillness all along is not |
| 63.4 to 65.3 (35.0 to 36.9) | Lids half 63.4, closed 63.85, held | **D. Pull back:** `cam(35.0, 36.9, 1.12, 1.02, (.555,.445), (.50,.45))` | She gives up and the camera leaves her. Starts on the lids, not after |
| 65.0 to 65.33 (36.6 to 36.93) | 10-frame dissolve to END-WIDE (unchanged) | END-WIDE already pulls back 1.08 to 1.02 | Both shots pull back through the dissolve: one continuous move out of the room |

Result: something changes every 2 to 5 s (drift, insert, faster push, stop, pull), her face is on screen for the sob,
"bai.. bai..", "Be...ta", the tears and the eyes closing (5.5 s, then 4.75 s). No new drawings, audio unchanged.

## Considered and not used

- **Dead bell or plug insert:** already shown twice (bell hand, plug tilt); a third time is repetition, and it is the
  cause, not her feeling.
- **Her hand gripping the blanket (STR crop):** a still hand is no more alive than her still face, and the grip was
  already shot 11.
- **The door from N-MASTER:** works, but sharper and more literal, and shows the chair; CRY-A's door is drawn soft, so
  it reads as the background of her own shot.
- **Cutting CRY2 to CRY-A's face:** two different face drawings at the peak (the "two faces" problem the dip to black
  already fixes), and CRY-A's mouth plates all carry a tear, which breaks the dry-then-roll tear continuity.
- **Insert during "Be...ta":** never. The word and the tear stay on her face.

## Flags for Sourabh and the builder

- **Half-frame:** C ends at 1.12, face about 70% of the width, past the half-frame rule (the plan budgeted the cry at
  40 to 45%). Cap C at 1.08 to stay closer to the rule; the tears then read a little less.
- **Speed:** A (1.4%/s) is modest by necessity (the drawing has no spare room); in Option 1 the insert carries most of
  the "something happening". Shot 6 LOOK pushes much faster (1.02 to 1.30 in 2.5 s).
- **Insert sharpness:** z 2.0 on a 941 px plate is a 2.3x upscale of a background drawn soft. Check one frame at
  1080 before building it in; if it looks pixelated, a light blur (about 1.5 px) makes it read as focus.
- Film times are from +28.4 s and approximate; build in S4 local times.

## Option 2 (one new image): make the wider frame real

Outpaint CRY2-BASE: extend the canvas around the existing drawing (more pillow, bed rail, lamp and jug, door edge,
blanket), original pixels untouched, so the head and every eye, mouth and tear mask register at a fixed offset. Then
his own plan works: with the canvas about 1.4x wider, one push 1.00 to 1.30 (face about 45% to 58%, inside half-frame at the start) from 52.9 to 62.8,
still on "..ta", pull back 63.4 to 65.3, with or without the door insert. Cost: one Codex or ChatGPT image on a nearly
empty quota, offsets in `prep_s4.py`, and the seam checked at full size. Option 1 (above) needs no image.

If Sourabh wants no cut at all: keep A, C, the stop and D on CRY2 alone, with A running through 58.4 to 60.25 as
well (end it at 1.07 at 60.25, then C from 1.07). It moves, but it is still one picture for 12 s.
