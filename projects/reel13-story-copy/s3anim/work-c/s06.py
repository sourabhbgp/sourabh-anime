"""Shot 06 patches on the NEW S3-06a (hand fixed 2026-12-02): arm states, Maa mouths, boy eye close, thumb stroke."""
import os
import sys
sys.path.insert(0, "projects/reel13-story-copy/s3anim/work-c")
from c import patch, compose, FR, WC  # noqa: E402

PL = FR("06a")
ZM = [[585, 695, 690, 775]]
ZE = [[235, 735, 325, 816]]
ZT = [[235, 819, 345, 905]]
ZA = [[150, 790, 470, 1050], [330, 1040, 470, 1105], [470, 790, 605, 1560]]
pp = f"{WC}/p06"


def build(what="all"):
    os.makedirs(pp, exist_ok=True)
    if what in ("all", "face"):
        patch(PL, f"{WC}/raw/closeda.png", ZM, f"{pp}/closed.png", key="06maa")
        B0 = compose(PL, [f"{pp}/closed.png"])
        B0.save(f"{pp}/B0.png")
        for n, f in [("slight", "mslight"), ("aa", "maa"), ("ee", "mee"), ("o", "mo")]:
            patch(B0, f"{WC}/raw/{f}.png", ZM, f"{pp}/m-{n}.png", key="06maa", thr=16)
        for n in ["bhalf", "bclosed"]:
            patch(PL, f"{WC}/raw/{n}.png", ZE, f"{pp}/{n}.png", key="06boy", thr=16)
        for n in ["thumbNa", "thumbNb"]:
            patch(PL, f"{WC}/raw/{n}.png", ZT, f"{pp}/{n}.png", key="06hand", thr=16)
    if what in ("all", "arm"):
        patch(PL, f"{WC}/raw/low.png", ZA, f"{pp}/low.png", thr=18, grow=8)
        BG = compose(PL, [f"{pp}/low.png"])
        BG.save(f"{pp}/BG-low.png")
        for n in ["mid1", "mid2", "touch"]:
            patch(BG, f"{WC}/raw/{n}.png", ZA, f"{pp}/{n}.png", thr=18, grow=8)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "all")
