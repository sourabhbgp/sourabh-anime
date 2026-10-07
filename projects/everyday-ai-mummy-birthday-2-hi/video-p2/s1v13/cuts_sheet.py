# Contact sheet of an S1 v13 render: one frame per shot (0.15 s after its cut), mid-shot for shots over 3 s, the blink
# poses (E1/E2), the spoon fall, the clang jolt, the freeze, the title and "Ek ghanta pehle". Times from times.json.
#   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-p2/s1v13/cuts_sheet.py render/s1v13-draft1.mp4 snap/draft1-sheet.jpg
import subprocess, sys, json
from pathlib import Path
from PIL import Image, ImageDraw
HERE = Path(__file__).resolve().parent
src, out = HERE / sys.argv[1], HERE / sys.argv[2]
T = json.load(open(HERE / "times.json"))
pts = []
for sid, key, t0, t1 in T["SHOTS"]:
    pts.append((t0 + 0.15, f"{sid} {key.split('/')[-1]}"))
    if t1 - t0 > 3.0: pts.append(((t0 + t1) / 2, f"  {sid} mid"))
pts += [(3.35, "  E1 half"), (3.47, "  E2 closed"), (4.30, "  closed"), (T["CRASH"] + 0.01, "  clang frame (jolt, old face)"), (T["STARTLE"] + 0.01, "  startle +2f"),
        (T["HER_ON"] + 0.6, "  talking"), (T["FREEZE"] + 0.05, "  FREEZE flash"), (T["FREEZE"] + 1.5, "  PART 2"), (T["EKG_AT"] + 0.6, "  Ek ghanta pehle"), (T["DUR"] - 0.1, "  end")] + ([(T["RISE"] + 0.1, "  rise-mid")] if T["RISE"] else [])
pts.sort()
W, H = 270, 480; cols = 7; rows = (len(pts) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 24)), "white"); d = ImageDraw.Draw(sheet)
tmp = HERE / "snap/_f.png"; tmp.parent.mkdir(exist_ok=True)
for i, (t, lab) in enumerate(pts):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(src), "-frames:v", "1", str(tmp)], check=True)
    im = Image.open(tmp).convert("RGB").resize((W, H)); x, y = (i % cols) * W, (i // cols) * (H + 24)
    sheet.paste(im, (x, y + 24)); d.text((x + 4, y + 6), f"{t:.2f} {lab}", fill="black")
tmp.unlink(); sheet.save(out, quality=88); print(out, len(pts), "frames")
