"""Thoda Waqt S2 step 2: short tests of the patches, static full frame (no camera move), 24 fps, with the scene audio.

  test/T1-door-line-head.mp4  5.30 to 8.25: Mom's lip flap on S2-11b (lipsync/states.json, mouth<i>.png at box), then
                              his head lift (inbetween S2-11bc-head) into S2-11c
  test/T2-hand-touch.mp4      18.90 to 20.70: her hand rises (S2-14ab-hand), settles, his fingers let go (S2-14bc-touch)
  test/T3-lean.mp4            23.90 to 25.40: he gives way (S2-16ab-lean) and his head goes to her shoulder (S2-16bc-lean)
  test/strip-<test>.jpg       EVERY frame of the move, cropped on the moving part (labelled with the scene frame)
  test/T1-mouth-phone.jpg     the mouth frames at phone size (frame scaled to 390 px wide, then shown 3x nearest)
Run: .venv-parler/bin/python projects/thoda-waqt-hi/anim/S2/step2/test_patches.py
"""
import json, subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[2]
KEYS = PROJ / "board" / "frames"
AUDIO = PROJ / "audio" / "S2" / "S2-FINAL-reprise.wav"
FPS = 24
OUT = HERE / "test"
LIP = json.loads((HERE / "lipsync" / "states.json").read_text())
LBOX = json.loads((HERE / "lipsync" / "box.json").read_text())["box"]
MOUTHS = [Image.open(HERE / "lipsync" / f"mouth{i}.png") for i in range(4)]
MOVES = json.loads((HERE / "inbetween" / "moves.json").read_text())
_cache = {}


def img(path):
    if path not in _cache:
        _cache[path] = Image.open(path).convert("RGB")
    return _cache[path]


def picture(f, plates):
    """the key frame for scene frame f in a run of keys [(key, from_frame)], with move patches and mouths on top."""
    key = [k for k, f0 in plates if f >= f0][-1]
    im = img(KEYS / f"{key}.png")
    for name, mv in MOVES.items():
        if name == "_" or mv["a"] != key:
            continue
        for s in mv["swaps"]:
            if s["frame"] <= f < s["frame"] + 2:
                im = img(HERE / "inbetween" / s["image"])
    if key == LIP["plate"]:
        i = f - LIP["first_frame"]
        if 0 <= i < len(LIP["states"]) and LIP["states"][i] > 0:
            im = im.copy().convert("RGBA")
            im.alpha_composite(MOUTHS[LIP["states"][i]], (LBOX[0], LBOX[1]))
            im = im.convert("RGB")
    return im


def keys_from_moves(names):
    """plate runs: each move's key a, then key b from its b_from."""
    runs = []
    for n in names:
        mv = MOVES[n]
        if not runs or runs[-1][0] != mv["a"]:
            runs.append((mv["a"], -10 ** 6 if not runs else mv["swaps"][0]["frame"]))
        runs.append((mv["b"], mv["b_from"]))
    return runs


def render(name, t0, t1, plates, strip_frames, crop):
    f0, f1 = round(t0 * FPS), round(t1 * FPS)
    out = OUT / f"{name}.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920",
                          "-r", str(FPS), "-i", "-", "-ss", f"{f0 / FPS:.4f}", "-t", f"{(f1 - f0) / FPS:.4f}",
                          "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", str(out)],
                         stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(picture(f, plates).resize((1080, 1920), Image.LANCZOS).tobytes())
    p.stdin.close()
    p.wait()
    # every frame of the move, cropped on the moving part
    fa, fb = strip_frames
    tiles = [(f, picture(f, plates).crop(crop)) for f in range(fa, fb)]
    w, h = tiles[0][1].size
    sc = min(1.0, 260 / w)
    w2, h2 = int(w * sc), int(h * sc)
    cols = min(len(tiles), 10)
    rows = -(-len(tiles) // cols)
    W = Image.new("RGB", (cols * (w2 + 4), rows * (h2 + 20)), "white")
    d = ImageDraw.Draw(W)
    for k, (f, t) in enumerate(tiles):
        x, y = (k % cols) * (w2 + 4), (k // cols) * (h2 + 20)
        W.paste(t.resize((w2, h2), Image.LANCZOS), (x, y + 18))
        d.text((x + 2, y + 3), f"f{f} {f / FPS:.3f}", fill="black")
    W.save(OUT / f"strip-{name}.jpg", quality=92)
    print(out, f"{f1 - f0} frames")


def mouth_phone():
    """mouth frames at phone size: the 1080 frame at 390 px wide (a phone's width in points), face area at 3x."""
    tiles = []
    for i, s in enumerate(LIP["states"]):
        f = LIP["first_frame"] + i
        if i % 2:
            continue
        ph = picture(f, [("S2-11b", -10 ** 6)]).resize((390, 693), Image.LANCZOS)
        tiles.append((f, s, ph.crop((280, 240, 330, 280)).resize((150, 120), Image.NEAREST)))
    cols = 14
    W = Image.new("RGB", (cols * 154, -(-len(tiles) // cols) * 140), "white")
    d = ImageDraw.Draw(W)
    for k, (f, s, t) in enumerate(tiles):
        x, y = (k % cols) * 154, (k // cols) * 140
        W.paste(t, (x, y + 18))
        d.text((x + 2, y + 3), f"{f / FPS:.2f} m{s}", fill="black")
    W.save(OUT / "T1-mouth-phone.jpg", quality=92)


def main():
    OUT.mkdir(exist_ok=True)
    render("T1-door-line-head", 5.30, 8.25, [("S2-11b", -10 ** 6), ("S2-11c", MOVES["S2-11bc-head"]["b_from"])],
           (181, 191), (300, 630, 580, 930))
    render("T2-hand-touch", 18.90, 20.70, keys_from_moves(["S2-14ab-hand", "S2-14bc-touch"]), (460, 488),
           (150, 500, 760, 1280))
    render("T3-lean", 23.90, 25.40, keys_from_moves(["S2-16ab-lean", "S2-16bc-lean"]), (580, 601),
           (0, 340, 941, 1500))
    mouth_phone()
    # the mouth frames themselves, every frame at full size around her face
    tiles = [(f, picture(f, [("S2-11b", -10 ** 6)]).crop((690, 600, 770, 680)).resize((160, 160), Image.LANCZOS))
             for f in range(LIP["first_frame"] + 6, LIP["first_frame"] + 52)]
    W = Image.new("RGB", (12 * 164, -(-len(tiles) // 12) * 180), "white")
    d = ImageDraw.Draw(W)
    for k, (f, t) in enumerate(tiles):
        x, y = (k % 12) * 164, (k // 12) * 180
        W.paste(t, (x, y + 18))
        d.text((x + 2, y + 3), f"f{f} {f / FPS:.3f} m{LIP['states'][f - LIP['first_frame']]}", fill="black")
    W.save(OUT / "strip-T1-mouth.jpg", quality=92)


if __name__ == "__main__":
    main()
