#!/usr/bin/env python3
"""E-konte page: the Japanese anime storyboard format (Sourabh 2026-11-02: "they leave only the keyframe animation,
everything else is in the storyboard"). One row per cut, five columns: CUT | PICTURE | ACTION | DIALOGUE / SOUND | TIME.

PICTURE holds several panels per cut (start, each pose or expression change, end). A panel can carry a camera frame
box (dashed, where the screen is), an end box (where the camera move ends) and arrows (pans, push-ins, frame-in/out),
drawn as an SVG overlay so the drawing itself stays clean. TIME is seconds+frames at the reel's fps.

konte.json:
{"title": "...", "fps": 30,
 "cuts": [{"id": "S1-01", "secs": 1.5,
           "panels": [{"img": "frames/S1-01.png", "note": "start",
                       "box": [x, y, w, h], "end": [x, y, w, h], "arrows": [[x1, y1, x2, y2]]}],
           "action": "what the character does, expression changes", "camera": "PAN DOWN, eased ...",
           "dialogue": ["MUMMY (off, slurred): Be...ta..."], "sound": "..."}]}
Coordinates are percent of the panel (0..100). A panel with no "img" shows a grey "to draw" box with its note.

Usage: python3 ekonte.py <board_dir>     -> <board_dir>/out/ekonte.html
"""
import html, json, sys
from pathlib import Path

E = html.escape


def tc(secs, fps):
    s = int(secs)
    return f"{s}+{round((secs - s) * fps):02d}"


def overlay(p):
    parts = []
    for key, cls in (("box", "bx"), ("end", "ex")):
        if p.get(key):
            x, y, w, h = p[key]
            parts.append(f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}"/>')
    for a in p.get("arrows", []):
        parts.append(f'<line class="ar" x1="{a[0]}" y1="{a[1]}" x2="{a[2]}" y2="{a[3]}" marker-end="url(#hd)"/>')
    if not parts:
        return ""
    return ('<svg viewBox="0 0 100 100" preserveAspectRatio="none"><defs><marker id="hd" viewBox="0 0 10 10" refX="8" '
            'refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10z" fill="#e5484d"/></marker>'
            '</defs>' + "".join(parts) + "</svg>")


def aspect(path):
    try:
        from PIL import Image
        with Image.open(path) as im:
            return f"{im.width}/{im.height}"
    except Exception:
        return "9/16"


def panel(p, board, cid="", n=0, total=1):
    step = f'<b>{n}</b> ' if total > 1 else ""
    note = f'<figcaption>{step}{E(p.get("note", ""))}</figcaption>' if (p.get("note") or step) else ""
    if p.get("img") and (board / p["img"]).exists():
        rel = "../" + p["img"] + f"?v={int((board / p['img']).stat().st_mtime)}"
        cap = E(f'{cid} · {p.get("note", "")}')
        ar = aspect(board / p["img"])
        return (f'<figure><div class="pn" tabindex="0" role="button" aria-label="Zoom" data-cap="{cap}" data-ar="{ar}" '
                f'style="aspect-ratio:{ar}"><img src="{E(rel)}" alt="">{overlay(p)}<span class="zm">⤢ Zoom</span></div>{note}</figure>')
    return f'<figure><div class="pn todo"><span>to draw</span></div>{note}</figure>'


