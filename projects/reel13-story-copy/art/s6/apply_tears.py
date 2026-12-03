"""Registers the Scene 6 tear stages (edits/S6-01b/c/d-edit.png, in-place edits of S6-01a, offset 0,0 measured with
align.py) on S6-01a: only the eye box (eyes, brows, the flush under the eyes) and, for 01d, a narrow strip for the tear
streak beside the mouth. The mouth and everything else stay S6-01a's pixels, so the stages dissolve without a jump."""
import os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(H, "../../board/frames")
EYES = "300,712,640,885"
plan = {"S6-01b": [EYES], "S6-01c": [EYES], "S6-01d": [EYES, "486,850,548,925"]}
for f, boxes in plan.items():
    subprocess.run([sys.executable, os.path.join(H, "paste_box.py"), os.path.join(F, "S6-01a.png"),
                    os.path.join(H, "edits", f + "-edit.png"), os.path.join(F, f + ".png"), *boxes, "--feather", "5"], check=True)
