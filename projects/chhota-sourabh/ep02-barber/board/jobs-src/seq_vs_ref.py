"""reviews/SEQ-vs-ref.jpg: each panel of the two sequence sheets next to its reference frame (reference LEFT, ours RIGHT).
Row 1 = SEQ-hope panels 1 to 6, row 2 = SEQ-betrayal panels 1 to 6. Run from the episode folder:
  python3 board/jobs-src/seq_vs_ref.py [cells_dir]     (cells_dir: also save each cell there, for phone checks)"""
import subprocess, sys, tempfile, os
from PIL import Image
REF = "reference/ref-reel.mp4"
T = {"SEQ-hope": [4.25, 5.75, 6.90, 8.00, 9.50, 10.05], "SEQ-betrayal": [10.50, 11.50, 13.25, 15.75, 20.00, 21.75]}
H = 640; GAP = 6; PAIRGAP = 28
def ref_frame(t, d):
    out = os.path.join(d, "r_%s.jpg" % t)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", REF, "-frames:v", "1", "-q:v", "2", out], check=True)
    return Image.open(out).convert("RGB")
def cells(path):
    im = Image.open(path).convert("RGB"); W, Hh = im.size; cw, ch = W / 3, Hh / 2; m = int(W * 0.008)
    return [im.crop((int(c * cw) + m, int(r * ch) + m, int((c + 1) * cw) - m, int((r + 1) * ch) - m)) for r in range(2) for c in range(3)]
def fit(im): return im.resize((int(im.width * H / im.height), H), Image.LANCZOS)
rows = []
with tempfile.TemporaryDirectory() as d:
    for name, times in T.items():
        cs = cells("board/frames/%s.png" % name)
        if len(sys.argv) > 1:
            os.makedirs(sys.argv[1], exist_ok=True)
            for i, c in enumerate(cs): c.save(os.path.join(sys.argv[1], "%s-%d.png" % (name, i + 1)))
        pairs = []
        for t, c in zip(times, cs):
            a, b = fit(ref_frame(t, d)), fit(c)
            p = Image.new("RGB", (a.width + GAP + b.width, H), "white"); p.paste(a, (0, 0)); p.paste(b, (a.width + GAP, 0)); pairs.append(p)
        w = sum(p.width for p in pairs) + PAIRGAP * (len(pairs) - 1)
        row = Image.new("RGB", (w, H), "white"); x = 0
        for p in pairs: row.paste(p, (x, 0)); x += p.width + PAIRGAP
        rows.append(row)
W = max(r.width for r in rows)
out = Image.new("RGB", (W, H * len(rows) + PAIRGAP * (len(rows) - 1)), "white"); y = 0
for r in rows: out.paste(r, (0, y)); y += H + PAIRGAP
out.save("reviews/SEQ-vs-ref.jpg", quality=90); print(out.size)
