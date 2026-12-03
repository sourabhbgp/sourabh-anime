"""reviews/PAIR-ref-vs-ours.jpg after the full redraw: per beat, the reference frame LEFT and our full-size frame RIGHT.
Times are the reference times in FEELING.md / SHOTS.md. Run from the episode folder:
  python3 board/jobs-src/pair_ref.py [phone_out.png]   (phone_out: the same sheet at 1/4 size, for a phone-size look)"""
import subprocess, sys, tempfile, os
from PIL import Image
REF = "reference/ref-reel.mp4"
BEATS = [  # (reference second, our frame)
    (4.25, "S1-03r1"), (5.75, "S1-03Wr1"), (6.90, "S1-03Wr2"), (8.00, "S1-03g1"), (9.50, "S1-04Wr1"), (10.05, "S1-04Wr2"),
    (10.50, "S1-04r1"), (11.50, "S1-05r1"), (13.25, "S1-06r1"), (14.75, "S1-06r2"), (15.75, "S1-07r1"),
    (20.00, "S1-08r1"), (21.75, "S1-08r2"), (23.00, "S1-08r3")]
H = 640; GAP = 6; PAIRGAP = 28; PER_ROW = 7
def ref_frame(t, d):
    out = os.path.join(d, "r_%s.jpg" % t)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", REF, "-frames:v", "1", "-q:v", "2", out], check=True)
    return Image.open(out).convert("RGB")
def fit(im): return im.resize((int(im.width * H / im.height), H), Image.LANCZOS)
pairs = []
with tempfile.TemporaryDirectory() as d:
    for t, f in BEATS:
        a, b = fit(ref_frame(t, d)), fit(Image.open("board/frames/%s.png" % f).convert("RGB"))
        p = Image.new("RGB", (a.width + GAP + b.width, H), "white"); p.paste(a, (0, 0)); p.paste(b, (a.width + GAP, 0)); pairs.append(p)
rows = []
for i in range(0, len(pairs), PER_ROW):
    ps = pairs[i:i + PER_ROW]; w = sum(p.width for p in ps) + PAIRGAP * (len(ps) - 1)
    row = Image.new("RGB", (w, H), "white"); x = 0
    for p in ps: row.paste(p, (x, 0)); x += p.width + PAIRGAP
    rows.append(row)
W = max(r.width for r in rows)
out = Image.new("RGB", (W, H * len(rows) + PAIRGAP * (len(rows) - 1)), "white"); y = 0
for r in rows: out.paste(r, (0, y)); y += H + PAIRGAP
out.save("reviews/PAIR-ref-vs-ours.jpg", quality=90); print(out.size)
if len(sys.argv) > 1: out.resize((out.width // 4, out.height // 4), Image.LANCZOS).save(sys.argv[1])
