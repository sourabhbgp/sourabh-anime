# Contact sheet of an S1 render: one frame per shot (0.15 s after its cut, mid-shot for shots over 3 s as well),
# plus the in-shot pose swaps (smile drop, hall mid/down), labelled. Shot times are read from the generated
# composition (video/compositions/s1.html), so run make_s1.py first. Adapted from s7/cuts_sheet.py.
#   .venv-parler/bin/python video-p2/s1/cuts_sheet.py render/s1-v8.mp4 snap/v8-cuts-sheet.jpg   (paths from video-p2/s1)
import subprocess, sys, json, re
from pathlib import Path
from PIL import Image, ImageDraw
HERE = Path(__file__).resolve().parent
src, out = HERE / sys.argv[1], HERE / sys.argv[2]
html = (HERE.parents[1] / "video/compositions/s1.html").read_text()
shots = json.loads(re.search(r"const SHOTS = (\[.*?\]\]);", html).group(1))
panels = dict(re.findall(r"<!-- (\w+): (\S+)", html))
pts = []
for sid, t0, t1 in shots:
    pts.append((t0 + 0.15, f"{sid} {t0:.2f} {panels.get(sid, '').split('/')[-1]}"))
    if t1 - t0 > 3.0: pts.append(((t0 + t1) / 2, f"  {sid} mid"))
for lab, pat in [("j smile drop", r'P\("jdrop"\), \{ opacity: 1 \}, ([0-9.]+)'), ("m hall-mid", r'P\("mmid"\), \{ opacity: 1 \}, ([0-9.]+)'),
                 ("m hall-down", r'P\("mdown"\), \{ opacity: 1 \}, ([0-9.]+)')]:
    m = re.search(pat, html)
    if m: pts.append((float(m.group(1)) + 0.12, f"  {lab}"))
pts.sort()
W, H = 270, 480; cols = 8; rows = (len(pts) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 24)), "white"); d = ImageDraw.Draw(sheet)
tmp = HERE / "snap/_f.png"; tmp.parent.mkdir(exist_ok=True)
for i, (t, lab) in enumerate(pts):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(src), "-frames:v", "1", str(tmp)], check=True)
    im = Image.open(tmp).convert("RGB").resize((W, H)); x, y = (i % cols) * W, (i // cols) * (H + 24)
    sheet.paste(im, (x, y + 24)); d.text((x + 4, y + 6), f"{t:.2f} {lab}", fill="black")
tmp.unlink(); sheet.save(out, quality=88); print(out, len(pts), "frames")
