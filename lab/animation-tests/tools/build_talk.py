"""Fill a talking-clip template with mouth shapes and one set of cues.

Usage: python3 build_talk.py <clip-dir> <eleven|rhubarb> [mouth-scale]
Writes <clip-dir>/index.html. Mouth shapes follow Rhubarb's set: A closed (m b p), B slightly open,
C open, D wide (aa), E round (o), F pucker (u w), G f/v, H l. X is the painted mouth.
"""
import json, subprocess, sys
from pathlib import Path

clip, src = Path(sys.argv[1]), sys.argv[2]
k = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
voice = clip.parent / "voice"
LEAD = 0.25

LINE, INSIDE, TEETH, TONGUE = "#3b1a0e", "#4a1612", "#fbf5ec", "#cf5a50"
# shape: width, height, teeth band (fraction of height), tongue
HSPEC = {"W1": (100, 13, 0.55, False), "W2": (108, 25, 0.32, False), "W3": (114, 40, 0.24, True),
         "W4": (120, 56, 0.2, True), "R1": (58, 22, 0.0, False), "R2": (68, 32, 0.12, False),
         "R3": (78, 44, 0.14, True)}
SPEC = {"B": (104, 14, 0.5, False), "C": (112, 30, 0.3, False), "D": (116, 50, 0.24, True),
        "E": (84, 38, 0.22, False), "F": (52, 28, 0.0, False), "G": (100, 16, 0.6, False),
        "H": (108, 34, 0.26, True)}


def opening(s):
    w, h, teeth, tongue = (HSPEC if s in HSPEC else SPEC)[s]
    w, h = w * k, h * k
    top = -0.28 * h
    d = (f"M{-w/2:.1f} 0 C{-w/4:.1f} {top:.1f} {w/4:.1f} {top:.1f} {w/2:.1f} 0 "
         f"C{w/4:.1f} {h:.1f} {-w/4:.1f} {h:.1f} {-w/2:.1f} 0 Z")
    parts = [f'<clipPath id="cp-{s}"><path d="{d}" /></clipPath>',
             f'<path d="{d}" fill="{INSIDE}" />']
    inner = []
    if teeth:
        inner.append(f'<rect x="{-w/2:.1f}" y="{top-4:.1f}" width="{w:.1f}" height="{teeth*h+6:.1f}" fill="{TEETH}" />')
    if tongue:
        inner.append(f'<ellipse cx="{w*0.05:.1f}" cy="{h*0.72:.1f}" rx="{w*0.3:.1f}" ry="{h*0.28:.1f}" fill="{TONGUE}" />')
    if inner:
        parts.append(f'<g clip-path="url(#cp-{s})">{"".join(inner)}</g>')
    parts.append(f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="{4.5*k:.1f}" stroke-linejoin="round" />')
    return f'<g id="mo-{s}">{"".join(parts)}</g>'


def closed(name="A", width=100, sw=5):
    w = width * k
    return (f'<g id="mo-{name}"><path d="M{-w/2:.1f} -3 Q0 {7*k:.1f} {w/2:.1f} -4" stroke="{LINE}" '
            f'stroke-width="{sw*k:.1f}" fill="none" stroke-linecap="round" /></g>')


hyb = src.endswith("hybrid")
names = ["X", "A", "W1", "W2", "W3", "W4", "R1", "R2", "R3"] if hyb else list("ABCDEFGH")
if hyb:
    mouths = closed("X", 104, 5) + closed("A", 92, 6.5) + "".join(opening(s) for s in names[2:])
else:
    mouths = closed() + "".join(opening(s) for s in "BCDEFGH")
cues = json.loads((voice / f"cues-{src}.json").read_text())
vodur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                       "-of", "csv=p=0", str(voice / "line.mp3")]).decode())
dur = round(LEAD + vodur + 0.35, 2)
label = {"eleven": "Lip sync: ElevenLabs timing", "rhubarb": "Lip sync: Rhubarb",
         "eleven-hybrid": "ElevenLabs + loudness", "rhubarb-hybrid": "Rhubarb + loudness"}[src]
if len(sys.argv) > 4:
    label = sys.argv[4] + " / " + label
room = ("background: url('assets/room.png') center / cover; filter: blur(5px) brightness(.92);"
        if (clip / "assets" / "room.png").exists()
        else "background: radial-gradient(900px 1200px at 50% 40%, #f3cf95 0%, #d99a58 55%, #9c5a2c 100%);")
html = (clip / "template.tpl").read_text().replace("__ROOM__", room)


def profile_mouths(cx=500, cy=294, fx=527):
    """Side-view mouths: a dark wedge that drops below the painted lip line."""
    out = ['<g id="mo-X"></g><g id="mo-A"></g>']
    for s, h, push in (("W1", 4, 0), ("W2", 8, 0), ("W3", 12, 1), ("W4", 16, 2), ("R1", 6, 3), ("R2", 9, 4), ("R3", 12, 5)):
        d = (f"M{cx} {cy} Q{(cx+fx)/2:.0f} {cy-2} {fx+push} {cy-1} Q{fx+push+2} {cy+h*0.6:.0f} {fx+push-3} {cy+h} "
             f"Q{(cx+fx)/2:.0f} {cy+h*0.9:.0f} {cx} {cy} Z")
        out.append(f'<g id="mo-{s}"><path d="{d}" fill="{INSIDE}" stroke="{LINE}" stroke-width="2.5" stroke-linejoin="round" /></g>')
    return "".join(out)


html = html.replace("__PROFILE_MOUTHS__", profile_mouths())
for key, val in {"__MOUTHS__": mouths, "__CUES__": json.dumps(cues), "__DUR__": str(dur),
                 "__LEAD__": str(LEAD), "__VODUR__": f"{vodur:.2f}", "__LABEL__": label, "__SHAPES__": json.dumps(names), "__HYB__": "true" if hyb else "false"}.items():
    html = html.replace(key, val)
(clip / "index.html").write_text(html)
print("index.html", src, "dur", dur, "cues", len(cues))
