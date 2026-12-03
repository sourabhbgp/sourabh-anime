"""Fix 1 S3-01 door: Codex door in-betweens (fix1/door/r-*.png, crops of box 01door) patched into the door zone of
the drawing that holds at that time (flame and knob states kept). Run from the repo root."""
import sys
sys.path.insert(0, "projects/reel13-story-copy/s3anim/work-c")
from c import patch, compose  # noqa: E402

SH = "projects/reel13-story-copy/s3anim/shots/01"
F = "projects/reel13-story-copy/s3anim/fix1/door"
ZD = [[0, 420, 320, 1380]]
JOBS = {  # new drawing: (base drawing, Codex crop)
    "01-q1-d2-k2b-P": ("01-crack-d2-k2b-P", "r-q1"),
    "01-h1-l1-k2b-P": ("01-half-l1-k2b-P", "r-h1"),
    "01-h2-l2-k2b-P": ("01-half-l2-k2b-P", "r-h2"),
}
LATCH = ["01-open-l1-k2b-P", "01-open-l2-k2b-P", "01-open-l1-k2b-h1", "01-open-l1-k2b-hm", "01-open-l2-k2b-h1",
         "01-open-l2-k2b-hm"]
import os  # noqa: E402
for new, (base, cod) in JOBS.items():
    src = f"{F}/{cod}.png"
    if not os.path.exists(src):
        print("missing", src)
        continue
    p = patch(f"{SH}/{base}.png", src, ZD, f"{F}/p-{cod}.png", key="01door", thr=14)
    compose(f"{SH}/{base}.png", [p]).save(f"{SH}/{new}.png")
    print(new)
if os.path.exists(f"{F}/r-latch.png") and "latch" in sys.argv:
    os.makedirs(f"{F}/orig-open", exist_ok=True)
    for n in LATCH:
        o = f"{F}/orig-open/{n}.png"
        if not os.path.exists(o):
            os.rename(f"{SH}/{n}.png", o)
        p = patch(o, f"{F}/r-latch.png", [[150, 800, 240, 915]], f"{F}/p-latch-{n}.png", key="01door", thr=14)
        compose(o, [p]).save(f"{SH}/{n}.png")
        print("latch", n)
