# Director brief: restage the Hook's fall (Darwaza): she trips and hits the WALL

You are the director. Worker agent: never call the advisor. Do not draw images.

## Sourabh's note (2026-11-22, on H-04)
"The head and hand do not look okay. I think it's better if she hits some wall than falls. We can show her head
hitting. Can you build some reference? We can change the room or something, but that reference is important.
Maybe something is on the floor that made her hit the wall, then her head hits the wall, something around it."
Earlier notes that still hold: the fall must SHOW her forehead hitting (it sets up her head injury and the later
delusion); no blood, a red bump/bruise; she is truly old (approved `frames/S0-mummy-old.png`), sad and hopeless
before the bell; the house is lived in and a little messy; it is a careless, excited run.

## Read first
`projects/darwaza-hi/script-roman.txt` (H and S3: the floor frame returns in S3 for about 11 s with the courier's
feet and the light under the door changing), `board/konte.json` (H cuts and S3 cuts), `board/DETAILS.md`,
`board/H-PLAN.md`, `board/S3-PLAN.md`, the approved frames in `board/frames/` (S0-hall-evening, S0-hall-floor,
H-01a/b, H-02a). Skills: `reel-direction`, `continuity-check`, `hand-action`, `reel-expression`.

## What to design
1. What trips her. My suggestion (judge it): one of HIS unopened parcels, left on the floor near the door, catches
   her foot: his gifts in place of himself are what bring her down. Or another real, simple cause if better.
2. The impact: she pitches forward and her FOREHEAD strikes the wall (or the door frame edge) beside the front door,
   under the bell box, readable at phone size, without being gory or comic. 2 to 3 drawings, timed to the existing
   audio as far as possible (run 3.02 to 3.27, slip mark 3.50 becomes the trip, impact about 3.64 to 4.08).
3. The new held frame (replaces H-04 and is reused in S3 for about 11 s): she lies slumped at the foot of that wall,
   head against it, the bump visible, the parcel she tripped on beside her, her glasses fallen, and the door with the
   strip of light under it (and in S3 the courier's feet) close and readable. Decide the camera so the hand and head
   look right (Sourabh disliked the hand and head in H-04: no big blurred cheek in the corner).
4. Whether a new place ref is needed (for example the wall and door corner from a low angle, a state edit of the
   approved hall): define it as an S0-REF panel; we may change the room around the door if needed.

## What to write (in `projects/darwaza-hi/board/`)
- In `konte.json`: keep H-01 and H-02a; replace H-02b, H-03, H-04 with the new cuts/panels (new ids, e.g. H-02c,
  H-03c, H-05; never reuse an id with a different picture), and point S3's floor-frame cut to the new held frame.
  Add any new S0-REF panel with `"scenes": ["H", "S3"]`.
- `H-FALL-PLAN.md`: the new fall in plain short lines (what we see, camera, how long), what trips her, the new ref.
- Update `DETAILS.md` (where the parcel lies, where she hits, how she lies).
No em-dashes, no Devanagari. Reply with one line: the cuts, panels, refs, and what trips her.
