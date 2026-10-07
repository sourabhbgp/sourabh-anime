# Card assets (CARD REWORK, 2026-10-06 night): made ONCE, reused in S4, S5, S7 (and S10 when it is built)

Director's note. Source of truth: the "CARD REWORK" block at the top of `../script-roman.txt`. Every card and print
face on screen is OUR composite layer on a BLANK drawn card or print, so the drawing is pixel-identical across scenes.
The art never draws a card face. Files go in `media/art/card/` (local, not in git); the code that makes them goes in
`video-p2/card/make_card.py` (in git). Paths: P1 = `projects/everyday-ai-mummy-birthday-hi/`, P2 = this project.

## The four assets

| Asset | File | How it is made | New ChatGPT images |
|---|---|---|---|
| OLD CARD (exact) | `card/card-old.png`, about 1380 x 1200 (aspect 1.15 : 1), RGBA | CODE, from `brand/characters/beta-class2-photo.png`. Perspective-rectify the card quad (hd px, builder re-measures: about TL 262,1088 / TR 1344,1210 / BR 1280,2176 / BL 90,2080) to a flat rectangle. The boy's two hands cover the left and right edge strips (blank paper only, the drawing is clear of them): repaint those strips with paper cloned from the card's own blank areas (seamless, same grain and tone). Keep the faint pencil band line near the top: it is in the photo. Nothing written. A second file `card-old-aged.png` adds 15 years: a faint yellow tint, softened corners, one soft crease. Use the aged one in the present (S4 sleeve, S5); the clean one only inside the flashback | 0 |
| NEW CARD (his copy) | `card/card-new.png`, same size and aspect | ONE ChatGPT edit (prompt below) from `card-old.png`: the same drawing, same layout, redrawn by a grown-up in sketch pens on the cream inside of a wedding card, a bit wobblier. Then CODE: levels matched to the old card's paper, cropped to the same rectangle. Part layers for the S5 montage: `card-new-sun.png`, `-heart.png`, `-boy.png`, `-mummy.png` (soft masks cut in code from `card-new.png`, grass split into the boy and Mummy layers by x). The BACK of the new card (seen in S7 when it faces away from us) is the drawn red-and-gold wedding-card print already in the S7 art: he cut through the whole card, so the piece's back is the wedding card's outside. No ribbon, no gift paper, no writing on either side | 1 |
| PRINT, front | `card/print-front.png` (2:3 print with a 4 percent white border) | CODE: `beta-class2-photo.png` cropped to 2:3 (1440 x 2160 from y 140: the hair to the grass all kept), saturation down 15 percent, a faint warm paper tint, soft matte sheen, white border. with `LETTER=0`; with `LETTER=1` the lettered P1 `s6-photo.png` instead (see the open question below) | 0 |
| PRINT, back | `card/print-back.png`, same size | CODE: off-white photo paper (light grain, a faint yellowed edge, no brand marks) plus her handwriting in two lines: "Mera Sourabh, Class 2." / "Pehla card." Gaegu 700 (`video/assets/fonts/gaegu-700.ttf`, the same hand as her "Sourabh" box label and the "Class 1" / "Class 3" slips), ball-pen blue #23367A at 92 percent, multiply, a 2 degree natural tilt, each line about 70 percent of the print width, a tiny ink jitter per letter (fixed seed). Latin only | 0 |

Total NEW ChatGPT images for the assets: 1.

### The one asset prompt (edits chat, Sourabh's Chrome; upload `card-old.png`)

> Redraw this exact children's crayon drawing as if a grown-up copied it tonight with sketch pens (felt-tip markers) on
> the plain cream inside page of an old Indian wedding card. SAME layout and SAME sizes, element for element: the yellow
> sun with rays at the upper left, the red heart in the middle, the little boy in a white school shirt, blue tie and
> blue shorts holding hands with his Mummy in a pink saree with her hair in a bun and a red bindi, green grass along the
> bottom. Sketch-pen lines: smoother and more even than crayon, solid colour, a little shaky and wobblier than the
> original, slightly uneven proportions, as an adult who has not drawn in years copies a child's picture. Flat, straight
> on, the page fills the whole image edge to edge, cream paper, no border, no fold, no shadows, no hands. Absolutely no
> text, letters or numbers anywhere. Output the same aspect ratio as the uploaded image.

Gate: lay `card-new.png` beside `card-old.png` at full size. Every element in the same place (within about 3 percent),
the new one visibly a copy (wobblier, marker not crayon), no text, cream not white. Two tries, then pick the closer one.

## Where each asset is used (every quad measured on the hd panel by the builder, recorded in `media/art/ART-MAP.md` under "Card rework")

| Asset | S4 v5 | S5 v2 | S7 v4 | S10 |
|---|---|---|---|---|
| OLD CARD (aged) | under the print in its clear sleeve in `p2s4-ins-photo-noslip` (+ sleeve sheen); the flat sheet in his hand in `p2s4-face` and `p2s4-face-mouth` (front toward us, where the quad is over about 120 px) | over the card in the camera view (`media/runs/2026-10-06-camera-things.png` inside our phone UI); propped at the LEFT in `p2s5-copy`, `p2s5-copy-b`, `p2s5-side` | none | none |
| OLD CARD (clean) | inside the flashback only if a card front shows (it does not in the planned panels: the card faces Mummy or her chest) | none | none | none |
| NEW CARD | none | `p2s5-copy` (sun, then + heart), `p2s5-copy-b` (+ boy, then + Mummy), `p2s5-side` (complete, at the RIGHT) | `p2s7-pov-him` (on his chest), `p2s7-pov-card`, `p2s7-pov-thumb` (thumb layer on top), `p2s7-pov-grin` (on his chest) | (when built) beside her phone; lock screen unchanged (Sourabh, 2026-10-06), lettering per the toggle below |
| PRINT front | `p2s4-ins-photo-noslip` (in his hands), `p2s4-print` (the push into the grin), and the full-frame "click" frame (the photo itself, B/W) | none | none | none |
| PRINT back | `p2s4-print-back` | none | none | none |

