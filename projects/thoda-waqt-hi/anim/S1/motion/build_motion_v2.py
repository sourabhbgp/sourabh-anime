"""Thoda Waqt S1 motion v2: motion v1 with the wind twice as strong and his hair moving (2026-11-16, Sourabh on v1:
"I still can't see the wind; I can't see the hair moving ... whatever we have, make it twice").

- Every travel x2 (leaves, creepers, plants, her hair and hem, her skirt), flutter faster (layers.TEMPO 1.3, the
  hair-wind 'steady' row), held drawings every 2 frames (layers.HOLD 2: twice the travel, steps stay under 7 px),
  the rain slants a bit more (layers.SLANT).
- His wet hair is a new cut-out layer on every plate where it is seen (shots_v2.HIS_HAIR): outer strands and tips
  move, the mass a little, roots pinned, the face never (shots_v2.FEATURES).
Everything else is v1 (build_motion_v1.py), unchanged. Run with .venv-parler:
  python build_motion_v2.py [--fps 30] [--jobs 4]  -> ../S1-motion-v2.mp4 (or ../S1-motion-v2-30fps.mp4)
  python build_motion_v2.py --still T              -> work/v2/still_T.png and still_T_vA.png
  python build_motion_v2.py --checks               -> work/v2/checks/ and work/v2/checks.json
"""
import json, math, os, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
_argv = sys.argv
sys.argv = [sys.argv[0]]
import build_slideshow_vA as vA          # noqa: E402  (version A, with the creep ending as its default)
sys.argv = _argv
# 2026-11-16 (Sourabh, during v2): the final shot uses his quiet-crying drawings, applied to the ORIGINAL S1-08b/c:
# push plate S1-08b4q, final frame S1-08c4q (S1-08b3/c3 no longer used). Swapped here only; version A is untouched.
FINAL = {"S1-08b3": "S1-08b4q", "S1-08c3": "S1-08c4q"}
for _old, _new in FINAL.items():
    vA.PLATE_PATHS[_new] = vA.RECUT / f"{_new}.png"
_last = vA.SHOTS[-1]
_last["plates"] = [FINAL.get(n, n) for n in _last["plates"]]
_last["ids"] = [FINAL.get(n, n) for n in _last["ids"]]
_last["fixed"] = {FINAL.get(n, n) for n in _last["fixed"]}
import layers as L                       # noqa: E402
import shots as S                        # noqa: E402
import shots_v2 as S2                    # noqa: E402


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


RFPS = int(arg("--fps", 24))
L.RFPS = RFPS
L.WIND = -1
L.HOLD = 2
L.TEMPO = 1.3
L.SLANT = (0.10, 0.08)
VER = "v2"
CHECK_DIR = HERE / "work" / VER
W, H = vA.W, vA.H
OUT = HERE.parent / ("S1-motion-v2.mp4" if RFPS == 24 else f"S1-motion-v2-{RFPS}fps.mp4")
PLATES = sorted({p for s in vA.SHOTS for p in s["plates"]})

_cfg = {}


def cfg(name):
    if name not in _cfg:
        if len(_cfg) >= 6:                       # keep memory low: at most 6 plates' settings at once
            _cfg.pop(next(iter(_cfg)))
        im = vA.plate(name)[0]
        _cfg[name] = S2.build_v2(name, np.asarray(im))
        _cfg[name]["plate"] = np.asarray(im).astype(np.float32)
    return _cfg[name]


_anim = {}


