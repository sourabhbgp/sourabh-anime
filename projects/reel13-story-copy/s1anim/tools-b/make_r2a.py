"""Fix round 2 stage 1: eyes-down and lid patches for 02, 05, 07 (from raw/downa.png), and the reference picture
raw/ref-down.png (base + both) that the blinks / lean are drawn on."""
import sys
sys.path.insert(0, "projects/reel13-story-copy/s1anim/tools-b")
import comp  # noqa: E402

S = "projects/reel13-story-copy/s1anim/shots/"
B = "projects/reel13-story-copy/board/frames/"
Z = {"02": (B + "S1-02a.png", [[222, 726, 382, 818]], [[10, 958, 175, 1052]]),
     "05": (B + "S1-05a.png", [[182, 745, 338, 848]], [[0, 1040, 180, 1126]]),
     "07": (S + "07/base.png", [[100, 760, 216, 812]], [[26, 870, 120, 922]])}
for sh, (pl, eyes, lid) in Z.items():
    comp.patch(pl, f"{S}{sh}/raw/downa.png", eyes, f"{S}{sh}/p/eyes-down.png", thr=14, grow=4, feather=2, full=True)
    comp.patch(pl, f"{S}{sh}/raw/downa.png", lid, f"{S}{sh}/p/lid.png", thr=16, grow=5, feather=2, edge=True)
    comp.compose(pl, [f"{S}{sh}/p/lid.png", f"{S}{sh}/p/eyes-down.png"], f"{S}{sh}/raw/ref-down.png")
