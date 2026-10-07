# Copies every S9 panel that exists (media/art/p2s9-<name>-hd.png) into video/assets/img/p2/p2s9-<name>.png, cropped by
# make_s9.py's CROP boxes, and the S9 mouth sets (media/art/mouths/p2s9-*) into video/assets/img/mouths/. Panels not drawn
# yet are skipped: make_s9.py then uses their stand-ins (S7 v4 assets already baked by s7/make_art.py). Deterministic.
# Run from the P2 project root:   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-p2/s9/make_art.py
# The S9 edits are Version B masked pastes on their bases (fitpaste.py), so no re-lay is needed: each is diffed against its
# base here and the changed area is printed (a check that nothing outside the mask moved: no part warps).
import json, shutil, subprocess
import numpy as np
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ART = ROOT / "media/art"; OUT = ROOT / "video/assets/img/p2"; MO = ROOT / "video/assets/img/mouths"
BASE = {"ots2-well": "p2s7-ots2-v4", "ots2-up": "p2s7-ots2-v4", "panic-look": "p2s9-panic", "spoon-up": "p2s9-spoon",
        "mic-ahem": "p2s9-mic", "low-glance": "p2s9-low", "low-twitch": "p2s9-low", "low-brow": "p2s9-low",
        "low-break": "p2s9-low", "sing-strain": "p2s9-sing", "sing-caught": "p2s9-sing", "pull-b": "p2s9-pull",
        "sing-pop": "p2s9-sing", "sing-peek": "p2s9-sing", "hero-wink": "p2s9-hero", "side-wince": "p2s9-side"}
FW_, FH_ = 1440, 2560

def crop(im, box):
    x, y, w = box; h = round(w * 16 / 9)
    assert y + h <= im.size[1] + 1 and x + w <= im.size[0], (box, im.size)
    return im.crop((x, y, x + w, y + h)).resize((FW_, FH_), Image.LANCZOS)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    import os
    CROP = json.loads(subprocess.run(["python3", str(HERE / os.environ.get("S9_MAKE", "make_s9.py")), "--crops"], capture_output=True, text=True, check=True).stdout)
    done, missing = [], []
    for p in sorted(ART.glob("p2s9-*-hd.png")):
        n = p.name[5:-7]
        im = Image.open(p).convert("RGB")
        if n in BASE and (ART / f"{BASE[n]}-hd.png").exists():
            b = Image.open(ART / f"{BASE[n]}-hd.png").convert("RGB")
            if b.size == im.size:
                d = np.abs(np.asarray(im, int) - np.asarray(b, int)).max(2) > 18
                ys, xs = np.nonzero(d)
                print(f"  {n} vs {BASE[n]}: {d.mean() * 100:.1f}% changed" + (f", box x {xs.min()}..{xs.max()} y {ys.min()}..{ys.max()}" if len(xs) else ""))
            else: print(f"  {n}: size {im.size} differs from base {b.size}")
        if n in CROP: im = crop(im, CROP[n])
        im.save(OUT / f"p2s9-{n}.png"); done.append(n)
    for d in sorted((ART / "mouths").glob("p2s9-*")):
        if all((d / f"mouth{k}.png").exists() for k in range(4)):
            (MO / d.name).mkdir(parents=True, exist_ok=True)
            for k in range(4): shutil.copy(d / f"mouth{k}.png", MO / d.name / f"mouth{k}.png")
            done.append(d.name + " (mouths)")
    print("copied:", ", ".join(done))