Lighting per use: multiply by the panel's light (warm lamp in his room and her doorway, cool blue on the camera view
edges), match the paper black and white points to the panel, a 1 px soft edge. Hands drawn over a card in the art are
masked out of the art and laid ON TOP of the composite (as S7 v3 `pov-thumb`).

## OPEN QUESTION for Sourabh, asked before anything is built: the lettering

S1's lock screen, and part 1 (already posted, 2.3M views), show P1 `s6-photo.png`, whose card carries "Happy Birthday
Mummy" in red crayon. The CARD REWORK says the photo's card has no writing; that is true of `beta-class2-photo.png` (the
base art) but NOT of the photo viewers have seen. Do not re-render the approved S1 on a default. Instead every card and
print face is a composite, so the lettering is a CODE TOGGLE in `make_card.py`:
- `LETTER=1` (matches part 1 and S1 as they are): P1's crayon lettering recipe (`video-v8/s6/make_photo.py`, red #DE2424,
  the child's jitter, fixed seed) baked on the print front (or simply use `s6-photo.png` for it), on the old card's top
  band, and a wobblier sketch-pen copy of the same words on the new card's band (his hand, same seed with more jitter).
  S1 and S10 stay untouched.
- `LETTER=0` (the rework as written): no words anywhere; S1's `PHOTO` (`video-p2/s1/make_s1.py` line 123) must then be
  pointed at the unlettered photo and S1 re-rendered (code only), and part 1 will differ by that one line.
The art, grids and edits are identical either way (every face is blank in the art); his answer only flips the flag before
the composites are baked. Ask him with both side by side (the print, the old card, the new card), not in words.

## Image count, all four plans

| Plan | Grids (4 panels each) | Single edits | Mouth grids | Asset edits | ChatGPT images |
|---|---|---|---|---|---|
| CARD assets | 0 | 0 | 0 | 1 | 1 |
| S4 v5 | 1 (grid R) | 1 | 0 | 0 | 2 |
| S5 v2 | 1 (grid S, shared with S4) | 3 | 0 | 0 | 4 |
| S7 v4 | 1 (grid U) | 12 | 1 | 0 | 14 |
| **Total** | **3** | **16** | **1** | **1** | **21** |

Batching (ChatGPT Plus daily image cap was hit on 2026-10-06): day 1 = the card asset, grid R, grid S and the S4/S5
edits (7 images); then S4 is built and gated; day 2 = grid U and the S7 edits and mouth grid (14). Fresh art chat per
batch, 3 tries per image at most.

## What S5's new length and S4's new voice change downstream

- `video-p2/s5/music.py`: GPT, END and MONT are hard-coded to the v1 voice (7.40, 13.40, `T("c")`). Set them from the
  v2 file: ChatGPT from file 6.46, speech ends 14.07, montage starts at the shot `cut`. LEAD 1.30. End levels stay
  piano +1 dB, strings -1 dB, so S7's music start needs no change.
- `video-p2/s7/music.py`: `S5_RENDER` points at `s5-v1.mp4`; change to `s5-v2.mp4` (S5 length about 20.55 s, was
  21.13). S4's length (now about 23.30, was 16.20) is read from `make_s4.py --dur`, so the file positions follow by
  themselves; check the printed "from file" positions moved by +7.10 - 0.58 = +6.52 s against today's S7 continuation.
- `video-p2/s5/music.py` and `s4/music.py` read `make_s4.py --dur` / `make_s3.py --dur`: automatic.
- `video-p2/s4/music.py`: its EASE times (RISE, IDEA) are S4 v4 times; rewrite them to the v5 table (in the S4 plan)
  and add the duck under the inner voice.
- New join script `video-p2/join_s1_s7.sh` (edit in place): renders `s4-v5`, `s5-v2`, `s7-v5`; `D5V` from `s5-v2.mp4`,
  `D7V` from `s7-v5.mp4`; S4 now has a voice, so its stem is `s4/voice.wav + s4/foley.wav` (today it adds only
  `s4/foley.wav`); keep the 5 ms S5/S7 crossfade (re-check S5's `music-join.wav` zero pad). If S1 is re-rendered for the
  lock screen, `s1-v8`. `join_s1_s5.sh` and `join_s1_s4.sh` are superseded: delete them once the new join is checked.

## DECIDED (me, 2026-10-06 night, after checking S1 v8's lock-screen frame)
- Lettering: LETTER=1. The posted part 1 and S1's lock screen show "Happy Birthday Mummy" on the card (P1 `s6-photo.png`),
  so the old card, the print and the new card all carry P1's crayon lettering. The script's "no writing" meant no extra
  writing (no inside text, no signature, no "2-B").
- S7 "Happy birthday... Mummy": keep the APPROVED staging (the whole line over HER face, as in v3/v4); use the plan's
  fallback, not the new his-face staging.
