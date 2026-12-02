# Shot 04 (11.77-15.47), plate S1-04a

## Fix round 3 (2026-12-02, after the v3 review)
- **Eyes on the boy**: every drawing has `p/eyesL.png` (`raw/eyesLb.png`: pupils in the picture-left corners and a
  little down, lids half down, smug); head locked (eye-zone patch only). The blink goes straight from these
  half-lidded eyes to closed (12.00-12.17); the half-lid drawings are dropped.
- **The off-model O on "Toh" (and its cheek mark) is gone**: 12.30 uses the medium open "aa".
- **No bared-teeth grimace**: "kaar" 14.80 and "ga" 15.23 use a relaxed smug open smirk (`raw/smirka.png`, corners
  up, dark inside, thin line of upper teeth).

Agent B. Fix round 2 (2026-12-02). Every dNN.png = the plate with feathered patches, then the focus blur (below).
Outside the mattes the pixels equal the blurred plate (max diff 5, only where the blur spreads the torn-paratha patch
edge). Tools: `s1anim/tools-b/` (specs.py, build.py, comp.py, post.py).

## What changed in round 2
- **Sneer instead of O mouths**: the one small O stays on "Toh" (12.30) only. "mu" 12.97, "hut" 14.40, "ho" 15.07 and
  the last frames are a small one-sided sneer (`raw/sneer2a.png`: teeth strip on one side, corner up); "kaar" 14.80
  and "ga" 15.23 are the wide smug sneer (`raw/sneera.png`: lips pulled to one side, corner high, upper teeth).
- **The foreground boy is soft like a focus blur** in every drawing (`post.py` post04: head and shirt sigma 3.2, hand
  and tin sigma 1.4, feathered polygons; the bully stays sharp). His nose highlight is pixel-locked across all
  drawings (only the blink patch touches his face) and now soft.
- **The torn-corner paratha**: the top paratha in his tin has one ragged torn corner (`raw/torna.png`), every drawing.
- Kept from round 1: bully smug blink 11.93-12.20; boy blink 14.03-14.13; the rest of the mouth chart.

## Weak
- The "Toh" O is still a small pursed round mouth (the brief allows one).
