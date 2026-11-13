#!/usr/bin/env python3
"""Contact sheets of the rendered animatic. Usage: sheets.py <mp4> <out-dir> (run from video/s1-ek).
panels-N.jpg: one frame per panel (the middle of the time it is alone on screen), 4x3 per sheet, in board order,
labelled. cuts-N.jpg: the frame on every cut boundary (mid dissolve). cuts-full/: the same frames at full size."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

mp4, out = sys.argv[1], sys.argv[2]
d = json.load(open("ek-data.json")); S = d["shots"]; N = round(d["dur"] * 24)
mid = [(round((s["in1"] + min(S[i + 1]["in0"] if i + 1 < len(S) else d["dur"], s["hide"], d["dur"])) / 2 * 24), s["id"]) for i, s in enumerate(S)]
cuts = [(min(round(t * 24), N - 1), "cut at %.1f s" % t) for t in d["cutStarts"]]
font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 18)


def grab(frames, folder):
    os.makedirs(folder, exist_ok=True)
    paths = []
    for c in range(0, len(frames), 20):  # ffmpeg cannot parse one select of 100 terms
        part = frames[c:c + 20]
        sel = "+".join("eq(n,%d)" % f for f, _ in part)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vf", "select='%s'" % sel, "-vsync", "vfr", "-q:v", "3",
                        "-start_number", str(c), os.path.join(folder, "f-%03d.jpg")], check=True)
        paths += [os.path.join(folder, "f-%03d.jpg" % (c + k)) for k in range(len(part))]
    return paths


def sheets(frames, paths, name):
    for s in range(0, len(frames), 12):
        sheet = Image.new("RGB", (480 * 4, (270 + 24) * 3), "white")
        for k, (p, (f, label)) in enumerate(list(zip(paths, frames))[s:s + 12]):
            x, y = (k % 4) * 480, (k // 4) * 294
            sheet.paste(Image.open(p).resize((480, 270)), (x, y + 24))
            ImageDraw.Draw(sheet).text((x + 5, y + 2), "%s  f%d" % (label, f), fill="black", font=font)
        sheet.save(os.path.join(out, "%s-%d.jpg" % (name, s // 12 + 1)), quality=85)


pp = grab(mid, os.path.join(out, "panels-full"))
sheets(mid, pp, "panels")
cp = grab(cuts, os.path.join(out, "cuts-full"))
sheets(cuts, cp, "cuts")
print("%d panel frames, %d cut frames" % (len(pp), len(cp)))
