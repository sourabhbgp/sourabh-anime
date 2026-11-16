"""Thoda Waqt S1 motion pilot: version A (FINAL, unchanged: build_slideshow_vA.py) with the weather layers on three
shots: shot 2 (S1-01), shot 4 (S1-03c/d), shot 13 (S1-07t). Every other shot renders exactly as version A.

Layers (layers.py, one clock = scene time): rain (3 depths, screen space, behind/in front by the shot's mattes, never
on faces), rings and splashes on the wet ground, drips, hair and the skirt hem in the light left-to-right breeze as
held drawings (one every 3 frames). Per-shot settings: shots.py.

Run (repo root python with numpy, scipy, PIL: .venv-parler):
  python build_motion_pilot.py            -> S1-motion-pilot.mp4 + the three shot clips
  python build_motion_pilot.py --still T  -> work/still_T.png (one frame) and work/still_T_vA.png
  python build_motion_pilot.py --checks   -> work/checks/*.png + checks.json (changed pixels, tip travel, rain on
                                             faces, rain clock across joins, phone-size sheet)
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
_argv = sys.argv
sys.argv = [sys.argv[0]]
import build_slideshow_vA as vA          # noqa: E402  (imports the approved version A unchanged)
sys.argv = _argv
import layers as L                       # noqa: E402
import shots as S                        # noqa: E402
L.WIND = 1                               # the pilot ran with the wind toward picture RIGHT
L.GUST_FLOOR = None                      # and with the pilot's gust (no steady floor)

W, H = vA.W, vA.H
PILOT = {2: "S1-01", 4: "S1-03c", 13: "S1-07t"}
PILOT_PLATES = {"S1-01", "S1-03c", "S1-03d", "S1-07t"}
OUT = HERE.parent / "S1-motion-pilot.mp4"
CLIPS = {2: "S1-motion-pilot-shot02-S1-01.mp4", 4: "S1-motion-pilot-shot04-S1-03cd.mp4",
         13: "S1-motion-pilot-shot13-S1-07t.mp4"}

_cfg = {}


def cfg(name):
    if name not in _cfg:
        im = vA.plate(name)[0]
        _cfg[name] = S.build(name, np.asarray(im))
        _cfg[name]["plate"] = np.asarray(im).astype(np.float32)
    return _cfg[name]


_anim = {}


def animated_plate(name, t):
    """The plate at scene time t with hair/hem (held drawings), rings and drips (plate space), uint8."""
    key = (name, round(t * 24))
    if key in _anim:
        return _anim[key]
    c = cfg(name)
    base = c["plate"]
    out = base.copy()
    th = L.held_time(t)
    for f in c["flutters"]:
        f.apply(out, base, c["fills"], th)
    Hh, Ww = base.shape[:2]
    add = np.zeros((Hh, Ww, 3), np.float32)
    if c["ground"] is not None:
        add += c["ground"].draw(t, Hh, Ww, c["light"])
    if c["drips"] is not None:
        add += c["drips"].draw(t, Hh, Ww)
    add = np.clip(add, 0, 1)
    out = 255.0 - (255.0 - out) * (1.0 - add)
    res = np.clip(out + 0.5, 0, 255).astype(np.uint8)
    if len(_anim) > 8:
        _anim.clear()
    _anim[key] = res
    return res


def crop_px(name, box):
    _, ox, oy, bw, bh = vA.plate(name)
    x, y, w, h = box
    x0, y0 = ox + bw * x / 100, oy + bh * y / 100
    return x0, y0, x0 + bw * w / 100, y0 + bh * h / 100


def render_arr(arr, name, box):
    """Like vA.render_plate, for an animated plate (uint8 RGB) -> float 0..1."""
    return vA.LIN[np.asarray(Image.fromarray(arr).resize((W, H), Image.LANCZOS, box=crop_px(name, box)))]


def render_float(a, name, box):
    """A float plate-space map (H, W) through the camera crop -> (H, W) screen."""
    return np.asarray(Image.fromarray(a.astype(np.float32), "F").resize((W, H), Image.BILINEAR,
                                                                         box=crop_px(name, box)))


_rain = {}


def rain_layers(t, geo_screen):
    key = (round(t * 24), geo_screen)
    if key not in _rain:
        if len(_rain) > 6:
            _rain.clear()
        _rain[key] = {k: L.rain_alpha(t, W, H, k, geo_screen) for k in ("far", "mid", "near")}
    return _rain[key]


def rain_rgb(s, t, plates_w):
    """Screen-space rain (H, W, 3) 0..1 for pilot shot s at t: occluded by the shot's mattes, off faces, lit by the
    shot's own light."""
    acc = np.zeros((H, W, 3), np.float32)
    for name, kw in plates_w:
        c = cfg(name)
        box = vA.FULL if name in s["fixed"] else vA.plate_box(s, t, name)
        geo = None
        if c["geo"] is not None:
            _, vx, vy, k = c["geo"]
            x0, y0, x1, y1 = crop_px(name, box)
            geo = ("vp", round((vx - x0) / (x1 - x0) * W, 1), round((vy - y0) / (y1 - y0) * H, 1), k)
        lay = rain_layers(t, geo)
        light = np.stack([render_float(c["light"][..., i], name, box) for i in range(3)], -1)
        keep = 1 - np.clip(render_float(c["keep"], name, box), 0, 1) if c["keep"] is not None else 1.0
        a = lay["near"].copy()
        for k in ("far", "mid"):
            m = c["mattes"].get(k)
            a += lay[k] * ((1 - np.clip(render_float(m, name, box), 0, 1)) if m is not None else 1.0)
        acc += kw * (np.clip(a * keep, 0, 1)[..., None] * light)
    return np.clip(acc, 0, 1)


