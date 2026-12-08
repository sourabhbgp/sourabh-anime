# Mummy 30 v2: frames to change (list only, nothing edited yet)

Why: three blind judges did not read young Mummy (scene 2) as the same woman as Mummy 48 and 68. Sourabh approved
(2026-12-05): Mummy 48's braid and a younger, brighter version of her saree; face unchanged. Brief: `ART-R8-MUMMY30-BRIEF.md`.

**Gate:** ref `S0-mummy30v2` ("Mummy 30 v2", Studio Characters and places, gates S2) must be approved first. No frame
below is touched before that.

## The look change (every frame)

| Part | Now (MM-3) | v2 (from `S0-mummy30v2`) |
|---|---|---|
| Hair | messy clutcher bun, black hair clip, loose wisps | Mummy 48's ONE long thick braid, all black, from the nape over her RIGHT shoulder to the front, to the waist, small dark band; a few soft wisps at the temples; centre parting with sindoor |
| Clothes | blue flowered nightie + cream dupatta with a blue flower border | fresh rose pink cotton saree, deep red border, pleats at the front, pallu over her LEFT shoulder and down her back; deep red half-sleeve blouse |
| Wiping her wet hands | on the dupatta end | on the end of her saree pallu |
| Keep | face, expression, head angle, pose, hands, bangles, mangalsutra, sindoor, bindi, slippers, the room, the boy, light, framing |

Method: in-place edits on the approved frame (image 1 = the frame, image 2 = the approved `S0-mummy30v2`), "change only
her hair and clothes", then paste back only her region with one feathered mask so the room and the boy stay
pixel-identical (`reel-art`: same shot, one thing changes). Faces are not redrawn; where the face is in frame
(00a, 00b, 01c, 01d) the mask goes around the face.

## Approved frames that show young Mummy: 8

Left/right below: hers, then picture side.

| # | Frame | In r7? | What she shows | What changes |
|---|---|---|---|---|
| 1 | `S2-00a-up` | YES (walking shot, fades in on the empty plate) | three-quarter from behind, face in profile to the door at picture left, mid-stride, wiping hands on the dupatta | bun + clip -> braid: from behind we see the braid start at the nape and go over her RIGHT shoulder (the far side, away from camera), so only its top shows; dupatta -> pink pallu over her LEFT shoulder (near side) down her back, deep red border; nightie -> pink saree, pleats swinging with the stride; short sleeve -> deep red blouse sleeve; hands wipe the pallu end. Face kept |
| 2 | `S2-00b-up` | no (r7 drops it; approved, keep in step) | same camera, at the door, hand on the handle, profile | same as 00a-up: braid over the far (right) shoulder, pallu down the near side of her back, pink saree to the floor, deep red blouse; free hand holds the pallu end. Face kept |
| 3 | `S2-01c` | no (approved option, not in the build) | from the front, walking toward camera down the runner, wiping hands | braid over her RIGHT shoulder = picture LEFT, down her front to the waist; dupatta -> pallu over her LEFT shoulder (picture right), its end in her hands; nightie -> pink saree with deep red border, pleats; deep red blouse. Face kept |
| 4 | `S2-01d` | no (approved option, not in the build) | in-place edit of 01c, one step closer, right hand reaching to the latch | as 01c, and identical to the new 01c everywhere but the step and the arm (edit 01c first, then 01d from it) |
| 5 | `S2-02a` | YES (over her shoulder, the door, Beta on the step) | back of her head and her shoulder at the picture-left edge | clip bun -> the top of the braid at the nape, falling forward over her RIGHT shoulder (the shoulder in frame, nearest the door); dupatta and flowered nightie -> deep red blouse sleeve on the visible shoulder and the pink pallu with its deep red border down her back. Beta and the door untouched |
| 6 | `S2-02b` | YES (only his face changes from 02a) | same as 02a | exactly the same edit as 02a (paste the new 02a's Mummy region onto 02b: her pixels must be identical in both) |
| 7 | `S2-02c` | YES (he jumps at her, her arms come forward) | back of her head at picture left, both forearms reaching | bun + clip -> braid from the nape over her right shoulder; dupatta -> pink pallu down her back; flowered sleeve -> deep red blouse sleeve; bare forearms and bangles kept |
| 8 | `S2-02d` | YES (caught: his arms round her neck) | big back of her head, her back, her arms under him | bun + clip fills the top left now: becomes the back of her head with the neat parting and the braid starting at the nape, going over her RIGHT shoulder (picture right, under his arm, toward his side); dupatta over her left shoulder (picture left) -> the pink pallu with the deep red border down her back (same place, recoloured); flowered nightie on the back -> deep red blouse back and the pink saree below; mangalsutra beads at the nape kept. Boy untouched |

Edit order: 02a first (then copy to 02b), 02c, 02d, 00a-up (then 00b-up from it), 01c (then 01d). The four r7 frames
(00a-up, 02a, 02b, 02c, 02d) matter most; 00b-up, 01c, 01d keep the board consistent.

## Checked and NOT changing

- `S2-00-plate-up`, `S2-00-plate-up-48` (hook-to-S2 match cut and the time-lapse plate): empty room, no person.
- `S1-H9f*` (the hook's floor-face ending into the bloom): Mummy 68, not young Mummy.
- `S2-03a`, `S2-03b`, `S2-03-plate`: only the boy's arm and the bell switch.
- `S2-04`, `S2-04b`, `S2S3-b1`, `S2S3-b2`, `S2S3-b3`: shoes and his legs; no Mummy.
- Not approved, showing the OLD look (needs_approval, unused): `S2-00a`, `S2-00b`, `S2-01a`, `S2-01b`, `S2-01e`,
  `S2-01f`. Not edited; suggest he rejects or they are pruned, so the old look leaves the board.
- The ref `S0-mummy30` (MM-3, approved) still gates S2; once v2 is approved it can be taken off S2's gate.

## After the edits (build side)

Derived copies rebuild from the new frames: `video/s2/src/<id>.png` and `<id>-hd.png` for 00a-up, 00b-up, 01c, 01d,
02a, 02b, 02c, 02d (the r7 build reads `video/s2/src` through its SRCS list).

## Status 2026-12-05 (r8 art)

- Sourabh approved `S0-mummy30v2` in chat. It is NOT yet approved in Studio: the agent may not write a verdict in his
  name, so S2 stays gated until he presses A on "Mummy 30 v2" in Characters and places.
- Off the board (konte.json): the old ref `S0-mummy30` and the 6 old-look drafts S2-00a, S2-00b, S2-01a, S2-01b,
  S2-01e, S2-01f. Their files stay in `frames/` for the reel-close delete list.
- All 8 edits done, waiting in `work-r8-mummy30/out/<id>.png` (masks beside them). Codex edits (frame + S0-mummy30v2
  as refs; 02a, 02c, 02d needed a second braid pass), pasted back with one feathered mask per frame; everything
  outside the mask is pixel-identical to the approved frame; faces kept from the old frames (00a-up, 00b-up, 01c,
  01d); 02b = old 02b with 02a's changed pixels copied (identical). Not in the slots yet: S2 is gated. Once he approves
  the ref, copy each into `frames/<id>.png` (tmp + rename) and they show as v2, needs_approval.
- Sheet: `reviews/r8-mummy30.png` (old | new at 360 px, the 5 r7 frames first).
- Build copies to remake from the new frames (not done here): `video/s2/src/` S2-00a-up, S2-00b-up, S2-01c, S2-01d,
  S2-02a, S2-02b, S2-02c, S2-02d, each `.png` and `-hd.png` (16 files).