CSS = """
:root{--bg:#f2f3f5;--fg:#1c1f26;--mut:#5b6170;--card:#fff;--rule:#d6d9df;--acc:#b07800;
--dlg:#1f5fbf;--dlg-bg:#e8f0fc;--snd:#1d7a4c;--snd-bg:#e6f4ec;--mov:#a86400;--mov-bg:#fdf1de;--act:#6a5a8c;--act-bg:#f0edf6}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#14161b;--fg:#e7e9ee;--mut:#9aa1af;--card:#1d2027;--rule:#2d313a;--acc:#f0b429;
--dlg:#7fb0ff;--dlg-bg:#1a2639;--snd:#6fd3a0;--snd-bg:#16291f;--mov:#f5b94d;--mov-bg:#2d2312;--act:#b9a8dc;--act-bg:#241f30}}
body{background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,sans-serif;margin:0;padding:24px 16px}
main{max-width:1500px;margin:0 auto}
h1{font-size:24px;margin:0 0 4px}.sum{color:var(--mut);margin:0 0 14px;font-size:15px}
.help{background:var(--card);border:1px solid var(--rule);border-left:4px solid var(--acc);border-radius:6px;padding:12px 16px;margin:0 0 18px}
.help summary{font-weight:700;cursor:pointer}.help ul{margin:8px 0 0;padding-left:18px}.help li{margin:4px 0}
.key{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:4px;vertical-align:middle}
article{display:flex;flex-wrap:wrap;gap:20px;background:var(--card);border:1px solid var(--rule);border-radius:10px;padding:16px;margin:0 0 16px;scroll-margin-top:140px}
.head{flex:1 1 100%;display:flex;align-items:center;gap:10px;flex-wrap:wrap;border-bottom:1px solid var(--rule);padding-bottom:10px}
.cid{font-size:22px;font-weight:800}.chip{font-size:14px;background:var(--bg);border:1px solid var(--rule);border-radius:999px;padding:2px 10px;color:var(--mut)}
.chip b{color:var(--fg)}
.pics{flex:0 1 auto;max-width:min(100%,800px);display:flex;flex-wrap:wrap;gap:12px;align-content:flex-start;align-items:flex-start}
figure{margin:0;width:380px;max-width:100%}figcaption{font-size:14px;color:var(--mut);margin-top:6px;line-height:1.35}figcaption b{display:inline-grid;place-items:center;width:20px;height:20px;border-radius:50%;background:var(--fg);color:var(--card);font-size:12px;margin-right:4px}
.pn{position:relative;aspect-ratio:9/16;background:#111;border-radius:6px;overflow:hidden;cursor:zoom-in;box-shadow:0 1px 3px rgba(0,0,0,.18)}
.pn img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}
.pn svg{position:absolute;inset:0;width:100%;height:100%}
.zm{position:absolute;right:6px;bottom:6px;background:rgba(0,0,0,.72);color:#fff;font:600 12px/1 system-ui,sans-serif;padding:6px 8px;border-radius:6px;pointer-events:none}
.pn.todo{display:grid;place-items:center;background:var(--bg);border:2px dashed var(--rule);cursor:default}.pn.todo span{color:var(--mut);font-size:13px}
.pn .bx{fill:none;stroke:#e5484d;stroke-width:1.4;stroke-dasharray:3 2;vector-effect:non-scaling-stroke}
.pn .ex{fill:none;stroke:#2f80ed;stroke-width:1.4;stroke-dasharray:3 2;vector-effect:non-scaling-stroke}
.pn .ar{stroke:#e5484d;stroke-width:2.5;vector-effect:non-scaling-stroke}
.meta{flex:1 1 340px;display:flex;flex-direction:column;gap:12px;min-width:0}
.sec{--c:var(--mut);--cb:var(--bg)}.sec h4{margin:0 0 4px;font-size:11px;font-weight:800;letter-spacing:.09em;text-transform:uppercase;color:var(--c);display:flex;align-items:center;gap:6px}
.sec h4::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--c)}
.sec .txt{margin:0;background:var(--cb);border-left:3px solid var(--c);border-radius:0 8px 8px 0;padding:8px 12px;font-size:15px}
.sec.act{--c:var(--act);--cb:var(--act-bg)}.sec.cam{--c:var(--mov);--cb:var(--mov-bg)}.sec.dlg{--c:var(--dlg);--cb:var(--dlg-bg)}.sec.snd{--c:var(--snd);--cb:var(--snd-bg)}
.say{background:var(--dlg-bg);border-left:3px solid var(--dlg);border-radius:0 8px 8px 0;padding:10px 12px;margin:0 0 6px}
.say .who{display:flex;gap:8px;flex-wrap:wrap;align-items:baseline}.say .who b{color:var(--dlg);font-size:14px}
.say .who i{font-style:normal;font-size:12px;color:var(--dlg);border:1px solid currentColor;border-radius:10px;padding:0 7px}
.say p{margin:2px 0 0;font-size:18px;font-weight:600}
.silent{margin:0;color:var(--mut);font-style:italic;font-size:14px}
#lb{position:fixed;inset:0;background:rgba(0,0,0,.92);display:none;align-items:center;justify-content:center;z-index:50;flex-direction:column;gap:10px}
#lb.on{display:flex}#lb .pn{height:86vh;width:auto;max-width:96vw;cursor:zoom-out}
#lb .pn .zm{display:none}#lb p{color:#fff;margin:0;font-size:15px}
#lb button{position:absolute;top:50%;transform:translateY(-50%);background:rgba(255,255,255,.15);color:#fff;border:none;font-size:30px;width:52px;height:72px;border-radius:8px;cursor:pointer}
#lb .pv{left:12px}#lb .nx{right:12px}#lb .x{top:12px;right:12px;transform:none;width:48px;height:48px;font-size:26px}
.bar{position:sticky;top:0;z-index:20;background:var(--bg);padding:10px 0;margin:0 0 12px;border-bottom:1px solid var(--rule)}
.tl{display:flex;gap:4px;height:48px;overflow-x:auto;scrollbar-width:thin}.tl a{display:flex;flex-direction:column;justify-content:center;align-items:center;min-width:64px;flex-shrink:0;overflow:hidden;background:var(--card);border:1px solid var(--rule);border-radius:6px;padding:0 6px;color:var(--fg);text-decoration:none;font-size:12px;line-height:1.2;white-space:nowrap}
.tl a:hover{border-color:var(--acc)}.tl a b{font-size:13px}.tl a span{color:var(--mut);font-size:11px}.tl a.talk{border-bottom:3px solid var(--dlg)}
.stabs{display:flex;gap:6px;flex-wrap:wrap}.stab{flex:1 1 140px;text-align:left;background:var(--card);border:1px solid var(--rule);border-radius:8px;padding:6px 10px;cursor:pointer;color:var(--fg);font:inherit}.stab b{display:block;font-size:14px}.stab span{font-size:12px;color:var(--mut)}.stab.on{border-color:var(--acc);box-shadow:inset 0 -3px 0 var(--acc)}
.scene h2{font-size:20px;margin:6px 0 8px}.scene .tl{position:sticky;top:var(--barh,150px);z-index:15;background:var(--bg);padding:6px 0;margin-bottom:10px}
.top{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin:0 0 8px}.top h1{margin:0}
.legend{display:flex;gap:14px;flex-wrap:wrap;font-size:13px;color:var(--mut);margin:0 0 6px}
@media (max-width:820px){figure{width:100%}.pics{max-width:100%}.tl a span{display:none}}
"""


