"""qa45 proof: before/after sheets (v4>v5 S4, v5>v6 S5), audio identity, lengths. Run after the renders."""
import hashlib, json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
A = Path(__file__).resolve().parents[2]
OUT = A / "JOIN/work/qafix-all/qa45"; OUT.mkdir(parents=True, exist_ok=True)
W, H = 1080, 1920


def fr(p, t, fps):
    """frame of file p at file time t (frame index round(t*fps))."""
    n = int(round(t * fps))
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"select=eq(n\\,{n})", "-vsync", "0", "-frames:v", "1",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return Image.frombytes("RGB", (W, H), b)


def sheet(rows, out, box=None, sc=0.3, lab=""):
    tiles = []
    for name, ims in rows:
        tiles.append((name, [(im.crop(box) if box else im) for im in ims]))
    w, h = tiles[0][1][0].size
    w2, h2 = int(w * sc), int(h * sc)
    cols = max(len(r[1]) for r in tiles)
    S = Image.new("RGB", (cols * w2 + 80, len(tiles) * h2 + 24), "black")
    d = ImageDraw.Draw(S)
    d.text((4, 4), lab, fill="white")
    for r, (name, ims) in enumerate(tiles):
        d.text((4, 30 + r * h2), name, fill="yellow")
        for c, im in enumerate(ims):
            S.paste(im.resize((w2, h2), Image.LANCZOS), (80 + c * w2, 24 + r * h2))
    S.save(out, quality=90)


def a_md5(p):
    return hashlib.md5(subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(p), "-map", "0:a", "-f", "s16le", "-"])).hexdigest()


def nfr(p):
    return int(subprocess.check_output(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                                        "stream=nb_read_frames", "-of", "csv=p=0", str(p)]).decode().strip())


res = {}
# S4 title: S4 clock t -> file time t + 0.35
s4o, s4n = A / "S4/S4-v4.mp4", A / "S4/S4-v5.mp4"
ts = [4.9, 5.2, 5.5, 5.8, 6.2, 6.6, 6.88]
sheet([("v4", [fr(s4o, t + .35, 24) for t in ts]), ("v5", [fr(s4n, t + .35, 24) for t in ts])], OUT / "S19-N6-title-before-after.jpg",
      box=(0, 760, 1080, 1260), sc=0.42, lab="S4 title, S4 clock " + " ".join(f"{t:.2f}" for t in ts) + " (film = +110.017)")
im = fr(s4n, 6.5 + .35, 24).crop((0, 760, 1080, 1260)); d = ImageDraw.Draw(im)
d.line([(940, 0), (940, 500)], fill=(255, 0, 0), width=1); im.save(OUT / "N6-title-v5-1to1-rail940.png")
# S5: file time = t + 0.35
s5o, s5n = A / "S5/S5-v5.mp4", A / "S5/S5-v6.mp4"
t = 1.0
sheet([("v5", [fr(s5o, t + .35, 24)]), ("v6", [fr(s5n, t + .35, 24)])], OUT / "B10-hand-before-after.jpg", box=(540, 1000, 1080, 1540),
      sc=1.0, lab="S5-01 friend B at S5 t 1.00 (film 118.27), 1:1")
ts = [1.90, 1.96, 2.00, 2.04, 2.08, 2.13, 2.17, 2.21, 2.30]
sheet([("v5", [fr(s5o, t + .35, 24) for t in ts]), ("v6", [fr(s5n, t + .35, 24) for t in ts])], OUT / "N7-headturn-before-after.jpg",
      box=(40, 740, 360, 1060), sc=0.6, lab="S5-01 his head, S5 t " + " ".join(f"{t:.2f}" for t in ts))
ts = [3.40 + i / 24 for i in range(16)]
sheet([("v5", [fr(s5o, t + .35, 24) for t in ts]), ("v6", [fr(s5n, t + .35, 24) for t in ts])], OUT / "N7-mouth-before-after.jpg",
      box=(230, 830, 530, 1130), sc=0.4, lab="S5-02 'kya chal raha hai' every frame from S5 t 3.40")
for c in (2.4, 5.6, 10.0):
    ts = [c + k / 24 for k in range(-4, 5)]
    sheet([("v5", [fr(s5o, t + .35, 24) for t in ts]), ("v6", [fr(s5n, t + .35, 24) for t in ts])],
          OUT / f"N8-softcut-{c:.1f}-before-after.jpg", sc=0.16, lab=f"soft cut at S5 {c} every frame")
for k, (o, n) in {"S4-24": (s4o, s4n), "S4-30": (A / "S4/S4-v4-30fps.mp4", A / "S4/S4-v5-30fps.mp4"),
                  "S5-24": (s5o, s5n), "S5-30": (A / "S5/S5-v5-30fps.mp4", A / "S5/S5-v6-30fps.mp4")}.items():
    res[k] = dict(frames_old=nfr(o), frames_new=nfr(n), audio_pcm_identical=a_md5(o) == a_md5(n))
    print(k, res[k], flush=True)
(OUT / "checks.json").write_text(json.dumps(res, indent=1))
