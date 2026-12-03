"""Agent C Scene 3 crop boxes (plate px, 941x1672) for Codex in-place edits."""
import sys
from PIL import Image
P = "projects/reel13-story-copy"
FR = lambda n: f"{P}/board/frames/S3-{n}.png"
WC = f"{P}/s3anim/work-c"
OUT = {"1:1": (1254, 1254), "2:3": (1024, 1536), "3:2": (1536, 1024), "9:16": (941, 1672)}
BOX = {
    "01door": ((0, 420, 540, 1380), "9:16"),
    "01flame": ((620, 680, 880, 940), "1:1"),
    "01hand": ((560, 800, 760, 1000), "1:1"),
    "01head": ((420, 580, 720, 880), "1:1"),
    "06maa": ((480, 500, 800, 820), "1:1"),
    "06boy": ((180, 680, 420, 920), "1:1"),
    "06hand": ((140, 700, 460, 1020), "1:1"),
}


def crop(src, key, out):
    box, asp = BOX[key]
    Image.open(src).convert("RGB").crop(box).resize(OUT[asp], Image.LANCZOS).save(out)
    return out


if __name__ == "__main__":
    for k, src in [("01door", "01a"), ("01flame", "01a"), ("01hand", "01a"), ("01head", "01b"), ("06maa", "06a"),
                   ("06boy", "06a")]:
        crop(FR(src), k, f"{WC}/crops/{k}.png")
    crop(FR("01b"), "01door", f"{WC}/crops/01door-b.png")