def animated_plate(name, t, weather=True):
    """The plate at scene time t: leaves, hair, hem (held drawings), then rings and drips (plate space), uint8."""
    key = (name, round(t * RFPS), weather)
    if key in _anim:
        return _anim[key]
    c = cfg(name)
    base = c["plate"]
    out = base.copy()
    th = L.held_time(t)
    for lv, fill in c["leaves"]:
        lv.apply(out, base, fill, th)
    for f in c["flutters"]:
        f.apply(out, base, c["fills"], th)
    if weather:
        Hh, Ww = base.shape[:2]
        add = np.zeros((Hh, Ww, 3), np.float32)
        if c["ground"] is not None:
            add += c["ground"].draw(t, Hh, Ww, c["light"])
        if c["drips"] is not None:
            add += c["drips"].draw(t, Hh, Ww)
        add = np.clip(add, 0, 1)
        out = 255.0 - (255.0 - out) * (1.0 - add)
    res = np.clip(out + 0.5, 0, 255).astype(np.uint8)
    if len(_anim) > 10:
        _anim.clear()
    _anim[key] = res
    return res


def crop_px(name, box):
    _, ox, oy, bw, bh = vA.plate(name)
    x, y, w, h = box
    x0, y0 = ox + bw * x / 100, oy + bh * y / 100
    return x0, y0, x0 + bw * w / 100, y0 + bh * h / 100


def render_arr(arr, name, box):
    return vA.LIN[np.asarray(Image.fromarray(arr).resize((W, H), Image.LANCZOS, box=crop_px(name, box)))]


def render_float(a, name, box):
    return np.asarray(Image.fromarray(a.astype(np.float32), "F").resize((W, H), Image.BILINEAR,
                                                                         box=crop_px(name, box)))


_rain = {}


def rain_layers(t, geo_screen):
    key = (round(t * RFPS), geo_screen)
    if key not in _rain:
        if len(_rain) > 6:
            _rain.clear()
        _rain[key] = {k: L.rain_alpha(t, W, H, k, geo_screen) for k in ("far", "mid", "near")}
    return _rain[key]


def keep_screen(s, tcam, plates_w):
    """Screen mask 0..1 of the faces of shot s (its plates' keepouts through the camera)."""
    k = np.zeros((H, W), np.float32)
    for name, _kw in plates_w:
        c = cfg(name)
        if c["keep"] is not None and c["keep"].any():
            k = np.maximum(k, np.clip(render_float(c["keep"], name, vA.box_for(s, tcam, name)), 0, 1))
    return k


def rain_rgb(s, tcam, tw, plates_w, keep_all=None):
    """Screen-space rain (H, W, 3) 0..1 for shot s: camera at tcam, weather at tw; behind people by the plate's
    mattes, never on faces, lit by the plate's own light."""
    acc = np.zeros((H, W, 3), np.float32)
    keep = 1 - keep_screen(s, tcam, plates_w)   # every visible drawing's face (two drawings cross-fading)
    for name, kw in plates_w:
        c = cfg(name)
        box = vA.box_for(s, tcam, name)
        geo = None
        if c["geo"] is not None:
            _, vx, vy, k = c["geo"]
            x0, y0, x1, y1 = crop_px(name, box)
            geo = ("vp", round((vx - x0) / (x1 - x0) * W, 1), round((vy - y0) / (y1 - y0) * H, 1), k)
        lay = rain_layers(tw, geo)
        light = np.stack([render_float(c["light"][..., i], name, box) for i in range(3)], -1)
        a = lay["near"] * c.get("near_gain", 1.0)
        for k in ("far", "mid"):
            m = c["mattes"].get(k)
            a = a + lay[k] * ((1 - np.clip(render_float(m, name, box), 0, 1)) if m is not None else 1.0)
        if keep_all is not None:
            a = a * keep_all                     # during a join: never on the OTHER shot's faces either
        acc += kw * (np.clip(a * keep, 0, 1)[..., None] * light)
    return np.clip(acc, 0, 1)


def render_shot(s, tcam, tw, motion=True, keep_all=None):
    img = None
    pw = list(zip(s["plates"], vA.weights(s, tcam)))
    for name, k in pw:
        if k <= 1e-4:
            continue
        box = vA.box_for(s, tcam, name)
        if motion:
            a = render_arr(animated_plate(name, tw), name, box) * k
        else:
            a = vA.render_plate(name, box) * k
        img = a if img is None else img + a
    if motion:
        r = rain_rgb(s, tcam, tw, [(n, k) for n, k in pw if k > 1e-4], keep_all)
        img = 1 - (1 - np.clip(img, 0, 1)) * (1 - r)
    return img


