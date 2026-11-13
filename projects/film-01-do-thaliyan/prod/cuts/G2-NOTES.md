# G2 (night door): S1-01, S1-02, S1-17, S1-18a, S1-18b, S1-19, S1-20, S1-21

All eight rendered to `render/cuts/<cut>.mp4` (1920x1080, 24 fps, silent). Comps: `video/s1-prod/<cut>/` (built by
`prod/cuts/<cut>/build.py` through the shared `prod/cuts/g2/comp.py` and `lib.py`; run with `prod/cuts/g2/py <script>
[--render]`). Check strips: `prod/cuts/<cut>/chk/`. NOT yet through the independent checker; I stepped the strips myself.

Codex: 67 images, quota 6.0% before, 9.0% after. ChatGPT: 2 GIFs (S1-17 guide), chat
https://chatgpt.com/c/6af64474-7658-83ec-b11a-f919e17c4981 (tabs closed).

## Shared method
- Plate = the approved master upscaled 2x (Real-ESRGAN), never redrawn, one flat picture, slow centred push or pull. No parallax.
- Amma is drawn on a CROP of the master where she would be too small (`g2/plates/gen-*.png`: D01 = DOOR-N 1.5x, LC = LOW-N
  2x, W = WIDE-N 1.6x), then placed back on the master at the crop's place. Sharper figure, plate untouched.
- Every drawing is registered on the plate by whole-image shift (under 1 px in all used drawings) and colour-matched.
- Doorway cuts (S1-01, S1-19, S1-18a): the door opening is one fixed clip shape; everything inside it comes from the drawing.
- Kit: bulb glow, moths, dust, steam from the S1-06 pilot. No hem or hair movement (no wind).

## Per cut
| Cut | Length | Images used | Moving parts and method | Timings (frames) |
|---|---|---|---|---|
| S1-01 | 3.0 s, 72 f | K01 (Amma, both plates, door open), leaf L1 L2 L3 L4 L5 (in-place edits of K01) | Door leaf: 5 drawn states inside the fixed doorway clip. Floor light, steam on both plates, glow, 2 moths, dust: kit. Breath on Amma from 1.6 s (content moves under the fixed clip). Push 1.00 to 1.06 | Closed 0 to 21. L1 22, L2 24, L3 26, L4 28, L5 31. Amma on the threshold 36 to 71 |
| S1-02 | 3.5 s, 84 f | B02 (base, eyes on the plates), eye-look (tight eye crop edit), sink A, S1, S2 | Head locked: eyes lift = eye-only patch, hard swap. Sink = 3 whole-figure drawings; the WHOLE Amma layer slides between and after them. Steam leaves with the plates. Framed on the LC crop (board framing), push 1.03 to 1.11 inside it | Eyes down 0 to 30. Lift at 31. Sink A 55, S1 61, S2 67, S2 sliding down to 83 |
| S1-17 | 4.5 s, 108 f | K17b (seated) + F02 to F32 (31 in-place edits, pose from the GIF frames) | GIF approach: 32 drawings, one cel each (matte by rembg isnet-anime, open source). Whole cel scaled about the feet so standing height = 0.93 of the door. Walk drawings placed on one floor line, 2 small steps. Soft floor shadow in code. Push 1.00 to 1.06 | Seated 0 to 13. Rise F02 to F17 over 14 to 71 (holds 5,5,4,4,4,4,4,3,3,3,3,3,3,3,3,4). Turn and steps F18 to F32 over 72 to 107 (2 to 3 f each) |
| S1-18a | 2.0 s, 48 f | P18a (back), turn-1, turn-2, turn-3, P18a-turn (profile) | Body quarter turn = 5 whole-figure drawings (doorway taken whole from each). Breath. Push 1.00 to 1.05 | Back 0 to 18. Turn 19, 24, 29, profile from 34 |
| S1-18b | 1.6 s, 39 f | B18b (close-up base), eye-half, eye-shut (tight eye crop edits) | Head locked; blink = eye-only patches, hard swaps. Background = LC crop of LOW-N, blurred. Breath. Push 1.035 to 1.085 | Blink half 22, shut 23 and 24, half 25 |
| S1-19 | 3.2 s, 77 f | K19, close C1 to C6, SHUT19 | 8 drawn states inside the fixed doorway clip. Floor light wedge dies with the gap: the plate's own floor relit and faded in (light only, nothing drawn swapped). Glow, moths, dust. Creep 1.00 to 1.02 | Hand on the edge 0 to 9. C1 10, C2 16, C3 21, C4 26, C5 31, C6 38. Shut from 48 |
| S1-20 | 1.5 s, 36 f | CH20 (chain drawn on the master) | Chain = its own whole layer cut from CH20, the WHOLE layer swings about its ring (6 degrees, damped). Crack of light painted dark in code (straight band) in 2 f. Creep 1.00 to 1.02 | Shut 0 to 16. Crack half 17, dark 19. Chain swings 17 to about 30 |
| S1-21 | 3.0 s, 72 f | none | Pull 1.15 to 1.00, bulb glow, 2 moth specks | One hold |

