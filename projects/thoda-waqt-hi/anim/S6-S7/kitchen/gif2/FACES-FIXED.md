# S7 kitchen gif2: face merge fixed (worker kgif2, 2026-11-17)
Zoom strip (4x, every distinct face state used): `faces-zoom.png`. Preview re-exported: `../kitchen-gif2-preview.mp4`.
Code: `faces2.py` (installed by build_gif2.py after lips.py).
Cause: each mouth state was pasted as a whole lower-face patch from the Codex crop (resampled, soft, its own skin tone
and its own higher jaw line) through a ~9 px feathered ellipse, so the chin read as a smudge, the jaw broke and his
open-mouth P1 chin marks showed through.
Now, per state: P1's own mouth (only the strokes connected to the mouth centre: lips, teeth, inside) is inpainted
away with P1's own skin; then ONLY the state's mouth strokes are placed on top (1 px soft edge, light unsharp to
match P1's line sharpness). Jaw, cheek and chin outlines, skin tone and grain are P1's own pixels in every frame.
Her closed mouth = P1 untouched (P1 draws her with that smile); his closed mouth is a state (P1 draws him open).
Checked at 4x: him closed/ee/o/slight, the D09/D14 holds, her slight/ee/laugh: no edge, no double lip or jaw, no
smudge. Left as drawn: a tiny dimple dot right of his closed smile (P1's own; removing it smudged the chin).
D16 (potato at his lips) is the drawing's own lower face, unchanged.
Round 2 (orchestrator check): her open states (slight/ee/laugh) restyled to P1's own lip style (`restyle_mum`): the
black outer outline -> her P1 lip brown-pink (sampled), the opening dark red-brown not black, the inside a softer pink,
teeth warm white; the grey-blue ring under her 'ee' lower lip removed. His states: black lines of the same weight as his
P1 jaw/nose lines (P1 draws him with black outlines), unchanged.
