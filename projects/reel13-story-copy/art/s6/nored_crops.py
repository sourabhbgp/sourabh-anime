"""No-red fix (Sourabh 2026-12-02): square face crops of the crying frames, upscaled to 1254 for Codex in-place edits.
Boxes are in frame pixels; the same boxes are used to paste back (nored_paste.py)."""
import os
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(H, "edits/pre-nored")
BOX = {"S6-01b": (260, 600, 680, 1020), "S6-01c": (260, 600, 680, 1020), "S6-01d": (260, 600, 680, 1020),
       "S6-02a": (170, 630, 410, 870), "S6-02b": (330, 680, 460, 810), "S3-04b": (200, 760, 760, 1320)}
if __name__ == "__main__":
    for f, b in BOX.items():
        Image.open(os.path.join(P, f + ".png")).convert("RGB").crop(b).resize((1254, 1254), Image.LANCZOS).save(
            os.path.join(P, "crops", f + ".png"))
        print(f, b)
