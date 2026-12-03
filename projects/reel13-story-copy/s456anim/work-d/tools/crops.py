"""Agent D Scene 5 crop boxes (plate px 941x1672) for Codex in-place edits."""
from PIL import Image
P = "projects/reel13-story-copy"
FR = lambda n: f"{P}/board/frames/S5-{n}.png"
WD = f"{P}/s456anim/work-d"
OUT = {"1:1": (1254, 1254)}
BOX = {
    "51hand": ((560, 900, 941, 1281), "1:1"),
    "51flame": ((690, 700, 941, 951), "1:1"),
    "52flame": ((600, 1200, 941, 1541), "1:1"),
    "52lips": ((330, 1080, 630, 1380), "1:1"),
    "53flame": ((400, 1030, 780, 1410), "1:1"),
    "53pan": ((0, 520, 941, 1461), "1:1"),
}


def crop(src, key, out):
    box, asp = BOX[key]
    Image.open(src).convert("RGB").crop(box).resize(OUT[asp], Image.LANCZOS).save(out)
    return out


if __name__ == "__main__":
    for k, src in [("51hand", "01a"), ("51flame", "01a"), ("52flame", "02a"), ("52lips", "02a"), ("53flame", "03a"),
                   ("53pan", "03a")]:
        crop(FR(src), k, f"{WD}/crops/{k}.png")
    crop(FR("01b"), "51hand", f"{WD}/crops/51hand-b.png")
    crop(FR("03b"), "53pan", f"{WD}/crops/53pan-b.png")
    crop(FR("03c"), "53pan", f"{WD}/crops/53pan-c.png")