def render_shot(s, t, motion=True):
    img = None
    pw = list(zip(s["plates"], vA.weights(s, t)))
    for name, k in pw:
        if k <= 1e-4:
            continue
        box = vA.FULL if name in s["fixed"] else vA.plate_box(s, t, name)
        if motion and name in PILOT_PLATES:
            a = render_arr(animated_plate(name, t), name, box) * k
        else:
            a = vA.render_plate(name, box) * k
        img = a if img is None else img + a
    if motion and s["n"] in PILOT:
        r = rain_rgb(s, t, [(n, k) for n, k in pw if k > 1e-4])
        img = 1 - (1 - np.clip(img, 0, 1)) * (1 - r)
    return img


def frame(t, motion=True):
    """vA.frame with the motion layers on the pilot shots (same joins, weights and cameras)."""
    t = min(t, vA.SCENE_END - 1e-6)
    out = None
    n = len(vA.SHOTS)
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
        img = render_shot(s, t, motion) * k
        out = img if out is None else out + img
    return np.clip(vA.to_srgb(out) + 0.5, 0, 255).astype(np.uint8)


def shot_span(n):
    s = vA.SHOTS[n - 1]
    return vA.vis(s["start"], s["end"], n == 1, n == len(vA.SHOTS))


def render_full():
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                         "csv=p=0", str(vA.AUDIO)]).decode())
    nframes = round(dur * 24)
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24",
         "-i", "-", "-i", str(vA.AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow",
         "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
         str(OUT)], stdin=subprocess.PIPE)
    end_frame = round(vA.SCENE_END * 24)
    last = None
    for n in range(nframes):
        if n >= end_frame and last is not None:
            enc.stdin.write(last)
            continue
        last = frame(n / 24).tobytes()
        enc.stdin.write(last)
        if n % 96 == 0:
            print(f"  {n / 24:.1f} s", flush=True)
    enc.stdin.close()
    enc.wait()
    print("wrote", OUT)
    for n, name in CLIPS.items():
        a, b = shot_span(n)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", str(OUT),
                        "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac",
                        "-b:a", "192k", "-movflags", "+faststart", str(HERE.parent / name)], check=True)
        print("wrote", name, f"{a:.2f} to {b:.2f}")


if __name__ == "__main__":
    if "--still" in sys.argv:
        t = float(sys.argv[sys.argv.index("--still") + 1])
        (HERE / "work").mkdir(exist_ok=True)
        Image.fromarray(frame(t)).save(HERE / "work" / f"still_{t:.2f}.png")
        Image.fromarray(frame(t, motion=False)).save(HERE / "work" / f"still_{t:.2f}_vA.png")
    elif "--checks" in sys.argv:
        import checks
        checks.run(sys.modules[__name__])
    else:
        render_full()
