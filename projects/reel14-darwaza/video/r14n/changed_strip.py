"""r14n: contact strip of every changed range (r14m on top, r14n under it) > reviews/r14n/changed.png.
Replaced ranges: every 6th frame. Cuts: r14m from 12 frames before to 12 after the removed range (every 3rd), r14n the
same 24 kept frames round the join (every 3rd)."""
import subprocess
from PIL import Image, ImageDraw
TW, TH = 108, 192
DEL = [(1547, 1586), (1626, 1635), (2732, 2875), (3063, 3084)]
def to_n(f): return f - sum(b - a for a, b in DEL if b <= f)
REP = [("nearly S1 cab wave", 606, 655), ("nearly S15 airport head", 919, 927), ("nearly S6 age flare", 1095, 1110),
       ("nearly S4 Mummy 55 phone", 1507, 1512), ("nearly S5 face > trunk", 1945, 1966), ("n9 scene 9 (her face, door insert, his close, dead line)", 2406, 2732),
       ("n10 chair rise", 3000, 3039), ("n10 two-shot re-staged", 3462, 3572), ("n10 hand off the bell", 3720, 3756),
       ("n10 bow rise", 3840, 3858), ("n10 pallu wipe", 3900, 3982), ("n10 last picture heave", 4081, 4231)]
CUT = [("n9 scene 5 trims (-39, -9)", 1535, 1647), ("n9 cut: Rakhti hoon + colleague wide (-143)", 2720, 2887),
       ("n10 cut: door POV (-21)", 3051, 3096)]
rows_spec = []
for name, a, b in REP:
    rows_spec.append((f"{name}: r14m [{a}, {b}) top, r14n [{to_n(a)}, {to_n(b)}) bottom, every 6th", list(range(a, b, 6)),
                      [to_n(f) for f in range(a, b, 6)]))
for name, a, b in CUT:
    kept = [f for f in range(a, b) if not any(x <= f < y for x, y in DEL)]
    rows_spec.append((f"{name}: r14m [{a}, {b}) every 3rd top; r14n kept frames round the join(s) every 3rd bottom",
                      list(range(a, b, 3)), [to_n(f) for f in kept][::3]))
def frames(path, want):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={TW}:{TH}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE)
    out, f = {}, 0
    while True:
        b = p.stdout.read(TW * TH * 3)
        if len(b) < TW * TH * 3: break
        if f in want: out[f] = Image.frombuffer("RGB", (TW, TH), b)
        f += 1
    return out
M = frames("video/r14m/darwaza-r14m.mp4", {f for _, t, _ in rows_spec for f in t})
N = frames("video/r14n/darwaza-r14n.mp4", {f for _, _, bt in rows_spec for f in bt})
COLS = 32; rows = []
for title, top, bot in rows_spec:
    k = max(len(top), len(bot)); nr = (k + COLS - 1) // COLS
    im = Image.new("RGB", (COLS * TW, 22 + nr * 2 * TH + 6), (16, 16, 16)); d = ImageDraw.Draw(im)
    d.text((6, 4), title, fill=(240, 240, 240))
    for r_, lst in enumerate(([M[f] for f in top], [N[f] for f in bot])):
        for i, t in enumerate(lst):
            im.paste(t, ((i % COLS) * TW, 22 + ((i // COLS) * 2 + r_) * TH))
    rows.append(im)
sheet = Image.new("RGB", (COLS * TW, sum(r.height for r in rows)), (0, 0, 0)); y = 0
for r in rows: sheet.paste(r, (0, y)); y += r.height
sheet.save("reviews/r14n/changed.png"); print(sheet.size)
