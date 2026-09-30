"""Fill clip/template.tpl with the mouth states and write clip/index.html.

Usage: python build_clip.py   (after lipflap.py wrote states.json)
"""
import json, subprocess
from pathlib import Path

here = Path(__file__).parent
st = json.loads((here / "states.json").read_text())
vodur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                              str(here / "clip/assets/line.wav")], capture_output=True, text=True).stdout)
fill = {
    "__DUR__": f"{vodur + 0.45:.3f}",      # a short tail after the line
    "__VODUR__": f"{vodur:.3f}",
    "__FPS__": str(st["fps"]),
    "__STATES__": json.dumps(st["states"]),
    "__MX__": "494", "__MY__": "794", "__MW__": "512",   # face crop box in p21 pixels
}
html = (here / "clip/template.tpl").read_text()
for k, v in fill.items():
    html = html.replace(k, v)
(here / "clip/index.html").write_text(html)
print("wrote clip/index.html,", fill["__DUR__"], "s")
