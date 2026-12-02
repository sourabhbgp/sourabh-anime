# Shot 02 (1.70-5.53), plate S1-02a

## Fix round 3 (2026-12-02, Sourabh's note on v3)
- **The boy's face and hair are the approved plate S1-02a again** in every drawing: the eyes-down patch is gone from
  02 and his blink is the v2 plate-face blink (`p/boy-blink.png`, 4.10-4.20). Checked: in the face and hair box every
  drawing equals the plate (max diff 2) except that blink. Only his hand moves (bite 2.10-2.70, pick 4.60-5.53).
  The "eyes down" sections below no longer apply to shot 02.
- Everything else as v3 (lid, bully mouths, lean on "khaana jala").

Agent B. Fix round 2 (2026-12-02) after Sourabh's notes, `qa/S1-V2-TECH.md` and `qa/S1-V2-VISUAL.md`. Every dNN.png
is the approved plate with feathered patches; outside the mattes the pixels equal the plate (checked, max diff 0).
Tools: `s1anim/tools-b/` (specs.py = zones and timelines, build.py, comp.py; round 2: make_jobs9/10.py, make_r2a.py).

## What changed in round 2
- **The boy's eyes are DOWN on his food in every drawing** (`p/eyes-down.png` from `raw/downa.png`: lids lowered,
  pupils at the bottom, inner brows a touch up; gold right eye on picture left). His blink is redrawn on the
  eyes-down face (`raw/blinkd.png`) at 4.10-4.20.
- **The lid** lies flat on the desk left of his tin, on the checked cloth (`p/lid.png`), in every drawing.
- **Bully mouths 2 frames earlier, taller "aa"** (`raw/m-aa3a.png`: dark inside, upper teeth, lower lip down, one
  corner up, no laugh): "A" aa 3.233, "b" slight 3.433, "ey" ee 3.567, slight 3.767, closed 3.867 (pause),
  "te" ee 4.40, "ra" slight 4.50.
- **The lean on "khaana jala"**: L1 4.667 (aa), L2 4.80 (aa), L3 4.90 (slight; a small overshoot, head 76 px left vs
  the key's 56), then the lean key K (`raw/leanb.png`: head and shoulders toward the boy, head tilted to his tin, eyes
  on the burnt food) with mouth-only patches cut against it so his face and hair never change between mouths:
  "ja" aa 5.033, "l" slight 5.167, "la" aa 5.267, "hu" o 5.40 to the cut.
- Unchanged from round 1: the boy's bite 2.10-2.70 and the pick at the tin 4.60-5.53 (arm-only patches over one fill);
  bully blink 2.93-3.03.

## Weak
- "kyun hai" plays over shot 03 (his head soft in the foreground there), so the taller shapes cover "Abey", "khaa",
  "ja", "la" only.
- The forearms in L1 to L3 are each drawing's own; they match the plate closely but are not pixel-identical.
