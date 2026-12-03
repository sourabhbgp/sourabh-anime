# Shot 04 (7.20-15.27), plates S2-04a + S2-04b (Agent B, 2026-12-02)

52 drawings, 68 seq entries (`table.md` lists every entry and which state each kid is in). Tools:
`s2anim/tools-b/build04.py` (states, mattes, timeline, compose), `lib.py`, `crops.py`. Codex jobs: `jobs1.json`.

## The base: the boy's food fixed first
`tools-b/base04.png` = S2-04a with `p/food.png`: his round dish is now his rectangular dull steel dabba with BLACK
burnt food on the red checked gamchha, the lid flat on the cloth to its LEFT (Codex in-place edit of a 300x200 crop,
image 2 = S2-02a's real dabba; threshold matte, his head, hair and hands untouched). Every drawing is built on this
base; S2-04b is used only inside the kids' mattes, so his desk is the same in every frame and the boy never moves.
`tools-b/plate04b-food.png` = S2-04b with the same fix, if the lead needs a fixed 04b plate for a fallback.

## How it is built
- 11 figures, each with ONE fixed feathered matte (the union of all its states' differences from the base inside its
  zone): K1 curly boy and K2 beside him (back right), K3 white-bow girl, KID2 (head only: his body and point never
  change), K5 middle-right boy, K6 turban boy, K7 boy second desk left, K8 braid-and-glasses girl, K9 hairband girl,
  K10 red-bow girl, the BULLY (head and shoulders; the boy and his food stay outside his zone). One matte per figure
  means no ghost of another state when a figure changes drawing; outside the mattes every drawing equals the base
  (asserted, max diff 1). No rectangles: the mattes follow the figures.
- States per figure: A = 04a (base), mid = the halfway turn (Codex in-between of the 04a and 04b crops, `raw/Lmid-a`,
  `raw/Rmid-a`), B = 04b, roar = alternate laugh drawing (head dips, mouth a bit smaller, eyes open: `raw/Lroar`,
  `raw/Rroar`, `raw/bully-roar`), settle = closed mouths, smirks and stares (`raw/Lsettle`, `raw/Rsettle`,
  `raw/bully-settle`), KID2 small mouths (`raw/kid2-closed`, `raw/kid2-slight`). Codex crops are registered, colour
  matched (outside the kid zones) and sharpness matched to the plate before use. All changes sit on a 2-frame grid
  from 7.2, so every drawing holds 2 frames or more.

## Timeline
- 7.20-7.60 hold 04a (KID2's mouth moves).
- Turn waves (each kid: 04a, mid for 4 frames, 04b): right column K6 7.60, K5 7.67, K2 7.77, K1 7.83; middle
  K3 8.00 (her arm rises to the point through the mid), K8 8.13, K7 8.30; left column K9 8.50, K10 8.73.
- Bully: grin (plate) to 8.70, in-between 8.70, laugh (04b) 8.83.
- Roar 9.0-11.4: K6, K9, K10, K1, K2 and the bully alternate their laugh and roar drawings every 4 or 5 frames, each
  on its own phase; the rest hold 04b. KID2 alternates his shout (plate) and his laugh every 4 frames.
- Settle, wave A from 12.0: K1, K6, KID2, K10, K2 (staggered 2 frames); wave B from 13.5: K3, K9, bully, K8, K5, K7.
  From 13.83 everyone is still, mouths closed, staring at him, to the cut.

## KID2 lip chart ("(Iska kha)ana / phir jal gaya!" then the laugh)
| from | shape |
|---|---|
| 7.200 | open shout (plate) "kha-" |
| 7.333 | slight |
| 7.400 | open "-na" |
| 7.500 | closed grin (buck teeth over the lip) |
| 7.667 | slight "ph" |
| 7.733 | open "-ir jal" |
| 7.900 | slight "l" |
| 7.967 | open "ga" |
| 8.133 | slight |
| 8.200 | open "-ya" |
| 8.400 | closed grin |
| 8.567 / 8.700 / 8.800 | laugh (04b) / closed / laugh |
| 9.1-11.4 | shout and laugh alternate (the roar) |
| 12.1 | closed grin, held |

## Weak
- Codex's mid and roar drawings redraw each kid a little (hair strands, shirt folds): inside the matte the kid boils
  slightly at each change; at phone size it reads as the laugh moving. Background boil is kept out by the threshold
  mattes, but the matte edge carries a few pixels of each state's own background.
- KID2's own Codex roar moved his head 6 px, so his roar is his plate shout and his 04b laugh alternating instead.
- The settle drawings change each kid's face a little more than the mouth (a slightly different smirk and head);
  it is a single change per kid inside its wave, not a flicker.
- The bully laugh (04b) is softer than the plate; his in-between was sharpness matched down to the plate.
