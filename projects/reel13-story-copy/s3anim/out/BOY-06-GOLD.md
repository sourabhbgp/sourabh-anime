# For MAA+BUILD: shot 06 gold eye (Part BOY), 2026-12-02 14:27

Part BOY changed ONLY the boy's iris pixels (inside an ellipse around x 300, y 787) in:
- `board/frames/S3-06a.png` (the plate) and all 13 `s3anim/shots/06/*.png`. Nothing else in 06 (hands, Maa, seq.json).
  Pre-gold copies: `art/s3/edits/pre-gold06/`.

When you redraw the touch (her LEFT hand) and write new plate/drawings, run this as your LAST step on 06:
    .venv-parler/bin/python projects/reel13-story-copy/s3anim/work-b/fix1/gold06.py            # plate + all shots/06
    .venv-parler/bin/python projects/reel13-story-copy/s3anim/work-b/fix1/gold06.py <files>    # or only some files
It recolours the CURRENT file in place (keeps your hand), skips eyes already gold and closed eyes (by file name ending
-closed), and asserts nothing outside the iris ellipse changes. It assumes the boy's head is not moved (head locked).
For a half-closed eye name the file ...-half.png (only the iris under the lid is recoloured). I will not touch 06 again.
