"""Agent B Scenes 4-6 helpers: reuses Scene 2/3 crop-edit paste (s2anim/work-a/tools/a.py), adds shot writing to
s456anim/shots, the outside-zone assert, phone checks and a plate-size preview with the voice guide."""
import json, subprocess, sys
import numpy as np
from pathlib import Path
from PIL import Image
from scipy import ndimage as ndi
WB = Path(__file__).resolve().parents[1]; S4 = WB.parent; PRJ = S4.parent; ROOT = PRJ.parents[1]
sys.path.insert(0, str(PRJ / "s3anim/work-a/tools"))
sys.path.insert(0, str(PRJ / "s2anim/work-a/tools"))
from a import crop_edit, blend, align_full, diff_mask, ell, box, load, save, H, W, YY, XX  # noqa
import comp  # noqa
BOARD = PRJ / "board/frames"
T = json.load(open(S4 / "timing-s456.json"))


def plate(n):
    return load(BOARD / f"{n}.png")


def shot(sid):
    return [s for s in T["shots"] if s["id"] == sid][0]


def assert_local(base, A, zone, name, grow=8):
    outside = ~ndi.binary_dilation(zone, iterations=grow)
    d = np.abs(np.clip(A + .5, 0, 255).astype(int) - np.clip(base + .5, 0, 255).astype(int)).max(2)
    m = d[outside].max()
    assert m <= 1, f"{name}: max diff outside zone {m}"


def write_shot(sid, drawings, timeline):
    """drawings {name: array}; timeline [(name, from, beat)] -> shots/<sid>/ + seq.json (scene clock)"""
    out = S4 / "shots" / sid
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.png"):
        old.unlink()
    for n in {e[0] for e in timeline}:
        save(out / f"{n}.png", drawings[n])
    seq = []
    for e in timeline:
        d = {"img": f"{e[0]}.png", "from": round(e[1], 3), "beat": e[2]}
        if len(e) > 3 and e[3]:
            d["fade"] = e[3]
        seq.append(d)
    sh = shot(sid)
    assert abs(seq[0]["from"] - sh["start"]) < 1e-3, seq[0]
    for a_, b_ in zip(seq, seq[1:]):
        assert b_["from"] - a_["from"] >= 2 / 30 - 1e-3, (a_, b_)
    assert sh["end"] - seq[-1]["from"] >= 2 / 30 - 1e-3, seq[-1]
    json.dump(seq, open(out / "seq.json", "w"), indent=1)
    return seq


def preview(sid, scale=0.5, crop=None, name=None):
    sh = shot(sid)
    seq = json.load(open(S4 / "shots" / sid / "seq.json"))
    pv = WB / "preview"; pv.mkdir(exist_ok=True)
    lst = pv / f"{sid}.txt"
    with open(lst, "w") as f:
        for i, e in enumerate(seq):
            end = seq[i + 1]["from"] if i + 1 < len(seq) else sh["end"]
            f.write(f"file '{S4 / 'shots' / sid / e['img']}'\nduration {end - e['from']:.4f}\n")
        f.write(f"file '{S4 / 'shots' / sid / seq[-1]['img']}'\n")
    out = pv / f"{name or sid}.mp4"
    vf = (f"crop={crop}," if crop else "") + f"scale=trunc(iw*{scale}/2)*2:trunc(ih*{scale}/2)*2,fps=30,format=yuv420p"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-ss", str(sh["start"]),
                    "-t", str(sh["end"] - sh["start"]), "-i", str(ROOT / T["voice_guide"]), "-vf", vf, "-c:v", "libx264",
                    "-crf", "18", "-c:a", "aac", "-shortest", str(out)], check=True)
    return out


def strip(arrs, box_, scale, out, phones=(1080 / 941 / 1, 360 / 941)):
    """per drawing: the zone crop at `scale`, then the same zone at phone sizes (frame 1080 and 360 wide), x2 nearest"""
    tiles = []
    for A in arrs:
        im = Image.fromarray(np.clip(A + .5, 0, 255).astype(np.uint8))
        c = im.crop(box_)
        tiles.append(c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS))
        for ph in phones:
            p = im.resize((round(W * ph), round(H * ph)), Image.LANCZOS)
            pc = p.crop([round(v * ph) for v in box_])
            k = max(1, round(c.height * scale / pc.height))
            tiles.append(pc.resize((pc.width * k, pc.height * k), Image.NEAREST) if ph < 0.5 else pc)
    w = sum(t.width + 4 for t in tiles)
    hh = max(t.height for t in tiles)
    cv = Image.new("RGB", (w, hh), "red")
    x = 0
    for t in tiles:
        cv.paste(t, (x, 0)); x += t.width + 4
    cv.save(out)


def at(track, t):
    v = track[0][1]
    for tt, x in track:
        if tt <= t + 1e-6:
            v = x
    return v
