#!/usr/bin/env python3
"""Rewind icon centred and big for 16:9 (Sourabh 2026-11-15: 'make this reverse icon in the middle and big').
Run LAST on hook-c (after motion/patch.py): python3 new/derived/rewind/patch.py"""
import os, re
H = os.path.dirname(os.path.abspath(__file__)); COPY = os.path.abspath(os.path.join(H, "../../.."))
p = os.path.join(COPY, "video/wide/hook-c.html")
s = open(p).read()
new = ('<div class="wol" data-wol="mark" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none">'
       '<svg class="fx" id="hook-c-mark" viewBox="0 0 120 120" style="position:absolute;left:810px;top:390px;width:300px;height:300px;opacity:0;'
       'filter:drop-shadow(0 6px 22px rgba(0,0,0,.55))">'
       '<circle cx="60" cy="60" r="56" fill="rgba(10,8,20,0.38)" stroke="rgba(255,255,255,0.85)" stroke-width="3"/>'
       '<path d="M56 36 L56 84 L22 60 Z" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="5" stroke-linejoin="round"/>'
       '<path d="M96 36 L96 84 L62 60 Z" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="5" stroke-linejoin="round"/></svg></div>')
s2, n = re.subn(r'<div class="wol" data-wol="mark".*?</svg></div>', new, s, count=1, flags=re.S)
assert n == 1, "mark not found"
open(p, "w").write(s2); print("rewind mark centred:", p)