LB = """<div id="lb" role="dialog" aria-label="Zoomed panel"><button class="x" aria-label="Close">×</button><button class="pv" aria-label="Previous">‹</button><div class="pn" id="lbp"></div><p id="lbc"></p><button class="nx" aria-label="Next">›</button></div>
<script>
let P=[];const lbAll=()=>P=[...document.querySelectorAll('.scene:not([hidden]) .sheet .pn:not(.todo)')],lb=document.getElementById('lb'),lp=document.getElementById('lbp'),lc=document.getElementById('lbc');let i=0;
function show(n){i=(n+P.length)%P.length;lp.innerHTML=P[i].innerHTML;lp.style.aspectRatio=P[i].dataset.ar||'9/16';lc.textContent=P[i].dataset.cap+'  ('+(i+1)+' of '+P.length+')';lb.classList.add('on')}
document.querySelectorAll('.sheet .pn:not(.todo)').forEach(el=>{const go=()=>{lbAll();show(P.indexOf(el))};el.onclick=go;el.onkeydown=e=>{if(e.key==='Enter')go()}});
lb.querySelector('.x').onclick=()=>lb.classList.remove('on');lp.onclick=()=>lb.classList.remove('on');
lb.querySelector('.pv').onclick=e=>{e.stopPropagation();show(i-1)};lb.querySelector('.nx').onclick=e=>{e.stopPropagation();show(i+1)};
document.onkeydown=e=>{if(!lb.classList.contains('on'))return;if(e.key==='Escape')lb.classList.remove('on');if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1)};
</script>"""


