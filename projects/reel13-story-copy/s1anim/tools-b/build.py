"""Agent B builder: patches (registered, feathered, zone-limited) -> drawings -> seq.json per shot.

python build.py patches <shot>      cut every patch listed in specs.py PATCHES[shot] (from raw/ edits)
python build.py seq <shot>          compose every drawing used by TIMELINE[shot], write dNN.png + seq.json + table
python build.py prev <shot>         preview mp4 (plate res, no camera) with the scene audio
Run from the repo root with .venv-parler/bin/python.
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
import comp  # noqa: E402
from specs import PATCHES, TIMELINE, PLATE, SHOT, BASE, POST  # noqa: E402
import post  # noqa: E402

P = "projects/reel13-story-copy"
D = lambda s: f"{P}/s1anim/shots/{s}"


def plate_of(shot):
    """the shot's base picture: the approved plate, or a fixed base saved in the shot folder (BASE)."""
    return f"{D(shot)}/{BASE[shot]}" if shot in BASE else f"{P}/board/frames/S1-{PLATE[shot]}.png"


def patches(shot, only=None):
    os.makedirs(f"{D(shot)}/p", exist_ok=True)
    for name, spec in PATCHES[shot].items():
        if only and name not in only:
            continue
        if spec.get("made"):        # made by another script (figure patches), not cut here
            continue
        src = spec.get("src", name)
        kw = spec.get("kw", {})
        vs = f"{D(shot)}/{spec['vs']}" if "vs" in spec else plate_of(shot)   # cut against another drawing
        comp.patch(vs, f"{D(shot)}/raw/{src}.png", spec["zone"], f"{D(shot)}/p/{name}.png", **kw)


def seq(shot):
    tl = TIMELINE[shot]
    start, end = SHOT[shot]
    assert abs(tl[0][0] - start) < 1e-6, "first entry must start at the shot start"
    combos, out, rows = {}, [], []
    plate = plate_of(shot)
    for t, ps in tl:
        key = tuple(ps)
        if key not in combos:
            n = f"d{len(combos) + 1:02d}.png"
            combos[key] = n
            im = comp.compose(plate, [f"{D(shot)}/p/{p}.png" for p in ps])
            if shot in POST:
                im = getattr(post, POST[shot])(im)
            im.save(f"{D(shot)}/{n}")
        out.append({"img": combos[key], "from": round(t, 3)})
        rows.append(f"| {t:.3f} | {combos[key]} | {' + '.join(ps) or 'plate'} |")
    # every hold >= 2 frames, sorted
    for a, b in zip(out, out[1:]):
        assert b["from"] > a["from"], (a, b)
        assert b["from"] - a["from"] >= 2 / 30 - 1e-3, f"hold < 2 frames at {a}"
    assert end - out[-1]["from"] >= 2 / 30 - 1e-3
    json.dump(out, open(f"{D(shot)}/seq.json", "w"), indent=1)
    # check: outside all mattes = plate
    P0i = Image.open(plate).convert("RGB")
    if shot in POST:
        P0i = getattr(post, POST[shot])(P0i)
    P0 = np.asarray(P0i, np.int16)
    for key, n in combos.items():
        A = np.zeros(P0.shape[:2], bool)
        for p in key:
            A |= np.asarray(Image.open(f"{D(shot)}/p/{p}.png"))[..., 3] > 0
        X = np.asarray(Image.open(f"{D(shot)}/{n}").convert("RGB"), np.int16)
        diff = np.abs(X - P0).max(axis=2)
        print(n, "outside-matte max diff", int(diff[~A].max()) if (~A).any() else 0, "patches", key)
    open(f"{D(shot)}/table.md", "w").write("| from | img | patches |\n|---|---|---|\n" + "\n".join(rows) + "\n")
    print(f"{shot}: {len(out)} entries, {len(combos)} drawings")


def prev(shot, scale=0.5):
    start, end = SHOT[shot]
    s = json.load(open(f"{D(shot)}/seq.json"))
    lst = f"{D(shot)}/prev.txt"
    with open(lst, "w") as f:
        for a, b in zip(s, s[1:] + [{"from": end}]):
            f.write(f"file '{os.path.abspath(D(shot))}/{a['img']}'\nduration {b['from'] - a['from']:.4f}\n")
        f.write(f"file '{os.path.abspath(D(shot))}/{s[-1]['img']}'\n")
    w = int(941 * scale) // 2 * 2
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                    "-ss", str(start), "-t", str(end - start), "-i", f"{P}/media/s1/S1-mix.wav",
                    "-vf", f"fps=30,scale={w}:-2", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
                    "-shortest", f"{D(shot)}/raw/preview.mp4"], check=True)
    os.remove(lst)
    print(f"{D(shot)}/raw/preview.mp4")


if __name__ == "__main__":
    cmd, shot = sys.argv[1], sys.argv[2]
    {"patches": lambda: patches(shot, sys.argv[3:] or None), "seq": lambda: seq(shot), "prev": lambda: prev(shot)}[cmd]()
