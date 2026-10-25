#!/usr/bin/env python3
"""Cut the board frames into a timed animatic MP4 and a scrollable sheet page.

Usage:
  python3 animatic.py BOARD_DIR                      # out/animatic.mp4 + out/sheet.html, silent
  python3 animatic.py BOARD_DIR --audio draft.wav    # lay a draft voice track under it
Each frame holds for its cut's "secs"; the line and any sound note are burned in as a caption.
Cuts with no frame yet show a grey card with the picture text, so the timing can be watched early.
"""
import argparse, base64, html, io, json, subprocess, tempfile, textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
SIZES = {"16:9": (1280, 720), "9:16": (720, 1280)}


def font(px):
    return ImageFont.truetype(FONT, px)


def card(d, board, c, size):
    W, H = size
    f = d / "frames" / f"{c['id']}.png"
    if f.exists():
        img = Image.open(f).convert("RGB").resize(size)
    else:
        img = Image.new("RGB", size, (200, 200, 200))
        ImageDraw.Draw(img).multiline_text((40, 60), "NO FRAME YET\n\n" + textwrap.fill(c["picture"], 48),
                                            font=font(28), fill=(60, 60, 60))
    dr = ImageDraw.Draw(img, "RGBA")
    dr.rectangle((0, 0, 330, 44), fill=(0, 0, 0, 170))
    dr.text((14, 9), f"{c['id']}  scene {c.get('scene', '-')}  {c['secs']}s", font=font(22), fill="white")
    lines = []
    if c.get("line"):
        lines += textwrap.wrap(c["line"], 52 if W > H else 34)
    if c.get("sound"):
        lines.append(f"[{c['sound']}]")
    if lines:
        lh = 40
        top = H - 24 - lh * len(lines)
        dr.rectangle((0, top - 14, W, H), fill=(0, 0, 0, 175))
        for i, t in enumerate(lines):
            dr.text((W // 2, top + i * lh), t, font=font(30), fill="white", anchor="ma")
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("board_dir")
    ap.add_argument("--audio")
    a = ap.parse_args()
    d = Path(a.board_dir)
    board = json.loads((d / "cuts.json").read_text())
    size = SIZES[board.get("aspect", "16:9")]
    out = d / "out"
    out.mkdir(exist_ok=True)
    total = 0.0
    with tempfile.TemporaryDirectory() as tmp:
        lst = []
        for c in board["cuts"]:
            p = Path(tmp) / f"{c['id']}.png"
            card(d, board, c, size).save(p)
            lst += [f"file '{p}'", f"duration {c['secs']}"]
            total += float(c["secs"])
        lst.append(f"file '{p}'")  # concat demuxer needs the last file twice
        (Path(tmp) / "list.txt").write_text("\n".join(lst))
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(Path(tmp) / "list.txt")]
        if a.audio:
            cmd += ["-i", a.audio, "-c:a", "aac", "-b:a", "160k", "-af", f"apad,atrim=0:{total}"]
        cmd += ["-vf", "fps=25,format=yuv420p", "-c:v", "libx264", "-crf", "23", "-t", f"{total}",
                str(out / "animatic.mp4")]
        subprocess.run(cmd, check=True)
    # the sheet: every cut in order, scrolls like a webtoon, for reading the whole story at once
    rows, t = [], 0.0
    for c in board["cuts"]:
        f = d / "frames" / f"{c['id']}.png"
        src = ""
        if f.exists():
            im = Image.open(f).convert("RGB")
            im.thumbnail((640, 640))
            buf = io.BytesIO()
            im.save(buf, "JPEG", quality=70)
            src = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
        pic = f'<img src="{src}" alt="">' if src else '<div class="empty">no frame yet</div>'
        rows.append(f'<article id="{c["id"]}"><div class="pic">{pic}</div><div class="meta"><b>{c["id"]}</b> '
                    f'scene {c.get("scene", "-")} · {c.get("shot", "")} · {c["secs"]}s · at {t:.1f}s'
                    f'<p>{html.escape(c["picture"])}</p>'
                    + (f'<p class="line">{html.escape(c["line"])}</p>' if c.get("line") else "")
                    + (f'<p class="snd">[{html.escape(c["sound"])}]</p>' if c.get("sound") else "")
                    + "</div></article>")
        t += float(c["secs"])
    page = f"""<title>{html.escape(board.get('title', 'Rough board'))}</title>
<style>:root{{--bg:#f2f3f5;--fg:#1c1f26;--mut:#5b6170;--card:#fff;--rule:#d6d9df}}
@media (prefers-color-scheme:dark){{:root{{--bg:#14161b;--fg:#e7e9ee;--mut:#9aa1af;--card:#1d2027;--rule:#2d313a}}}}
body{{background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,sans-serif;margin:0;padding:24px max(16px,env(safe-area-inset-left))}}
h1{{font-size:24px;margin:0 0 4px}}.sum{{color:var(--mut);margin:0 0 20px}}
article{{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:16px;background:var(--card);border:1px solid var(--rule);border-radius:6px;padding:12px;margin:0 0 12px;max-width:1100px}}
img{{width:100%;border-radius:4px;display:block}}.empty{{aspect-ratio:16/9;display:grid;place-items:center;background:var(--rule);color:var(--mut)}}
.meta{{font-size:14px;color:var(--mut);min-width:0}}.meta p{{color:var(--fg);margin:8px 0 0}}.line{{font-weight:700}}.snd{{font-style:italic}}
@media (max-width:700px){{article{{grid-template-columns:minmax(0,1fr)}}}}</style>
<h1>{html.escape(board.get('title', 'Rough board'))}</h1><p class="sum">{len(board['cuts'])} cuts · {total:.1f}s</p>
{''.join(rows)}"""
    (out / "sheet.html").write_text(page)
    print(f"{out/'animatic.mp4'}  {total:.1f}s, {len(board['cuts'])} cuts\n{out/'sheet.html'}")


if __name__ == "__main__":
    main()
