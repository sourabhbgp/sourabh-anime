# Art brief: reel five, S1 (the reveal), 2026-10-12

**REQUIRED first:** load the `reel-art` skill (`.claude/skills/reel-art/SKILL.md`) and follow it exactly. Never upload an
image that contains a mistake. Pose in words. Characters at most about half the frame. Faces match the voice.
Story and sound: `SCENES.md` (S1). Voice timing: `media/voice/s1-timing.json` (S1 is 9.38 s).

## Characters and outfits (state list, put the relevant lines in every prompt)

- **BETA:** the Beta of `brand/characters/mummy-beta-sheet.png` (same face, messy curly hair) but drawn as **19 to 20**:
  leaner, fresher face, clean-shaven. Wearing a NEW **mustard cotton kurta two sizes too big**: hem just below his knees,
  sleeves covering his fingers to the tips, shoulder seams sliding halfway down his upper arms, loose at the chest. Under
  it light grey track pants, white sports shoes. No phone in hand in S1.
- **MUMMY:** the Mummy of the same sheet (early 50s, neat bun, bindi, salwar kurta with green dupatta), going-out look,
  a small handbag on her shoulder. In S1 she holds two folded kurtas in clear plastic packets against her chest with
  her LEFT arm; right hand free (gestures).
- No tears, no sad faces: S1 is comic. Beta = deadpan, long-suffering (flat eyes, flat mouth, one eyebrow slightly up).
  Mummy = delighted, proud (big smile, eyebrows up, eyes bright).

## The place (one location for the whole reel)

A busy middle-class readymade clothes shop on a market road in a North Indian town, evening rush, Navratri, two days
before Dussehra. Front open to the street (scooters, a cycle rickshaw, festive string lights across the road, a lit Durga
pandal gate far away). Inside: wooden shelves of kurtas in plastic packets, a counter with marigold garlands, a small
framed Durga Maa photo with a garland and an incense stick on the wall behind the counter, a "Navratri Dussehra Sale"
banner area (leave it BLANK: we letter it ourselves), a shop boy on a stool, two or three other customers in the
background. A trial room with a maroon curtain on a rod with metal rings; TWO tall mirrors side by side next to it.
Warm tube lights and festive yellow bulbs. NO Ravan anywhere. No readable text, no logos.

## S1 shots (about 9.4 s)

| Shot | Time | Panel | What we see | Sound and line |
|---|---|---|---|---|
| 1 | 0 to 1.5 s | **P1 low insert** | Low angle at the trial room: the maroon curtain just pulled open (rings bunched to one side), Beta's white sports shoes and grey track pants, the mustard kurta hem far too long just below his knees, the empty sleeve tips hanging into frame. His face NOT in frame. Shop floor and background shelves visible. The camera tilts up a little (within 1.10x) then cuts to shot 2 | curtain SRRRK |
| 2 | 1.5 to 5.4 s | **P2 Mummy talking** | Medium-wide: Mummy standing about 1.5 m outside the trial room, packets in her left arm, right hand open toward him in delight, big proud smile, mouth CLOSED (for lip flap). Beta visible at the edge or behind in the curtain gap (partly). Shop around her. She is about half the frame height | "Ekdum fit, beta! Dussehra pe yahi pehenna." |
| 3 | 5.8 to 8.7 s | **P3 Beta talking** | Medium-wide, head to knees: Beta in the curtain gap, full oversized kurta readable, arms slightly out from his sides so the empty sleeves hang past his hands, deadpan face, mouth CLOSED. Mirrors beside him, shop behind. About half the frame height | "Fit toh hai, Mummy. Bas pata nahi kisko." |
| 4 | 8.7 to 9.4 s | **P4 two-shot** | Wide: both in one frame, the trial room and the two mirrors, the shop and the open street front with lights behind. Mummy beaming at him, Beta deadpan looking at her. Sets the geography for S2 | scooter horn in the pause |

## Image plan (count first; two tabs at once where there is no dependency)

| # | Item | Full or small | Depends on | Uploads (and why mistake-free) | Packed into |
|---|---|---|---|---|---|
| A | Shop location sheet: 4 character-free views (wide to the trial room and mirrors; toward the open street front; the counter with the Durga photo; low angle at the trial-room curtain) | 4 full | none | none (text prompt) | 2x2 grid, image A |
| B | Costume sheet: Beta at 19 in the oversized mustard kurta (front, arms out to the sides, side view) plus Mummy in her S1 look holding the two packets | 4 full | none | `brand/characters/mummy-beta-sheet.png` (the approved sheet) | 2x2 grid, image B |
| C | S1 panels P1 to P4 | 4 full | A, B | the A view needed + the B costume (both checked first) | 2x2 grid, image C |
| D | Mouth sets: Mummy P2 face and Beta P3 face, 4 states each (closed, slightly open, open, wide) in their moods | 8 small | C | `face-1024.png` crops from P2 and P3 made by `scripts/align_mouths.py crop` (checked: correct faces) | one 4x2 grid, image D |

Total: 4 images (A and B in parallel tabs). Any fixes: batched into one grid, never one per image.

## Account, chat, saving

- A NEW ChatGPT chat for this reel in Sourabh's Chrome. Confirm the account shown bottom left is Sourabh Kumar (Plus).
  Record the chat link in `media/art/ART-MAP.md`.
- Save with fetch + `<a download>` after the new image's alt appears; move into `media/art/`; crop with
  `.venv-parler/bin/python scripts/crop_grid.py`; upscale with `scripts/upscale_art.sh`. Copy the shop sheet and the
  costume sheet to `brand/characters/` (new reusable sheets) and add a line to its README.
- Write ART-MAP.md: grid slot to panel, and one line per panel: who holds what, how, pass/fail on the skill's checks.
- Make a contact sheet of P1 to P4 at full size for Sourabh.
