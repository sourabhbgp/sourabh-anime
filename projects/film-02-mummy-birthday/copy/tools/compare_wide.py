#!/usr/bin/env python3
"""Side by side: the posted vertical reel vs the 16:9 render, at the same scene times (every STEP s).
The new frame is cropped to where the old picture sits under a placement P (default: the placeholder's centre column)
and scaled back to 1080x1920, so a correct conversion matches the old frame (moves, cuts, mouth swaps).

Usage (from copy/): python3 tools/compare_wide.py <wide.mp4> <posted offset s> <duration s> <out.png> [step=0.5]
Prints per-time mean abs difference (0-255) of the pair; a cut or mouth that is off shows as a spike.
"""
import subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageStat

COPY = Path(__file__).resolve().parent.parent
POSTED = COPY / "orig" / "posted.mp4"
FPS = 30
S, DX, DY = 0.5625, 656.25, 0.0


def grab(video, frames, outdir, tag):
    sel = "+".join(f"eq(n\\,{n})" for n in frames)
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"select='{sel}'", "-vsync", "0",
                    str(outdir / f"{tag}%03d.png")], check=True)
    return [outdir / f"{tag}{i + 1:03d}.png" for i in range(len(frames))]


def main(wide, off, dur, out, step=0.5):
    off, dur, step = float(off), float(dur), float(step)
    times = [round(k * step, 3) for k in range(int(dur / step) + 1) if k * step < dur - 1 / FPS]
    tmp = Path(tempfile.mkdtemp())
    old = grab(POSTED, [round((off + t) * FPS) for t in times], tmp, "o")
    new = grab(wide, [round(t * FPS) for t in times], tmp, "n")
    tw, th, cols = 162, 288, 8
    sheet = Image.new("RGB", (cols * (2 * tw + 14), ((len(times) + cols - 1) // cols) * (th + 26)), (24, 24, 28))
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 15)
    except OSError:
        font = ImageFont.load_default()
    diffs = []
    for i, (t, a, b) in enumerate(zip(times, old, new)):
        A = Image.open(a).convert("RGB")
        B = Image.open(b).convert("RGB").crop((round(DX), round(DY), round(DX + 1080 * S), round(DY + 1920 * S))).resize((1080, 1920), Image.BICUBIC)
        m = sum(ImageStat.Stat(ImageChops.difference(A, B)).mean) / 3
        diffs.append((t, m))
        x, y = (i % cols) * (2 * tw + 14), (i // cols) * (th + 26)
        sheet.paste(A.resize((tw, th)), (x, y + 22)); sheet.paste(B.resize((tw, th)), (x + tw + 2, y + 22))
        d.text((x + 4, y + 3), f"{t:5.2f}s  old | new   diff {m:4.1f}", fill=(255, 120, 120) if m > 12 else (220, 220, 220), font=font)
    sheet.save(out)
    for t, m in diffs:
        print(f"{t:6.2f}  {m:5.1f}{'  <-- check' if m > 12 else ''}")
    print("mean", round(sum(m for _, m in diffs) / len(diffs), 2), "max", round(max(m for _, m in diffs), 2))


if __name__ == "__main__":
    main(*sys.argv[1:])
