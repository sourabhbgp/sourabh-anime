"""Step 2 segments (builder2): one scene of the reel, silent, on the reel clock, with 2 s handles both sides.

Shots, cut times, joins inside the scene, cameras and pose-fade times come from the approved step 1
(`anim/V3/build_v3.py`, imported unchanged). What changes is only what is drawn inside a shot: a scene's build passes
PLATES = {shot id: f(n) -> 941x1672 float RGB plate for reel frame n}, composed BEFORE the camera (as anim/S1 step 2).
Shots without an entry render exactly as step 1.

Handles: the scene's first shot is fully on from the handle start (the join INTO the scene, e.g. a time dissolve, is
the joiner's job, made from both segments); the last shot stays fully on to the handle end. Joins between shots inside
the scene are step 1's (soft n / dissolve d / hard). Cameras clamp at their ends inside the handles.

Output: anim/V3/step2/seg-<scene>.mov (1080x1920, 30 fps, ProRes 422 HQ, no audio) + seg-<scene>.json.
CLI (from the scene's build): [--strip T0 T1] [--frames t1,t2] [--jobs N]
"""
import json, math, subprocess, sys
from multiprocessing import get_context
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
V3 = HERE.parent
sys.path.insert(0, str(V3))
import build_v3 as V  # noqa: E402

FPS, FR, W, H = V.FPS, V.FR, V.W, V.H
B = V.B
HANDLE = 2.0
SCENES = {s["id"]: s for s in V.TJ["scenes"]}
PREFIX = {"S1": ("S1-",), "S2": ("S2-",)}


def scene_shots(scene):
    return [s for s in V.SHOTS if s["id"].startswith(PREFIX[scene])]


def render_arr(arr, box):
    """A 941x1672 (any 9:16-ish) float plate through a step 1 camera box (percent of the 9:16 area)."""
    im = Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8))
    pw, ph = im.size
    bw, bh = (pw, pw * 16 / 9) if pw / ph <= 9 / 16 else (ph * 9 / 16, ph)
    ox, oy = (pw - bw) / 2, (ph - bh) / 2
    x, y, w, h = box
    x0, y0 = ox + bw * x / 100, oy + bh * y / 100
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw * w / 100, y0 + bh * h / 100)),
                      dtype=np.float32)


class Seg:
    def __init__(self, scene, plates):
        self.scene = scene
        self.shots = scene_shots(scene)
        self.plates = plates
        sc = SCENES[scene]
        self.t0, self.t1 = sc["start"] - HANDLE, sc["end"] + HANDLE
        self.n0, self.n1 = round(self.t0 * FPS), round(self.t1 * FPS)

    def k(self, i, t):
        s = self.shots[i]
        k = 1.0
        j = s["join"]
        if i > 0 and j[0] != "hard":
            a0 = s["a"]
            a1 = s["t"] + j[1] * FR / 2 if j[0] == "soft" else s["t"] + j[1]
            k = V.cos_ease((t - a0) / (a1 - a0))
        if i + 1 < len(self.shots):
            n = self.shots[i + 1]
            if n["join"][0] != "hard":
                a0 = n["a"]
                a1 = n["t"] + n["join"][1] * FR / 2 if n["join"][0] == "soft" else n["t"] + n["join"][1]
                k = min(k, 1 - V.cos_ease((t - a0) / (a1 - a0)))
        return k

    def frame(self, n):
        t = n / FPS
        out = None
        last = len(self.shots) - 1
        for i, s in enumerate(self.shots):
            a = -1e9 if i == 0 else s["a"]
            b = 1e9 if i == last else s["b"]
            if not (a - 1e-9 <= t < b):
                continue
            k = self.k(i, t)
            if k <= 1e-4:
                continue
            box = V.cam_box(s, min(max(t, s["a"]), s["b"]))
            if s["id"] in self.plates:
                img = render_arr(self.plates[s["id"]](n), box)
            else:
                img = None
                for name, wgt in zip(s["plates"], V.weights(s, t)):
                    if wgt > 1e-4:
                        r = V.render_plate(name, box) * wgt
                        img = r if img is None else img + r
            out = img * k if out is None else out + img * k
        return np.clip(out + 0.5, 0, 255).astype(np.uint8)


_SEG = None


def _fn(n):
    return _SEG.frame(n).tobytes()


def main(scene, plates, here):
    global _SEG
    seg = _SEG = Seg(scene, plates)
    argv = sys.argv
    if "--frames" in argv:
        d = here / "_frames"; d.mkdir(exist_ok=True)
        for t in map(float, argv[argv.index("--frames") + 1].split(",")):
            Image.fromarray(seg.frame(round(t * FPS))).save(d / f"t{t:07.3f}.png")
        return
    if "--strip" in argv:
        i = argv.index("--strip")
        a, b = round(float(argv[i + 1]) * FPS), round(float(argv[i + 2]) * FPS)
        d = here / "_strip"; d.mkdir(exist_ok=True)
        for n in range(a, b):
            Image.fromarray(seg.frame(n)).save(d / f"f{n:05d}_{n / FPS:07.3f}.png")
        return
    out = HERE / f"seg-{scene}.mov"
    jobs = int(argv[argv.index("--jobs") + 1]) if "--jobs" in argv else 4
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-c:v", "prores_ks", "-profile:v", "3", "-pix_fmt", "yuv422p10le", "-vendor", "apl0", str(out)],
        stdin=subprocess.PIPE)
    with get_context("fork").Pool(jobs) as pool:
        for k, buf in enumerate(pool.imap(_fn, range(seg.n0, seg.n1), chunksize=4)):
            enc.stdin.write(buf)
            if k % 150 == 0:
                print("frame", seg.n0 + k, "/", seg.n1, flush=True)
    enc.stdin.close()
    enc.wait()
    json.dump(dict(scene=scene, shots=[x["id"] for x in seg.shots], file=out.name, handle=HANDLE,
                   clock="reel seconds; frame k of the mov = reel frame first_frame + k", start=round(seg.t0, 3), end=round(seg.t1, 3), handles=HANDLE,
                   scene_start=SCENES[scene]["start"], scene_end=SCENES[scene]["end"],
                   first_frame=seg.n0, frames=seg.n1 - seg.n0, fps=FPS, size=[W, H],
                   note="reel clock; frame k of the .mov = reel frame first_frame + k. The first shot is fully on from "
                        "the start and the last shot to the end: the joins into and out of the scene are made by the "
                        "joiner exactly as step 1 (build_v3.py)."),
              open(HERE / f"seg-{scene}.json", "w"), indent=1)
    print("wrote", out, seg.n1 - seg.n0, "frames")
