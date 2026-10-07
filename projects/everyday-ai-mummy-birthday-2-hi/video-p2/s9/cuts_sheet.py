# Contact sheet of the S9 render: one frame per shot (0.15 s after its cut), one just after every hard swap, and the mouth
# frames on the flap windows (a wide-open frame per talking shot), labelled. From video-p2/s9:
#   .venv-parler python cuts_sheet.py render/s9-v3.mp4 snap/v3-cuts-sheet.jpg
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
HERE = Path(__file__).resolve().parent
src, out = HERE / sys.argv[1], HERE / sys.argv[2]
sys.path.insert(0, str(HERE)); import make_s9 as m
pts = []
for s in m.SHOTS:
    pts.append((s[2] + 0.15, f"{s[0]} {s[2]:.2f} {m.asset(s[1]).split('/')[-1]}"))
    for pose, on, off in s[7]:
        pts.append((on + 0.12, f"  {s[0]} -> {m.asset(pose).split('/')[-1]} {on:.2f}"))
        if off: pts.append((off + 0.12, f"  {s[0]} back {off:.2f}"))
    if s[6] and m.MOUTH_OK[s[6]]:               # the widest mouth frame of this shot's flap
        st = m.flap_states(s[6], s[2], s[3])
        if st and max(st) > 0: k = st.index(max(st)); pts.append((s[2] + k / 30 + 0.01, f"  {s[0]} flap state {max(st)}"))
pts.append((m.DUR - 0.75, "end hold")); pts.append((m.DUR - 0.05, "fade"))
pts.sort()
W, H = 270, 480; cols = 8; rows = (len(pts) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 24)), "white"); d = ImageDraw.Draw(sheet)
tmp = HERE / "snap/_f.png"
for i, (t, lab) in enumerate(pts):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(src), "-frames:v", "1", str(tmp)], check=True)
    im = Image.open(tmp).convert("RGB").resize((W, H)); x, y = (i % cols) * W, (i // cols) * (H + 24)
    sheet.paste(im, (x, y + 24)); d.text((x + 4, y + 6), f"{t:.2f} {lab}", fill="black")
tmp.unlink(); sheet.save(out, quality=88); print(out, len(pts), "frames")
