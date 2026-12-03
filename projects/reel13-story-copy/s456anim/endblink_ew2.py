#!/usr/bin/env python3
"""Note 3 end wide: his slow blink on the held wide. Codex closed his eyes in place (work-lead/raw/ew2-blink.png);
only the eye band (END_EYES, 941 plate px) is taken from it, feathered, on the approved ENDWIDE2-B2.
Writes work-lead/ew2-blink-eyes.png. Usage (repo root): .venv-parler/bin/python projects/reel13-story-copy/s456anim/endblink_ew2.py"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).parent
END_EYES = (262, 812, 356, 848)
a = Image.open(HERE.parent / "endwide2/ENDWIDE2-B2.png").convert("RGB")
b = Image.open(HERE / "work-lead/raw/ew2-blink.png").convert("RGB")
m = Image.new("L", a.size, 0)
ImageDraw.Draw(m).rectangle(END_EYES, fill=255)
m = m.filter(ImageFilter.GaussianBlur(3))
Image.composite(b, a, m).save(HERE / "work-lead/ew2-blink-eyes.png")
print("ok")
