"""qa1: v11 vs v12 frame pairs for every Scene 1 item and the qa1 section of anim/JOIN/qafix-all.html (:8771).
The section sits between <!-- qa1 start --> and <!-- qa1 end -->; other workers' sections are left as they are.
Run after the v12 render:  python page_section.py
"""
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ANIM = HERE.parents[1]
PAGE = ANIM / "JOIN" / "qafix-all.html"
PAIRS = HERE / "pairs"
PAIRS.mkdir(exist_ok=True)
V11, V12 = ANIM / "S1" / "S1-motion-v11.mp4", ANIM / "S1" / "S1-motion-v12.mp4"

# item, what, frames (24 fps) shown v11 above v12
ITEMS = [
    ("S1", "shot 2 > 3: hard cut at 3.875 (no small head inside the big face)", [90, 91, 92, 93]),
    ("S2", "shot 7 brows: hard swap at 14.667 (no doubled brow)", [350, 351, 352, 353]),
    ("S3", "shot 8: camera 20% right on the outpainted plate, umbrella inside x 940", [412, 425, 440]),
    ("S4", "shot 9: his feet stay beside her boot", [458, 462, 466, 472]),
    ("S5", "shot 10: hand closes as a hard swap at 21.333 (no ghost fingers)", [506, 509, 511, 512]),
    ("S6", "shot 11: the fist carries over and loosens as his eyes drop", [528, 540, 544, 547]),
    ("S7", "shot 11 > 12: hard cut at 23.583 (no double head)", [564, 565, 566]),
    ("B7", "shot 13: hands flat on the thighs (as in the close-up)", [600, 650, 690]),
    ("S8", "shot 14: the tear on his hand is clear water", [735, 760]),
    ("N1", "shot 14: one half-curled grip (30.667, 2 fr) before the fists", [735, 736, 738]),
]
CROP = {"S8": (60, 700, 600, 1240), "B7": (300, 900, 840, 1440), "N1": (0, 500, 1080, 1500)}


def grab(path, n):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"select=eq(n\\,{n})", "-vsync", "0",
                          "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True,
                         check=True).stdout
    from io import BytesIO
    return Image.open(BytesIO(out)).convert("RGB")


def pair(item, frames):
    crop = CROP.get(item)
    tw = 300 if crop is None else 360
    rows = []
    for lab, src in (("v11", V11), ("v12", V12)):
        row = []
        for n in frames:
            im = grab(src, n)
            if crop:
                im = im.crop(crop)
            th = round(tw * im.size[1] / im.size[0])
            row.append((im.resize((tw, th), Image.LANCZOS), f"{lab} f{n} {n / 24:.3f}s"))
        rows.append(row)
    th = rows[0][0][0].size[1]
    sheet = Image.new("RGB", (tw * len(frames), 2 * th + 8), "black")
    d = ImageDraw.Draw(sheet)
    for r, row in enumerate(rows):
        for c, (im, cap) in enumerate(row):
            sheet.paste(im, (c * tw, r * (th + 8)))
            d.rectangle((c * tw, r * (th + 8), c * tw + 150, r * (th + 8) + 16), fill="black")
            d.text((c * tw + 4, r * (th + 8) + 3), cap, fill="yellow")
    p = PAIRS / f"{item}.jpg"
    sheet.save(p, quality=88)
    return p


def section():
    rel = lambda p: "../" + p.relative_to(ANIM).as_posix()     # the page is in anim/JOIN
    h = ['<section id="qa1"><h2>qa1: Scene 1 (S1 v11 to v12)</h2>',
         '<p>Top row v11, bottom row v12. Codex art changes are shown first as plate before/after.</p>']
    for name, what in (("S1-07t", "B7 hands flat (Codex, hands only)"),
                       ("S1-06af", "S6 fist in 06a (Codex, hand only)"), ("S1-06ah", "S6 fist loosening (Codex)"),
                       ("S1-08gh", "N1 half-curled grip (Codex)"), ("S1-05jb", "S4 his feet kept in jb (Codex)"),
                       ("S1-05ta", "S3 road outpainted on the right (Codex)")):
        h.append(f'<figure><figcaption><b>{what.split()[0]}</b> {what[len(what.split()[0]):]}: plate before / after'
                 f'</figcaption><img src="{rel(HERE / "sheets" / f"{name}-before-after.jpg")}"></figure>')
    for item, what, frames in ITEMS:
        p = pair(item, frames)
        h.append(f'<figure><figcaption><b>{item}</b> {what}</figcaption><img src="{rel(p)}"></figure>')
    h.append('<p><b>A2</b> girl line 1 +3 dB (0.35-2.4: -19.3 to -16.6 LUFS), <b>A5</b> rain -2 dB shelf above 8 kHz: '
             'audio/S1/mix_s1_v12.py; null test exact outside 0-3 s. <b>N2</b>: S2 side, note '
             'JOIN/QAFIX-N2-NOTE-qa1-to-qa23.md.</p></section>')
    return "\n".join(h)


def main():
    sec = "<!-- qa1 start -->\n" + section() + "\n<!-- qa1 end -->"
    if PAGE.exists():
        s = PAGE.read_text()
        if "<!-- qa1 start -->" in s:
            a, b = s.index("<!-- qa1 start -->"), s.index("<!-- qa1 end -->") + len("<!-- qa1 end -->")
            s = s[:a] + sec + s[b:]
        elif "</body>" in s:
            s = s.replace("</body>", sec + "\n</body>", 1)
        else:
            s += "\n" + sec
    else:
        s = ("<!doctype html><html><head><meta charset='utf-8'><title>QA fix all</title><style>"
             "body{background:#111;color:#eee;font:15px system-ui;margin:16px}img{max-width:100%;display:block}"
             "figure{margin:14px 0}figcaption{margin:4px 0}h2{border-top:1px solid #444;padding-top:12px}"
             "</style></head><body><h1>Thoda Waqt: QA fix all (Scenes 1-5), before / after</h1>\n" + sec +
             "\n</body></html>")
    PAGE.write_text(s)
    print("wrote", PAGE)


if __name__ == "__main__":
    main()
