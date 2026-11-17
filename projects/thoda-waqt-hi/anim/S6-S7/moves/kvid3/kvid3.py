# kvid3 (2026-11-17): S7 kitchen video model RAW, full frame. No compositing: upscale + retime only.
#   python kvid3.py sheets            -> pick/<clip>-full.png + pick/<clip>-act.png (every 2nd model frame)
#   python kvid3.py preview A B       -> ../../kitchen/kitchen-video3-preview.mp4 (left A, right B) + sheet-12fps.png
# Events (model frame index per clip) in events.json: {"clip": {"go": i, "reach": i, "tap": i, "bite": i}}
import json, pathlib, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
RAW = HERE.parent / "raw"
PROJ = HERE.parents[3]
WAV = PROJ / "audio/S6-S7/S6S7-v4-short.wav"
OUT = PROJ / "anim/S6-S7/kitchen/kitchen-video3-preview.mp4"
T0, T1 = 9.0, 12.6
FPS = 24


def frames(name):
    p = RAW / f"{name}.mp4"
    js = json.loads((RAW / f"{name}.json").read_text())
    T, h, w = js["shape"]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def tile(ims, cols, label=None):
    w, h = ims[0].size
    rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * w, rows * h), "black")
    d = ImageDraw.Draw(S)
    for i, im in enumerate(ims):
        S.paste(im, ((i % cols) * w, (i // cols) * h))
        if label:
            d.text(((i % cols) * w + 4, (i // cols) * h + 2), label[i], fill="yellow")
    return S


def sheets():
    (HERE / "pick").mkdir(exist_ok=True)
    for p in sorted(RAW.glob("kvid3-*.mp4")):
        F = frames(p.stem)
        idx = list(range(0, len(F), 2))
        full = [Image.fromarray(F[i]).resize((216, 384), Image.LANCZOS) for i in idx]
        tile(full, 9, [str(i) for i in idx]).save(HERE / "pick" / f"{p.stem}-full.png")
        H, W = F.shape[1:3]
        box = (int(W * .12), int(H * .30), int(W * .80), int(H * .64))   # faces, hands, kadhai, ladle
        act = [Image.fromarray(F[i]).crop(box).resize((340, 272), Image.LANCZOS) for i in idx]
        tile(act, 5, [str(i) for i in idx]).save(HERE / "pick" / f"{p.stem}-act.png")
        print(p.stem, F.shape)


def timeline(n, ev):
    """model frame for each drawing on twos (12 per s) across T0..T1, piecewise linear through the sound marks."""
    ts = [T0, 9.9, 10.4, 10.9, 11.7, T1]
    fs = [0, ev.get("go", 0), ev["reach"], ev["tap"], ev["bite"], ev.get("end", n - 1)]
    out = []
    for k in range(int(round((T1 - T0) * 12))):
        t = T0 + k / 12
        out.append(int(round(np.interp(t, ts, fs))))
    return out


def preview(a, b):
    ev = json.loads((HERE / "events.json").read_text())
    FA, FB = frames(a), frames(b)
    ia, ib = timeline(len(FA), ev[a]), timeline(len(FB), ev[b])
    up = lambda arr: np.asarray(Image.fromarray(arr).resize((1080, 1920), Image.LANCZOS))
    W = 1080 * 2 + 24
    vid = HERE / "_v.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x1920",
                          "-r", str(FPS), "-i", "-", "-ss", str(T0), "-t", str(T1 - T0), "-i", str(WAV),
                          "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "14", "-preset", "medium",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-shortest",
                          str(OUT)], stdin=subprocess.PIPE)
    cache = {}
    thumbs = []
    for k, (x, y) in enumerate(zip(ia, ib)):
        key = (x, y)
        if key not in cache:
            fr = np.zeros((1920, W, 3), np.uint8)
            fr[:, :1080] = up(FA[x]); fr[:, 1104:] = up(FB[y])
            cache = {key: fr}
        fr = cache[key]
        p.stdin.write(fr.tobytes()); p.stdin.write(fr.tobytes())   # on twos
        thumbs.append(Image.fromarray(fr).resize((W // 8, 240), Image.LANCZOS))
    p.stdin.close(); p.wait()
    lab = [f"{T0 + k / 12:.2f}s a{x} b{y}" for k, (x, y) in enumerate(zip(ia, ib))]
    tile(thumbs, 8, lab).save(HERE / "sheet-12fps.png")
    (HERE / "timeline.json").write_text(json.dumps({"A": a, "B": b, "a": ia, "b": ib}))
    print("wrote", OUT)


if __name__ == "__main__":
    {"sheets": lambda: sheets(), "preview": lambda: preview(sys.argv[2], sys.argv[3])}[sys.argv[1]]()
