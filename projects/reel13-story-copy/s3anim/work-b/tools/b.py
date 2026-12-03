"""Agent B Scene 3 helpers: Scene 2 Agent A's crop-edit paste and blend (s2anim/work-a/tools/a.py), plus shot
writing, a phone/zoom check and a plate-size preview with the mix for Scene 3."""
import json, subprocess, sys
import numpy as np
from pathlib import Path
from PIL import Image
from scipy import ndimage as ndi
WB = Path(__file__).resolve().parents[1]; S3 = WB.parent; PRJ = S3.parent; ROOT = PRJ.parents[1]
sys.path.insert(0, str(S3.parent / "s2anim/work-a/tools"))
from a import crop_edit, blend, align_full, diff_mask, ell, box, load, save, H, W, YY, XX  # noqa
import comp  # noqa
BOARD = PRJ / "board/frames"


def plate(n):
    return load(BOARD / f"{n}.png") if "/" not in n else load(PRJ / f"{n}.png")


def face(ref, edit, cb, zone, ring, search=10, feather=2.0, name=""):
    """Codex crop edit -> aligned, colour matched, blended into ref inside zone"""
    F, info = crop_edit(ref, edit, cb, ring, search)
    print(f"  {name or Path(edit).name}: shift {info}")
    return blend(ref, F, zone, feather), info


def write_shot(sid, drawings, timeline, fades=None):
    """drawings {name: array}; timeline [(name, from)] (a name may repeat); fades {index: s}"""
    out = S3 / "shots" / sid
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.png"):
        old.unlink()
    used = {n for n, _ in timeline}
    for n in used:
        save(out / f"{n}.png", drawings[n])
    seq = []
    for i, (n, t) in enumerate(timeline):
        e = {"img": f"{n}.png", "from": round(t, 3)}
        if fades and i in fades:
            e["fade"] = fades[i]
        seq.append(e)
    for a, b in zip(seq, seq[1:]):
        assert b["from"] - a["from"] >= 2 / 30 - 1e-3, (a, b)
    json.dump(seq, open(out / "seq.json", "w"), indent=1)
    return seq


def assert_local(base, A, zone, name):
    """outside zone (dilated by the feather) the drawing must equal base within 1"""
    outside = ~ndi.binary_dilation(zone, iterations=8)
    d = np.abs(np.clip(A + .5, 0, 255).astype(int) - np.clip(base + .5, 0, 255).astype(int)).max(2)
    m = d[outside].max()
    assert m <= 1, f"{name}: max diff outside zone {m}"


def strip(arrs, names, box_, scale, out, phone=None):
    tiles = []
    for A in arrs:
        im = Image.fromarray(np.clip(A + .5, 0, 255).astype(np.uint8))
        c = im.crop(box_)
        tiles.append(c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS))
        if phone:   # phone size: the whole frame at 1/phone, same crop scaled up 2x nearest after
            p = im.resize((W // phone, H // phone), Image.LANCZOS)
            b2 = [v // phone for v in box_]
            pc = p.crop(b2)
            tiles.append(pc.resize((pc.width * 2, pc.height * 2), Image.NEAREST))
    w = sum(t.width + 4 for t in tiles)
    hh = max(t.height for t in tiles)
    c = Image.new("RGB", (w, hh), "red")
    x = 0
    for t in tiles:
        c.paste(t, (x, 0)); x += t.width + 4
    c.save(out)


def preview(sid, scale=0.5, crop=None, name=None):
    T = json.load(open(S3 / "timing-s3.json")); sh = [s for s in T["shots"] if s["id"] == sid][0]
    seq = json.load(open(S3 / "shots" / sid / "seq.json"))
    pv = WB / "preview"; pv.mkdir(exist_ok=True)
    lst = pv / f"{sid}.txt"
    with open(lst, "w") as f:
        for i, e in enumerate(seq):
            end = seq[i + 1]["from"] if i + 1 < len(seq) else sh["end"]
            f.write(f"file '{S3 / 'shots' / sid / e['img']}'\nduration {end - e['from']:.4f}\n")
        f.write(f"file '{S3 / 'shots' / sid / seq[-1]['img']}'\n")
    out = pv / f"{name or sid}.mp4"
    vf = (f"crop={crop}," if crop else "") + f"scale=trunc(iw*{scale}/2)*2:trunc(ih*{scale}/2)*2,fps=30,format=yuv420p"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-ss", str(sh["start"]),
                    "-t", str(sh["end"] - sh["start"]), "-i", str(ROOT / T["audio"]), "-vf", vf, "-c:v", "libx264",
                    "-crf", "18", "-c:a", "aac", "-shortest", str(out)], check=True)
    return out