import re


def say(d):
    m = re.match(r"\s*([A-Z][A-Z0-9]+)\s*(?:\(([^)]*)\))?\s*:\s*(.*)", d)
    if not m:
        return f'<div class="say"><p>{E(d)}</p></div>'
    who, tag, text = m.groups()
    tg = f'<i>{E(tag)}</i>' if tag else ""
    return f'<div class="say"><div class="who"><b>{E(who.title())}</b>{tg}</div><p>{E(text)}</p></div>'


HELP = """<details class="help"><summary>How to read this page</summary><ul>
<li>Inspired by the Japanese anime storyboard (e-konte): every decision is on paper except the in-between drawings.
Each cut shows <b>several pictures</b>: its start, each pose or face change, its end.</li>
<li><span class="key" style="background:var(--act)"></span><b>Action</b>: what the people do and how their faces change.</li>
<li><span class="key" style="background:var(--mov)"></span><b>Camera</b>: how the camera moves and how fast.</li>
<li><span class="key" style="background:var(--dlg)"></span><b>Dialogue</b>: who speaks, how, and the words.</li>
<li><span class="key" style="background:var(--snd)"></span><b>Sound</b>: what we hear.</li>
<li><b>Time</b>: how long the cut lasts and the second it starts in the reel.</li>
<li>On a picture: <b style="color:#e5484d">red dashed box</b> = the screen at the start; <b style="color:#2f80ed">blue dashed box</b> =
where the camera ends; red arrow = which way the camera or a person moves. Click any picture to zoom.</li></ul></details>"""


def scene_key(c):
    m = re.match(r"S(\d+)", c["id"])
    return int(m.group(1)) if m else 0


def md_html(md):
    """Tiny markdown: # headings, - bullets (with wrapped lines), paragraphs, **bold**."""
    out, para, items = [], [], []
    b = lambda x: re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", E(x))
    def flush():
        if para: out.append(f"<p>{b(' '.join(para))}</p>"); para.clear()
        if items: out.append("<ul>" + "".join(f"<li>{b(i)}</li>" for i in items) + "</ul>"); items.clear()
    for line in md.splitlines():
        st = line.strip()
        if not st: flush(); continue
        if st.startswith("#"):
            flush(); lvl = min(len(st) - len(st.lstrip("#")), 3) + 1
            out.append(f"<h{lvl}>{b(st.lstrip('#').strip())}</h{lvl}>")
        elif st.startswith("- "):
            if para: flush()
            items.append(st[2:])
        elif items and line.startswith("  "):
            items[-1] += " " + st
        else:
            para.append(st)
    flush()
    return '<div class="storytxt">' + "".join(out) + "</div>"