def active(t):
    """The shots on screen at t: [(shot, weight, camera time)]. After the cut the last shot stays on screen and its
    camera keeps creeping (vA.CREEP)."""
    tcam_last = t
    t = min(t, vA.SCENE_END - 1e-6)
    n = len(vA.SHOTS)
    act = []
    for i, s in enumerate(vA.SHOTS):
        a, b = vA.vis(s["start"], s["end"], i == 0, i == n - 1)
        if not (a <= t < b):
            continue
        k = 1.0
        xa, xb = vA.xd(s["start"]), vA.xd(s["end"])
        if i > 0 and t < s["start"] + xa / 2:
            k = vA.ease("inout", (t - a) / xa)
        if i < n - 1 and t > s["end"] - xb / 2:
            k = min(k, 1 - vA.ease("inout", (t - (s["end"] - xb / 2)) / xb))
        if k <= 1e-4:
            continue
        act.append((s, k, tcam_last if i == n - 1 else t))
    return act


def join_keep(act):
    """During a join: one screen mask of every visible face (rain stays off all of them)."""
    keep_all = np.ones((H, W), np.float32)
    for s, _k, tc in act:
        pw = [(nm, w) for nm, w in zip(s["plates"], vA.weights(s, tc)) if w > 1e-4]
        keep_all *= 1 - keep_screen(s, tc, pw)
    return keep_all


def frame(t, motion=True):
    """vA.frame with the weather (tw = the weather clock, never stops)."""
    tw = t
    out = None
    act = active(t)
    keep_all = None
    if motion and len(act) > 1:                  # a join: every visible face keeps the rain off
        keep_all = join_keep(act)
    for s, k, tc in act:
        img = render_shot(s, tc, tw, motion, keep_all) * k
        out = img if out is None else out + img
    return np.clip(vA.to_srgb(out) + 0.5, 0, 255).astype(np.uint8)


def shot_span(n):
    s = vA.SHOTS[n - 1]
    return vA.vis(s["start"], s["end"], n == 1, n == len(vA.SHOTS))


def nframes_total():
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                         "csv=p=0", str(vA.AUDIO)]).decode())
    return round(dur * RFPS)


def render_chunk(job):
    f0, f1, path = job
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(RFPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", path],
        stdin=subprocess.PIPE)
    for n in range(f0, f1):
        enc.stdin.write(frame(n / RFPS).tobytes())
        if (n - f0) % 48 == 0:
            print(f"  [{os.getpid()}] {n / RFPS:.1f} s", flush=True)
    enc.stdin.close()
    enc.wait()
    return path


def render_full(jobs):
    from multiprocessing import get_context
    N = nframes_total()
    tmp = Path(tempfile.mkdtemp(prefix="s1v2_", dir=str(HERE / "work")))
    cuts = [round(N * k / jobs) for k in range(jobs + 1)]
    work = [(cuts[k], cuts[k + 1], str(tmp / f"part{k:02d}.mp4")) for k in range(jobs)]
    with get_context("spawn").Pool(jobs) as pool:
        parts = pool.map(render_chunk, work)
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(vA.AUDIO),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", str(OUT)], check=True)
    for p in parts:
        os.remove(p)
    lst.unlink()
    tmp.rmdir()
    print("wrote", OUT, N, "frames")


if __name__ == "__main__":
    if "--still" in sys.argv:
        t = float(arg("--still", 0))
        CHECK_DIR.mkdir(parents=True, exist_ok=True)
        Image.fromarray(frame(t)).save(CHECK_DIR / f"still_{t:.2f}.png")
        Image.fromarray(frame(t, motion=False)).save(CHECK_DIR / f"still_{t:.2f}_vA.png")
    elif "--checks" in sys.argv:
        import checks_v1
        checks_v1.run(sys.modules[__name__])
    else:
        render_full(int(arg("--jobs", 4)))