## Not used (kept in the folders, can be deleted)
- S1-01 leaf L1b, L4b: room tint differs, would flash. S1-02 sink B, S3, S4: they re-framed the doorway behind her.
- S1-17 K17 (first seated key, too big), EMPTY17 (background test for difference mattes), `gif/G*.png`, `guides.py` (cut-out guides, replaced by `guides2.py`).

## Open issues (honest)
1. **Deviations from the plan's method:** S1-20 chain is one drawing turned as a whole layer, not 3 drawn swing states. S1-20 bolted state is code, not an image. S1-21 has no swaying bamboo layer (no foreground sprite exists; the bamboo is in the plate). S1-17 uses 32 drawings, not 10. S1-01 has 5 leaf drawings, not 7.
2. **S1-02 framing** is a 2x crop of LOW-N (to match the board's medium shot), so the wall behind her is softer than in S1-18a. Amma here is drawn about 1.4x her size in S1-18a (same camera, 50 s apart).
3. **S1-02 sink:** the last 17 frames are one drawing sliding down and left (no further pose). S1 to S2 is a visible pose jump (she leans in and gets bigger).
4. **S1-17 end place:** she stops in front of the door's left jamb, turned into the doorway, not inside the opening (board P4 has her at the right jamb, hand on the frame). The 2 steps were stretched to half a mat length, so the planted foot slides a little.
5. **S1-17 drawn shadows are gone** (matting drops them); only a soft code shadow at her feet. Small saree-print boil between drawings, as in the GIF test.
6. **Size against the door differs by camera:** 0.75 of the door in S1-01 (DOOR-N), 0.93 in S1-17 and S1-19 (WIDE-N, where the master's door is small against the mats).
7. **S1-01 door physics:** the leaf swings in front of her although she stands just inside the sill; in the last leaf state the right plate sits in front of the leaf. Passes in 5 frames.
8. **S1-01 steam** only starts when she is fully revealed (frame 33). No breath in S1-17 and S1-19 (she moves throughout).
9. **S1-18b is 39 frames** (1.6 s is 38.4 frames). Trim one frame in assembly if needed.
10. **S1-19:** room darkness differs a little between the closing drawings (inside the doorway only).
11. Cut-to-cut dissolves (into S1-21) are left to assembly; each MP4 is the full cut.
12. rembg downloaded its isnet-anime model (176 MB, to `~/.u2net`) for S1-17.

## Fix round 1 (after `check-G2.md`, 2026-11-13)

All 9 failed items fixed; S1-01, S1-02, S1-17, S1-18a, S1-18b, S1-19 re-rendered. NOT yet re-checked by the independent
checker. 12 more Codex images (79 in total), quota now 10.0%. Frame counts: 72, 84, 108, 48, 38, 77, 36, 72.

| # | Cut | Fix | Images |
|---|---|---|---|
| 1 | S1-17 | The clipping came from two hard boxes in the matte (a top limit and a bulb box). Removed. The bulb beside her head and the mat under her feet are now taken out only where the drawing equals the empty drawing (EMPTY17). Stepped f72 to f107: no cut edges | 0 |
| 2 | S1-17 | F22 and F23 redrawn (`F22n`, `F23n`): the one plate is in front of her, nothing at picture left | 2 |
| 3 | S1-17 | From F22 the whole layer is carried right and, from F27, up to the sill and 4.5% smaller: the last frame has her in the door opening (centre of the opening, feet at the sill) | 0 |
| 4 | S1-18a, S1-18b | Plate stays at picture RIGHT. S1-18a redrawn: `P18aR` (plate on her right hand), `P18aR-turn`, `turnR-1/2/3`. S1-18b: no redraw; the close-up is framed above the plate (push 1.14 to 1.19), so no plate is in frame; the head and blink are the approved drawings. Now 38 frames | 5 |
| 5 | S1-01 | L2, L3, L4 redrawn (`leafn-L2/3/4`): the leaf is inside the room BEHIND her, free edge shorter than the hinge edge, its foot above the sill, never over the verandah. L1 and L5 kept | 3 |
| 6 | S1-02 | The sink is one registered figure: `sinkn-N1`, `sinkn-N2` are in-place edits of B02 at the same scale (head width 1.02 and 1.03 of the base, same place). One eased head path; each drawing takes over when the path reaches its own height (B02 to f67, N1 f68, N2 f72), the whole layer riding the path downward | 2 |
| 7 | S1-02 | Mattes are the figure only (rembg isnet-anime) for B02, N1, N2: jambs, wall and room dark are the LOW-N plate in every frame | 0 |
| 8 | S1-02 | Eye patch kept. Looked at f31 at 3x: both irises sit at the picture-LEFT end of each eye with the white at picture right, so the gaze is to picture LEFT (the mats), as decided. If the checker still reads it as right, the patch needs a redraw with the head turned more | 0 |
| 9 | S1-19 | SHUT19 registered on C6's rail and ring and tone-matched to C6 on the door planks; no step at f48 | 0 |

Also: S1-17 moths moved up beside the bulb (they crossed her hair).

Still open after this round: S1-01 room tint varies a little across the leaf drawings (inside the doorway only); S1-02
sink is 3 poses on one path (the first 12 frames are the base drawing sliding); S1-17 the two steps are stretched to
reach the opening, so the planted foot slides; S1-18b shows no plate at all; the size against the door still differs by
camera (0.75 DOOR-N, 0.93 WIDE-N). Unused drawings from both rounds are still in the folders.

## Fix round 2 (after the re-check in `check-G2.md`, 2026-11-13)

Both new Q10 items fixed in the mattes only, no new images. S1-17 and S1-18a re-rendered (108 and 48 frames). NOT yet
re-checked by the independent checker; I looked at the feet and floor at 1:1 or larger.

| # | Cut | Fix |
|---|---|---|
| R1 | S1-17 | The last walk drawings (F28 to F31) drop everything under the feet that matches the empty drawing (stricter threshold) and, on F30 and F31, the dark mat-border patch between the feet. F32 is no longer used: its feet stand on a drawn piece of mat that could not be cut away without losing the feet. F31 is now the last drawing, placed at the end of the path (in the door opening, feet at the sill) and held 5 frames (f103 to f107) as she stops in the doorway. Only the soft code shadow is under her |
| R2 | S1-18a | The difference matte on the floor below the sill is removed; the doorway clip was extended 7 px down so her feet stay whole. The floor outside the doorway is the plate's in every frame |

Still open: S1-17 now ends on a 5-frame hold of one drawing (31 drawings in the shot, not 32).