def build(board):
    k = json.loads((board / "konte.json").read_text())
    names = k.get("scene_names", {})
    groups = {}
    for c in k["cuts"]:
        groups.setdefault(scene_key(c), []).append(c)
    tabs, secs_html, t = [], [], 0.0
    for n in sorted(groups):
        cuts = groups[n]
        name = next((c["scene"] for c in cuts if c.get("scene")), None) or names.get(str(n)) or (
            "Scene 1: The hook" if n == 1 else f"Scene {n}")
        start = t
        cards, tl = [], []
        for c in cuts:
            ps = c.get("panels", [])
            pics = "".join(panel(p, board, c["id"], i + 1, len(ps)) for i, p in enumerate(ps))
            dlg = "".join(say(d) for d in c.get("dialogue", [])) or '<p class="silent">No words</p>'
            sec = lambda cls, h, v: f'<div class="sec {cls}"><h4>{h}</h4><p class="txt">{E(v)}</p></div>' if v else ""
            aid = "c-" + c["id"]
            cards.append(f'<article id="{E(aid)}"><div class="head"><span class="cid">{E(c["id"])}</span>'
                         f'<span class="chip">lasts <b>{c["secs"]:.1f} s</b></span><span class="chip">from <b>{t:.1f}</b> to <b>{t + c["secs"]:.1f} s</b></span>'
                         f'<span class="chip">{len(ps)} picture{"s" if len(ps) != 1 else ""}</span></div>'
                         f'<div class="pics">{pics}</div><div class="meta">'
                         f'<div class="sec dlg"><h4>Dialogue</h4>{dlg}</div>'
                         f'{sec("act", "Action", c.get("action", ""))}{sec("cam", "Camera", c.get("camera", ""))}'
                         f'{sec("snd", "Sound", c.get("sound", ""))}</div></article>')
            talk = "talk" if c.get("dialogue") else ""
            tl.append(f'<a class="{talk}" href="#{E(aid)}" style="flex:0 0 {max(c["secs"] * 22, 64):.0f}px" title="{E(c["id"])}: {c["secs"]:.1f} s">'
                      f'<b>{E(c["id"])}</b><span>{c["secs"]:.1f} s</span></a>')
            t += c["secs"]
        dur = t - start
        tabs.append(f'<button class="stab" data-s="{n}"><b>{E(name)}</b><span>{len(cuts)} cuts · {dur:.1f} s · from {start:.1f} s</span></button>')
        secs_html.append(f'<section class="scene" data-s="{n}"><h2>{E(name)}</h2><nav class="tl">{"".join(tl)}</nav>'
                         f'<div class="sheet">{"".join(cards)}</div></section>')
    if k.get("story"):  # a Story tab: a short markdown file, path relative to the board folder (Sourabh 2026-11-12)
        md = (board / k["story"]).read_text()
        tabs.insert(0, '<button class="stab" data-s="story"><b>Story</b><span>the whole story in short</span></button>')
        secs_html.insert(0, f'<section class="scene story" data-s="story">{md_html(md)}</section>')
    legend = ('<div class="legend"><span><span class="key" style="background:var(--dlg)"></span>Dialogue</span>'
              '<span><span class="key" style="background:var(--act)"></span>Action</span>'
              '<span><span class="key" style="background:var(--mov)"></span>Camera</span>'
              '<span><span class="key" style="background:var(--snd)"></span>Sound</span>'
              '<span><b style="color:#e5484d">red box</b> start frame, <b style="color:#2f80ed">blue box</b> end frame, arrow = movement</span>'
              '<span>Click a picture to zoom; arrow keys to step</span></div>')
    tabjs = """<script>
const T=[...document.querySelectorAll('.stab')],S=[...document.querySelectorAll('.scene')];
function pick(n){T.forEach(b=>b.classList.toggle('on',b.dataset.s==n));S.forEach(x=>x.hidden=x.dataset.s!=n);
try{localStorage.setItem('ek-scene',n)}catch(e){};window.scrollTo(0,0)}
T.forEach(b=>b.onclick=()=>pick(b.dataset.s));
let h=location.hash.match(/c-S(\\d+)/),st=null;try{st=localStorage.getItem('ek-scene')}catch(e){}
pick(h?h[1]:(st&&T.some(b=>b.dataset.s==st)?st:(T.find(b=>b.dataset.s!='story')||T[0]).dataset.s));
</script>"""
    page = (f'<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{E(k["title"])}</title><style>{CSS}.storytxt{{max-width:760px;margin:24px auto;font-size:17px;line-height:1.6}}.storytxt li{{margin:6px 0}}</style><main>'
            f'<div class="bar"><div class="top"><h1>{E(k["title"])}</h1><span class="sum">{len(k["cuts"])} cuts · {t:.1f} s</span></div>'
            f'{legend}<div class="stabs">{"".join(tabs)}</div></div>'
            f'{HELP}{"".join(secs_html)}</main>' + tabjs + LB)
    out = board / "out" / "ekonte.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page)
    print(out, f"{t:.1f}s", len(k["cuts"]), "cuts", len(groups), "scenes")


if __name__ == "__main__":
    build(Path(sys.argv[1]))
