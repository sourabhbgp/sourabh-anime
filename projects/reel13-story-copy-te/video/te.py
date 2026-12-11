#!/usr/bin/env python3
"""Telugu mouths for reel 13: the Hindi scene builds, imported unchanged (never written to), with one hook: inside a
shot's mouth mask the posted drawing's mouth is replaced by a mouth from another drawing of the SAME shot (same head).
Rendered frames go through the build's own overlays and camera; only the mask area is laid over poora-final's frames.

  te.py baseline SHOT [SHOT ...]     re-render the shot unchanged, diff against poora-final (qa/baseline.json)
"""
import importlib.util, json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

VIDEO = Path(__file__).resolve().parent
TE = VIDEO.parent
ROOT = TE.parents[1]
HI = ROOT / "projects/reel13-story-copy"
FINAL = HI / "media/final/poora-final.mp4"
W, H, FPS = 1080, 1920, 30
Image.MAX_IMAGE_PIXELS = None
sys.path.insert(0, str(HI))
sys.dont_write_bytecode = True

# reel key -> (scene folder, frame of scene time 0)
SCENE = {"s1": ("s1anim", 0), "s2": ("s2anim", 870), "s3": ("s3anim", 1665), "s4": ("s456anim", 2430)}
# talking shots: key -> (scene, shot id, first reel frame, end reel frame) (posted cuts, half dissolves included)
SHOTS = {"s1-02": ("s1", "02", 49, 167), "s1-03": ("s1", "03", 166, 354), "s1-04": ("s1", "04", 354, 466),
         "s2-02": ("s2", "02", 935, 1018), "s2-03": ("s2", "03", 1018, 1087), "s3-02": ("s3", "02", 1774, 1869),
         "s3-03": ("s3", "03", 1867, 2061), "s3-04": ("s3", "04", 2055, 2184), "s3-05": ("s3", "05", 2182, 2238),
         "s3-06": ("s3", "06", 2235, 2343), "s4-41": ("s4", "41", 2430, 2678), "s4-44": ("s4", "44", 2890, 3075),
         "s4-61": ("s4", "61", 3342, 3742)}
_MOD = {}


def module(scene):
    if scene in _MOD:
        return _MOD[scene]
    folder, _ = SCENE[scene]
    p = HI / folder / "build.py"
    spec = importlib.util.spec_from_file_location(f"build_{scene}", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)

    def hd(src, width=1440):
        src = Path(src)
        out = m.HD / src.parent.name / (src.stem + ("-hd.png" if width == 1440 else f"-hd{width}.png"))
        return out          # checked when loaded: never upscaled again, never written
    m.upscale = hd
    for s in m.SHOTS:
        for q in s["plates"]:
            m.PLATE_HD[q] = hd(m.BOARD / f"{q}.png")
    m.SEQ = m.seqs()
    if not hasattr(m, "frame_at"):
        m.frame_at = lambda t: frame_at(m, t)
    _MOD[scene] = m
    return m


def frame_at(m, t):
    """Scenes 1 to 3: the body of their main() loop, per frame (fades at the scene ends are outside talking shots)."""
    i = max(j for j, s in enumerate(m.SHOTS) if s["start"] <= t or j == 0)
    s = m.SHOTS[i]
    fr = m.render(s, t)
    if i + 1 < len(m.SHOTS):
        nx = m.SHOTS[i + 1]
        d = m.MOVE[nx["id"]][4] / FPS
        if d and t > nx["start"] - d / 2:
            fr = Image.blend(fr, m.render(nx, t), m.ease((t - (nx["start"] - d / 2)) / d))
    if i > 0:
        d = m.MOVE[s["id"]][4] / FPS
        if d and t < s["start"] + d / 2:
            fr = Image.blend(m.render(m.SHOTS[i - 1], t), fr, m.ease((t - (s["start"] - d / 2)) / d))
    return fr


def prime(m, sids):
    """overlay masks are built from a shot's first drawing, as the posted build did"""
    for s in m.SHOTS:
        if s["id"] in sids:
            m.render(s, s["start"])


def neighbours(m, sid):
    ids = [s["id"] for s in m.SHOTS]
    i = ids.index(sid)
    return ids[max(0, i - 1):i + 2]


class Posted:
    """poora-final decoded forwards as rgb24 arrays"""
    def __init__(self, a, b):
        self.a, self.b = a, b
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(FINAL), "-vf",
                                   f"trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS", "-f", "rawvideo",
                                   "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)

    def __iter__(self):
        for f in range(self.a, self.b):
            buf = self.p.stdout.read(W * H * 3)
            if len(buf) < W * H * 3:
                raise SystemExit(f"posted decode ended at {f}")
            yield f, np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        self.p.stdout.close(); self.p.wait()


def baseline(keys):
    out = TE / "qa/baseline.json"
    res = json.load(open(out)) if out.exists() else {}
    for k in keys:
        scene, sid, a, b = SHOTS[k]
        m = module(scene)
        prime(m, neighbours(m, sid))
        f0 = SCENE[scene][1]
        rows = []
        for f, ref in Posted(a, b):
            im = m.frame_at((f - f0) / FPS)
            d = np.abs(np.asarray(im, np.int16) - ref.astype(np.int16)).max(2)
            # structure, not codec noise: 8x8 block means of the difference
            blk = np.abs(np.asarray(im, np.float32).mean(2) - ref.astype(np.float32).mean(2))
            blk = blk.reshape(H // 8, 8, W // 8, 8).mean((1, 3))
            rows.append((f, float(d.mean()), float(np.percentile(d, 99.9)), float(blk.max())))
            if f in (a, (a + b) // 2):
                Image.fromarray(np.hstack([np.asarray(im), ref])).resize((W, H // 1 * W // (2 * W) * 2 if False else 960)).save(TE / f"qa/base-{k}-{f}.jpg", quality=85)
        r = np.array(rows)
        w = r[r[:, 3].argmax()]
        res[k] = dict(frames=[a, b], mean=round(r[:, 1].mean(), 2), worst_mean=round(r[:, 1].max(), 2),
                      p999=round(r[:, 2].max(), 1), worst_block=round(w[3], 1), worst_block_frame=int(w[0]),
                      blocks_over_10=[int(x) for x in r[r[:, 3] > 10][:, 0]])
        print(k, json.dumps(res[k]), flush=True)
        json.dump(res, open(out, "w"), indent=1)


if __name__ == "__main__":
    if sys.argv[1] == "baseline":
        baseline(sys.argv[2:] or list(SHOTS))
