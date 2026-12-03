"""Agent A helpers for Scene 2: crop-edit paste, diff patches, compositing, previews."""
import json, subprocess, numpy as np
from pathlib import Path
from PIL import Image
from scipy import ndimage as ndi
import comp
WA = Path(__file__).resolve().parents[1]; S2 = WA.parent; PRJ = S2.parent; ROOT = PRJ.parents[1]
BOARD = PRJ / "board/frames"
H, W = 1672, 941
YY, XX = np.mgrid[:H, :W]
load = comp.load

def plate(n): return load(BOARD / f"{n}.png")

def save(path, A):
    Image.fromarray(np.clip(A + .5, 0, 255).astype(np.uint8)).save(path)

def ell(cx, cy, rx, ry):
    return (((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2) <= 1

def box(x0, y0, x1, y1):
    z = np.zeros((H, W), bool); z[y0:y1, x0:x1] = True; return z

def crop_edit(ref, edit, cb, ringzone, search=10):
    """put a Codex face-crop edit back into the full frame, aligned to ref on ringzone, colour matched there"""
    E = Image.open(edit).convert("RGB").resize((cb[2] - cb[0], cb[3] - cb[1]), Image.LANCZOS)
    F = ref.copy(); F[cb[1]:cb[3], cb[0]:cb[2]] = np.asarray(E).astype(np.float32)
    rz = ringzone.copy(); rz[::2] = False
    d, dx, dy = comp.best_shift(ref, F, rz, search)
    F2 = comp.shift(F, dx, dy)
    F2 = F2 + (ref[ringzone] - F2[ringzone]).mean(0)
    return F2, (dx, dy, round(float(d), 1))

def blend(base, top, mask, feather=1.5):
    m = ndi.gaussian_filter(mask.astype(np.float32), feather)[..., None] if feather else mask.astype(np.float32)[..., None]
    return base * (1 - m) + top * m

def align_full(ref, edit, ring, search=14):
    E = load(edit) if not isinstance(edit, np.ndarray) else edit
    if E.shape[:2] != (H, W):
        E = np.asarray(Image.fromarray(E.astype(np.uint8)).resize((W, H), Image.LANCZOS)).astype(np.float32)
    r = ring.copy(); r[::3] = False; r[:, ::2] = False
    d, dx, dy = comp.best_shift(ref, E, r, search)
    E = comp.shift(E, dx, dy)
    E = E + (ref[ring] - E[ring]).mean(0)
    return E, (dx, dy, round(float(d), 1))

def diff_mask(A, B, zone, thr=26, grow=4, minsz=80, close=4):
    df = (np.abs(A - B).max(2) > thr) & zone
    df = ndi.binary_opening(df, iterations=1); df = ndi.binary_closing(df, iterations=close); df = ndi.binary_fill_holes(df)
    lab, n = ndi.label(df)
    if n:
        sz = ndi.sum(df, lab, range(1, n + 1)); df = np.isin(lab, 1 + np.where(sz > minsz)[0])
    return ndi.binary_dilation(df, iterations=grow) & zone

def write_shot(sid, drawings, timeline):
    """drawings: {name: array}; timeline: [(name, from)] -> shots/<sid>/<name>.png + seq.json"""
    out = S2 / "shots" / sid; out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.png"):
        old.unlink()
    for n, A in drawings.items():
        save(out / f"{n}.png", A)
    seq = [{"img": f"{n}.png", "from": round(t, 3)} for n, t in sorted(timeline, key=lambda x: x[1])]
    for a, b in zip(seq, seq[1:]):
        assert b["from"] - a["from"] >= 2 / 30 - 1e-3, (a, b)
    json.dump(seq, open(out / "seq.json", "w"), indent=1)
    return seq

def preview(sid, name=None, scale=0.5):
    """plate-size preview of one shot with the mix (no camera), writes preview/<sid>.mp4 and frames/"""
    T = json.load(open(S2 / "timing-s3.json")); sh = [s for s in T["shots"] if s["id"] == sid][0]
    seq = json.load(open(S2 / "shots" / sid / "seq.json"))
    pv = WA / "preview"; pv.mkdir(exist_ok=True)
    lst = pv / f"{sid}.txt"
    with open(lst, "w") as f:
        for i, e in enumerate(seq):
            end = seq[i + 1]["from"] if i + 1 < len(seq) else sh["end"]
            f.write(f"file '{S2 / 'shots' / sid / e['img']}'\nduration {end - e['from']:.4f}\n")
        f.write(f"file '{S2 / 'shots' / sid / seq[-1]['img']}'\n")
    out = pv / f"{name or sid}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-ss", str(sh["start"]),
                    "-t", str(sh["end"] - sh["start"]), "-i", str(ROOT / T["audio"]), "-vf",
                    f"scale={int(W*scale)//2*2}:{int(H*scale)//2*2},fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "18",
                    "-c:a", "aac", "-shortest", str(out)], check=True)
    return out
