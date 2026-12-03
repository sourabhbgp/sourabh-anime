"""Agent B, Scene 2: crop boxes (plate px, 941x1672) for Codex in-place edits, and crop <-> plate helpers."""
from PIL import Image
P = "projects/reel13-story-copy"
FR = lambda n: f"{P}/board/frames/S2-{n}.png"
TB = f"{P}/s2anim/tools-b"
OUT = {"1:1": (1254, 1254), "2:3": (1024, 1536), "3:2": (1536, 1024)}
BOX = {
    "02face": ((460, 600, 740, 880), "1:1"),
    "02hand": ((120, 830, 420, 1130), "1:1"),
    "02Kface": ((440, 660, 720, 940), "1:1"),
    "04food": ((240, 650, 540, 850), "3:2"),
    "04L": ((20, 690, 470, 1365), "2:3"),
    "04R": ((520, 668, 941, 1300), "2:3"),
    "04bully": ((380, 620, 540, 780), "1:1"),
    "04kid2": ((730, 770, 890, 930), "1:1"),
}


def crop(src, key, out):
    box, asp = BOX[key]
    Image.open(src).convert("RGB").crop(box).resize(OUT[asp], Image.LANCZOS).save(out)
    return out


def uncrop(base, edit, key, out):
    """paste the Codex crop edit (any size) back into a full plate-size copy of base (for comp.patch)."""
    box, _ = BOX[key]
    B = Image.open(base).convert("RGB")
    E = Image.open(edit).convert("RGB").resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS)
    B.paste(E, box[:2])
    B.save(out)
    return out
