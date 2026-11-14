#!/usr/bin/env python3
"""Live frames page: frames/live.html lists every png under frames/ newest first, reloads every 10 s."""
import os, time, glob, html, sys
D=os.path.dirname(os.path.abspath(__file__))
def build():
    fs=sorted(glob.glob(D+'/*/*.png'),key=os.path.getmtime,reverse=True)
    st=open(D+'/STATUS.txt').read() if os.path.exists(D+'/STATUS.txt') else ''
    items=''.join(f'<figure><img src="{html.escape(os.path.relpath(f,D))}?{int(os.path.getmtime(f))}" loading="lazy"><figcaption>{html.escape(os.path.relpath(f,D))} · {time.strftime("%H:%M",time.localtime(os.path.getmtime(f)))}</figcaption></figure>' for f in fs)
    open(D+'/live.html','w').write(f'<!doctype html><meta charset=utf-8><meta http-equiv=refresh content=10><title>Film 02 frames</title><style>body{{background:#111;color:#ddd;font:14px sans-serif;margin:16px}}.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(420px,1fr));gap:12px}}img{{width:100%;border-radius:4px}}figure{{margin:0}}</style><h2>Film 02 part 1 frames ({len(fs)})</h2><p>{html.escape(st)}</p><div class=g>{items}</div>')
build()
if '--watch' in sys.argv:
    while True:
        time.sleep(8); build()
