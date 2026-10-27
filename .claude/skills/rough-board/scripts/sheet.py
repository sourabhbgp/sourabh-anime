#!/usr/bin/env python3
"""Build the board sheet: every cut in order on one HTML page (drawing, id, timing, picture, line, sound).
No video: Sourabh reads the board as drawings on a page (2026-10-26).

A cut's optional "motion" is drawn as a style frame: motion-graphics layers over the drawing, a note on how they
move, and "states" (small frames: the same drawing with the layers at given moments, e.g. start / middle / end).
Layer types: cards, counter, label, stamp, graph, torn, phone, img, flash, nametag, slate, pause (see layer()).
Sticker-style info (counter, label, stamp) is off until Sourabh says so (2026-10-26): use pause and in-world screens.
Each cut's "scene" (a string, e.g. "Scene 2: The roast") gets its own tab, next to an "All" tab with the whole film;
the clock stays film time on every tab. "references" in cuts.json ([{path, note}]) get the last tab.

"checks.json" in the board folder ({"O04": "pass", "O07": "redraw: wrong side"}) holds the verdicts: a separate
file because board.py rewrites cuts.json after every frame. A drawn cut without a verdict is tagged "not checked".

Usage:
  python3 sheet.py BOARD_DIR          # out/sheet.html
  python3 sheet.py BOARD_DIR --watch  # rebuild on every new frame or verdict; the page reloads itself (Sourabh
                                      # watches the board fill in one frame at a time, 2026-10-26)
Cuts with no frame yet show an empty box, so the page works before every frame is drawn.
"""
import argparse, base64, html, io, json, random, re, time
from pathlib import Path
from PIL import Image

E = html.escape
D = Path(".")


def uri(path, size=1100, q=72):
    p = D / path
    if not p.exists():
        return ""
    im = Image.open(p).convert("RGB")
    im.thumbnail((size, size))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=q)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def card(text, x, y, rot, likes):
    return (f'<div class="mg card" style="left:{x}%;top:{y}%;transform:translate(-50%,-50%) rotate({rot}deg)">'
            f'<i></i><div><s></s><span>{E(text)}</span><em>2h · Reply</em></div><b>&#9825;<small>{likes}</small></b></div>')


def layer(L):
    t = L["type"]
    if t == "cards":
        r = random.Random(L.get("seed", 1))
        x0, y0, x1, y1 = L.get("area", [0, 0, 100, 100])
        texts = L["texts"]
        out = []
        for i in range(L.get("count", len(texts))):
            x = r.uniform(x0 + 10, x1 - 10) if x1 - x0 > 20 else (x0 + x1) / 2
            y = r.uniform(y0 + 6, y1 - 6) if y1 - y0 > 12 else (y0 + y1) / 2
            out.append(card(texts[r.randrange(len(texts))], x, y, r.uniform(-8, 8),
                            r.choice(["2.1k", "845", "12k", "5.4k", "316", "1.2k"])))
        return "".join(out)
    if t == "counter":
        return f'<div class="mg counter" style="left:{L["x"]}%;top:{L["y"]}%">{E(L["text"])}</div>'
    if t == "label":
        return f'<div class="mg label" style="left:{L["x"]}%;top:{L["y"]}%">{E(L["text"])}</div>'
    if t == "stamp":
        return f'<div class="mg stamp" style="left:{L["x"]}%;top:{L["y"]}%">{E(L["text"])}</div>'
    if t == "graph":
        x, y, w, h = L["x"], L["y"], L["w"], L["h"]
        n = L.get("upto", 20)
        pts = " ".join(f"{i * 5},{100 - min(108, 2 + 1.27 ** i)}" for i in range(n + 1))
        head = '<polygon points="96,-10 102,0 91,-1" class="hd"/>' if n >= 20 else ""
        lab = f'<div class="mg glabel" style="left:{x + w}%;top:{y + 4}%">{E(L["label"])}</div>' if L.get("label") else ""
        axis = (f'<div class="mg gaxis" style="left:{x}%;top:{y + h + 1}%">{E(L.get("from", ""))}</div>'
                + (f'<div class="mg gaxis r" style="left:{x + w}%;top:{y + h + 1}%">{E(L["to"])}</div>' if L.get("to") else ""))
        return (f'<svg class="mg graph" viewBox="0 -10 100 112" preserveAspectRatio="none" '
                f'style="left:{x}%;top:{y}%;width:{w}%;height:{h}%">'
                '<line x1="0" y1="25" x2="100" y2="25" class="gr"/><line x1="0" y1="50" x2="100" y2="50" class="gr"/>'
                '<line x1="0" y1="75" x2="100" y2="75" class="gr"/>'
                f'<polyline points="0,100 100,100" class="ax"/><polyline points="{pts}" class="ln"/>{head}</svg>{axis}{lab}')
    if t == "torn":
        g = L.get("gap", 26)
        jag = lambda x0, s: " ".join(f"{x0 + s * (2.5 if i % 2 else 0)},{i * 4}" for i in range(26))
        return ('<svg class="mg torn" viewBox="0 0 100 100" preserveAspectRatio="none">'
                f'<polygon points="0,0 {jag(50 - g, 1)} 0,100"/><polygon points="100,0 {jag(50 + g, -1)} 100,100"/></svg>')
    if t == "phone":
        dy = L.get("dy", 0)
        return (f'<div class="mg phone" style="transform:translate(-50%,calc(-50% + {dy}%))"><div class="scr">'
                f'<img src="{uri(L["img"], 700)}" alt=""><div class="ui"><span>&#9825;</span><span>&#9993;</span>'
                '<span>&#10148;</span></div><div class="cap"><b>@sourabh.anime</b> Mummy ka birthday...</div>'
                f'<div class="views">&#9654; {E(L["views"])} views</div></div></div>')
    if t == "img":
        return (f'<img class="mg ovimg" src="{uri(L["src"], 600)}" '
                f'style="left:{L["x"]}%;top:{L["y"]}%;width:{L["w"]}%" alt="">')
    if t == "flash":
        return f'<div class="mg flash"><span>{E(L["text"])}</span></div>'
    if t == "nametag":
        return f'<div class="mg nametag"><b>{E(L["text"])}</b><span>{E(L.get("sub", ""))}</span></div>'
    if t == "pause":  # film freeze, not a sticker: dark yellow tint, big see-through pause icon, stopped player bar
        at = L.get("at", 38)
        views = f'<div class="mg pzviews">{E(L["views"])}</div>' if L.get("views") else ""
        icon = "" if L.get("icon") is False else '<div class="mg pzicon"><i></i><i></i></div>'
        return (f'<div class="mg pztint" style="opacity:{L.get("tint", 1)}"></div>{icon}'
                f'<div class="mg pzbar"><b style="width:{at}%"></b><s style="left:{at}%"></s></div>{views}')
    if t == "stats":  # same glass style as the pause: the paused player's own numbers, not a sticker
        rows = "".join(f'<div class="r"><span>{E(a)}</span><b>{E(b)}</b></div>' for a, b in L.get("rows", []))
        head = (f'<div class="hd"><span>{E(L["head"][0])}</span><b>{E(L["head"][1])}</b></div>' if L.get("head") else "")
        side = "left:3%;right:auto" if L.get("side") == "left" else ""
        return f'<div class="mg pzstats" style="top:{L.get("y", 8)}%;{side}">{head}{rows}</div>'
    if t == "slate":
        return f'<div class="mg slate"><i></i><span>{E(L["text"])}</span></div>'
    return ""


def frame(src, ar, layers, small=False, badge=""):
    cls = "frame small" if small else "frame"
    size = "" if small else f";width:min(100%,calc(70vh*{ar:.4f}))"
    b = f'<span class="srcb">{E(badge)}</span>' if badge else ""
    return (f'<div class="{cls}" style="aspect-ratio:{ar:.4f}{size}"><img class="base" src="{src}" alt="">'
            f'{"".join(layer(L) for L in layers)}{b}</div>')


CSS = """:root{--bg:#f2f3f5;--fg:#1c1f26;--mut:#5b6170;--card:#fff;--rule:#d6d9df;--acc:#b07800;
--dlg:#1f5fbf;--dlg-bg:#e8f0fc;--snd:#1d7a4c;--snd-bg:#e6f4ec;--mov:#a86400;--mov-bg:#fdf1de;--sht:#6a5a8c;--sht-bg:#f0edf6}
@media (prefers-color-scheme:dark){:root{--bg:#14161b;--fg:#e7e9ee;--mut:#9aa1af;--card:#1d2027;--rule:#2d313a;--acc:#f0b429;
--dlg:#7fb0ff;--dlg-bg:#1a2639;--snd:#6fd3a0;--snd-bg:#16291f;--mov:#f5b94d;--mov-bg:#2d2312;--sht:#b9a8dc;--sht-bg:#241f30}}
body{background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,sans-serif;margin:0;padding:24px max(16px,env(safe-area-inset-left))}
h1{font-size:24px;margin:0 0 4px}.sum{color:var(--mut);margin:0 0 16px}
.tabs input{display:none}.tabs label{display:inline-block;padding:8px 18px;border:1px solid var(--rule);border-bottom:none;border-radius:6px 6px 0 0;cursor:pointer;color:var(--mut)}
.tabs input:checked+label{background:var(--card);color:var(--fg);font-weight:700}
.pane{display:none;border-top:1px solid var(--rule);padding-top:16px}
.tabs label small{font-weight:400;color:var(--mut);margin-left:6px}
h2{font-size:20px;margin:20px 0 10px;max-width:1200px;border-bottom:2px solid var(--rule);padding-bottom:4px}
article{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);gap:16px;background:var(--card);border:1px solid var(--rule);border-radius:6px;padding:12px;margin:0 0 12px;max-width:1200px}
.empty{aspect-ratio:16/9;display:grid;place-items:center;background:var(--rule);color:var(--mut)}
.meta{min-width:0;display:flex;flex-direction:column;gap:14px;padding:4px 4px 4px 0}
.mhead{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.mhead .cid{font-size:22px;font-weight:700;letter-spacing:-.01em}
.mhead .tag{margin-left:auto}
.chips{display:flex;gap:6px;flex-wrap:wrap}.chips span{font-size:13px;color:var(--mut);background:var(--bg);border:1px solid var(--rule);border-radius:6px;padding:1px 8px}
.sec{display:flex;flex-direction:column;gap:6px;--c:var(--mut);--cb:var(--bg)}
.sec>h4{margin:0;font-size:11px;font-weight:800;letter-spacing:.09em;text-transform:uppercase;color:var(--c);display:flex;align-items:center;gap:6px}
.sec>h4::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--c)}
.sec.dlg{--c:var(--dlg);--cb:var(--dlg-bg)}.sec.snd{--c:var(--snd);--cb:var(--snd-bg)}.sec.mo{--c:var(--mov);--cb:var(--mov-bg)}.sec.shot{--c:var(--sht);--cb:var(--sht-bg)}
.sec.snd .txt,.sec.mo .txt,.sec.shot .txt{background:var(--cb);border-left:3px solid var(--c);border-radius:0 8px 8px 0;padding:8px 12px}
.say{background:var(--dlg-bg);border-left:3px solid var(--dlg);border-radius:0 8px 8px 0;padding:10px 12px}.say .who{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;margin-bottom:2px}
.say .who b{font-size:14px;color:var(--dlg)}.say .who i{font-size:12px;color:var(--dlg);font-style:normal;border:1px solid currentColor;border-radius:10px;padding:0 7px;opacity:.85}
.say p{margin:0;font-size:18px;line-height:1.45;font-weight:600;color:var(--fg)}
.silent{font-size:14px;color:var(--mut);font-style:italic;margin:0}
.sec .txt{margin:0;font-size:15px;line-height:1.5;color:var(--fg)}
.sec.shot .txt{font-size:14px;color:var(--mut)}

.states{display:grid;grid-template-columns:repeat(auto-fit,minmax(0,1fr));gap:8px;margin-top:8px}.states figure{margin:0}
.srcb{position:absolute;left:6px;top:6px;z-index:5;font:600 12px/1.6 system-ui,sans-serif;padding:0 8px;border-radius:9px;background:rgba(20,22,27,.78);color:#fff}
.states figcaption{font-size:12px;color:var(--mut);text-align:center}
.ref{max-width:1200px;background:var(--card);border:1px solid var(--rule);border-radius:6px;padding:12px;margin:0 0 12px}
.ref img{max-width:100%;border-radius:4px;display:block}.ref p{margin:8px 0 0;font-size:14px}
@media (max-width:760px){article{grid-template-columns:minmax(0,1fr)}}
.tag{display:inline-block;font-size:13px;font-weight:600;padding:1px 8px;border-radius:10px;margin-left:6px;border:1px solid var(--rule)}
.tag.pass{background:#1f7a3a;color:#fff;border-color:#1f7a3a}.tag.redo{background:#b3261e;color:#fff;border-color:#b3261e}
.tag.wait{color:var(--mut)}.prog{font-weight:600}
.frame{position:relative;margin:0 auto;container-type:inline-size;overflow:hidden;border-radius:4px;background:#111}
.frame .base{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.mg{position:absolute;font-family:"Helvetica Neue",Arial,sans-serif}
.mg.pztint{inset:0;background:rgba(60,44,8,.42);mix-blend-mode:multiply}
.mg.pzicon{left:50%;top:46%;width:16%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;background:rgba(255,255,255,.16);border:2px solid rgba(255,255,255,.55);backdrop-filter:blur(2px);display:flex;gap:9%;align-items:center;justify-content:center}
.mg.pzicon i{display:block;width:12%;height:42%;background:rgba(255,255,255,.85);border-radius:2px}
.mg.pzbar{left:4%;right:4%;bottom:5%;height:4px;background:rgba(255,255,255,.3);border-radius:2px}
.mg.pzviews{left:4%;bottom:8%;font:600 13px/1.4 system-ui,sans-serif;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.6)}
.mg.pzstats{right:3%;width:34%;background:rgba(20,18,10,.42);border:1px solid rgba(255,255,255,.35);border-radius:12px;backdrop-filter:blur(3px);padding:8px 10px;color:#fff;font:12px/1.5 system-ui,sans-serif}
.mg.pzstats .hd{display:flex;justify-content:space-between;align-items:baseline;border-bottom:1px solid rgba(255,255,255,.25);padding-bottom:4px;margin-bottom:4px}
.mg.pzstats .hd b{font-size:20px;color:#f0b429}.mg.pzstats .r{display:flex;justify-content:space-between;gap:8px}.mg.pzstats .r b{color:#f0b429}
.mg.pzbar b{position:absolute;left:0;top:0;bottom:0;background:#f0b429;border-radius:2px}
.mg.pzbar s{position:absolute;top:50%;width:12px;height:12px;margin:-6px 0 0 -6px;background:#f0b429;border-radius:50%}
.card{display:flex;align-items:flex-start;gap:1.2cqw;width:27%;background:#fff;color:#111;border-radius:1.4cqw;padding:1.1cqw 1.3cqw;box-shadow:0 .8cqw 2cqw rgba(0,0,0,.5)}
.card i{flex:none;width:3cqw;height:3cqw;border-radius:50%;background:linear-gradient(135deg,#f9a8d4,#a78bfa)}
.card div{flex:1;min-width:0}.card s{display:block;width:40%;height:.9cqw;border-radius:.5cqw;background:#ddd;margin:.2cqw 0 .6cqw}
.card span{display:block;font-size:1.75cqw;font-weight:600;line-height:1.25}.card em{display:block;font-style:normal;font-size:1.3cqw;color:#888;margin-top:.4cqw}
.card b{display:flex;flex-direction:column;align-items:center;color:#e0245e;font-size:2cqw;line-height:1}.card small{font-size:1.2cqw;color:#888;font-weight:400}
.counter{transform:translate(-50%,-50%);background:rgba(10,10,12,.85);color:#ffd23f;font:800 2.8cqw/1 ui-monospace,Menlo,monospace;padding:1.1cqw 2cqw;border-radius:5cqw;white-space:nowrap;border:.3cqw solid #ffd23f}
.label{background:#ffd23f;color:#111;font-weight:800;font-size:2.7cqw;padding:.7cqw 1.6cqw;border-radius:.6cqw;box-shadow:0 .5cqw 1.5cqw rgba(0,0,0,.4)}
.stamp{transform:translate(-50%,-50%) rotate(-10deg);background:#ffd23f;color:#111;border:.5cqw solid #111;font-weight:900;font-size:5.5cqw;padding:.2cqw 2cqw;font-style:italic;box-shadow:.8cqw .8cqw 0 #111}
.graph{overflow:visible}.graph .gr{stroke:rgba(255,255,255,.2);stroke-width:1;vector-effect:non-scaling-stroke}
.graph .ax{stroke:rgba(255,255,255,.8);stroke-width:2;fill:none;vector-effect:non-scaling-stroke}
.graph .ln{stroke:#3ddc84;fill:none;vector-effect:non-scaling-stroke;stroke-width:5;stroke-linejoin:round;filter:drop-shadow(0 0 4px rgba(61,220,132,.8))}.graph .hd{fill:#3ddc84}
.glabel{transform:translateX(-100%);background:#3ddc84;color:#06210f;font-weight:900;font-size:2.6cqw;padding:.6cqw 1.4cqw;border-radius:.6cqw;white-space:nowrap}
.gaxis{font-size:1.6cqw;color:#fff;background:rgba(0,0,0,.55);padding:.2cqw .8cqw;border-radius:.4cqw}.gaxis.r{transform:translateX(-100%)}
.torn{inset:0;width:100%;height:100%}.torn polygon{fill:#101014}
.phone{left:50%;top:50%;height:88%;aspect-ratio:9/19;background:#0b0b0d;border-radius:4.5cqw;padding:.9cqw;box-shadow:0 0 0 .35cqw #3a3a40,0 2cqw 5cqw rgba(0,0,0,.6)}
.phone .scr{position:relative;width:100%;height:100%;border-radius:3.8cqw;overflow:hidden;background:#222}
.phone .scr img{width:100%;height:100%;object-fit:cover;display:block}
.phone .ui{position:absolute;right:1.2cqw;bottom:22%;display:flex;flex-direction:column;gap:1.6cqw;color:#fff;font-size:2.6cqw;text-shadow:0 0 .6cqw #000}
.phone .cap{position:absolute;left:1.4cqw;right:5cqw;bottom:12%;color:#fff;font-size:1.4cqw;text-shadow:0 0 .6cqw #000}
.phone .views{position:absolute;left:50%;bottom:2.5%;transform:translateX(-50%);background:rgba(0,0,0,.75);color:#ffd23f;font:800 2.2cqw/1 ui-monospace,Menlo,monospace;padding:.7cqw 1.4cqw;border-radius:3cqw;white-space:nowrap}
.ovimg{transform:translate(-50%,-50%);border-radius:50%;aspect-ratio:1;object-fit:cover;box-shadow:0 0 0 .6cqw #fff,0 0 3cqw 1cqw rgba(255,255,255,.9)}
.flash{left:50%;top:34%;width:26%;aspect-ratio:1;transform:translate(-50%,-50%);border:.5cqw dashed #ff4d4d;border-radius:50%}
.flash span{position:absolute;left:50%;top:100%;transform:translateX(-50%);white-space:nowrap;background:#ff4d4d;color:#fff;font-weight:800;font-size:2cqw;padding:.3cqw 1cqw;border-radius:.5cqw}
.nametag{left:4%;bottom:8%;background:rgba(10,10,12,.9);border-left:1.2cqw solid #ffd23f;padding:1.2cqw 2.4cqw;color:#fff}
.nametag b{display:block;font-size:4.6cqw;letter-spacing:.2cqw;line-height:1.1}.nametag span{font-size:2.1cqw;color:#ffd23f}
.slate{left:3%;top:4%;background:#111;color:#fff;font-weight:800;font-size:2.6cqw;padding:3.2cqw 1.6cqw 1cqw;border-radius:.6cqw}
.slate i{position:absolute;left:0;right:0;top:0;height:2.2cqw;background:repeating-linear-gradient(45deg,#fff 0 1.6cqw,#111 1.6cqw 3.2cqw);border-radius:.6cqw .6cqw 0 0}
"""


def named(text, names):
    """Cast ids (OLDBOY) to the names Sourabh reads (Old Sourabh): board["names"], else Title Case."""
    return re.sub(r"\b[A-Z][A-Z0-9]{2,}\b", lambda m: names.get(m.group(0), m.group(0)), text)


def speeches(line, names):
    """'SOURABH [warm]: Aur haan. OLDBOY [dizzy]: Phir se?' -> [(name, mood, words), ...]"""
    ms = list(re.finditer(r"\b([A-Z][A-Z0-9]{2,})\s*(?:\[([^\]]*)\])?\s*:\s*", line or ""))
    out = []
    for k, m in enumerate(ms):
        end = ms[k + 1].start() if k + 1 < len(ms) else len(line)
        who = names.get(m.group(1), m.group(1).title())
        out.append((who, m.group(2) or "", line[m.end():end].strip()))
    return out


def tag(v):
    if not v:
        return '<span class="tag wait">not checked</span>'
    if v == "pass":
        return '<span class="tag pass">passes</span>'
    return f'<span class="tag redo">{E(v)}</span>'


def main():
    global D
    ap = argparse.ArgumentParser()
    ap.add_argument("board_dir")
    ap.add_argument("--watch", action="store_true")
    a = ap.parse_args()
    D = Path(a.board_dir)
    if not a.watch:
        return build()
    last = None
    while True:
        files = [D / "cuts.json", D / "checks.json", *sorted((D / "frames").glob("*.png"))]
        state = [(f.name, f.stat().st_mtime) for f in files if f.exists()]
        if state != last:
            time.sleep(1)  # let a frame finish writing
            try:
                build(live=True)
                last = state
            except Exception as e:  # cuts.json mid-write: try again next tick
                print("retry:", e)
        time.sleep(3)


def tabs(rows, scenes, refs, n_refs):
    """All + one tab per scene (when there are several) + references; plain rows when there is only one pane."""
    if len(scenes) > 1:
        panes = [("All", f"{sum(v[1] for v in scenes.values()):.1f}s", "".join(rows))]
        panes += [(k, f"{v[1]:.1f}s", "".join(v[0])) for k, v in scenes.items()]
    else:
        panes = [("Board", "", "".join(rows))]
    if n_refs:
        panes.append((f"References ({n_refs})", "", refs))
    if len(panes) == 1:
        return panes[0][2]
    show = ",".join(f"#t{i}:checked~#p{i}" for i in range(len(panes)))
    return (f'<style>{show}{{display:block}}</style><div class="tabs">'
            + "".join(f'<input type="radio" name="t" id="t{i}"{" checked" if i == 0 else ""}>'
                      f'<label for="t{i}">{E(n)}{f"<small>{d}</small>" if d else ""}</label>'
                      for i, (n, d, _) in enumerate(panes))
            + "".join(f'<div class="pane" id="p{i}">{b}</div>' for i, (_, _, b) in enumerate(panes)) + "</div>")


def build(live=False):
    board = json.loads((D / "cuts.json").read_text())
    cf = D / "checks.json"
    checks = json.loads(cf.read_text()) if cf.exists() else {}
    sf = D / "sources.json"  # which model drew each frame: {"O04": "ChatGPT"}; default board["source"]
    sources = json.loads(sf.read_text()) if sf.exists() else {}
    names = board.get("names", {})
    out = D / "out"
    out.mkdir(exist_ok=True)
    total = sum(float(c["secs"]) for c in board["cuts"])
    rows, t, scene = [], 0.0, None
    scenes = {}  # scene name -> [its rows, its seconds], in film order
    for c in board["cuts"]:
        if c.get("scene") != scene and isinstance(c.get("scene"), str):
            rows.append(f'<h2>{E(c["scene"])}</h2>')
        scene = c.get("scene")
        sc = scenes.setdefault(scene if isinstance(scene, str) else "Board", [[], 0.0])
        sc[1] += float(c["secs"])
        f = D / "frames" / f"{c['id']}.png"
        src, ar = "", 16 / 9
        if f.exists():
            with Image.open(f) as im:
                ar = im.width / im.height
            src = uri(f"frames/{c['id']}.png")
        chips = "".join(f"<span>{E(x)}</span>" for x in (c.get("shot", ""), f"{c['secs']} s", f"{int(t // 60)}:{t % 60:04.1f}") if x)
        mo = c.get("motion") or {}
        badge = sources.get(c["id"], board.get("source", ""))
        pic = frame(src, ar, mo.get("layers", []), badge=badge) if src else '<div class="empty">no frame yet</div>'
        alts = [(v, D / v["dir"] / f"{c['id']}.png") for v in board.get("versions", [])]
        alts = [(v, f) for v, f in alts if f.exists()]
        if alts:
            pic += '<div class="states alts">' + "".join(
                f'<figure>{frame(uri(str(f.relative_to(D)), 500, 65), ar, [], True, v["label"])}'
                f'<figcaption>{E(v["label"])} version</figcaption></figure>' for v, f in alts) + "</div>"
        if src and mo.get("states"):
            small = uri(f"frames/{c['id']}.png", 500, 65)
            pic += '<div class="states">' + "".join(
                f'<figure>{frame(small, ar, s.get("layers", []), True)}<figcaption>{E(s.get("t", ""))}</figcaption></figure>'
                for s in mo["states"]) + "</div>"
        says = speeches(c.get("line", ""), names)
        talk = ("".join(f'<div class="say"><div class="who"><b>{E(w)}</b>{f"<i>{E(m)}</i>" if m else ""}</div>'
                        f'<p>{E(x)}</p></div>' for w, m, x in says) if says else '<p class="silent">No dialogue</p>')
        rows.append(f'<article id="{c["id"]}"><div class="pic">{pic}</div><div class="meta">'
                    f'<div class="mhead"><span class="cid">{c["id"]}</span><div class="chips">{chips}</div>'
                    + (tag(checks.get(c["id"])) if src else "") + "</div>"
                    + f'<div class="sec dlg"><h4>Dialogue</h4>{talk}</div>'
                    + (f'<div class="sec snd"><h4>Sound</h4><p class="txt">{E(c["sound"])}</p></div>' if c.get("sound") else "")
                    + (f'<div class="sec mo"><h4>Motion</h4><p class="txt">{E(named(mo["note"], names))}</p></div>'
                       if mo.get("note") else "")
                    + f'<div class="sec shot"><h4>Shot</h4><p class="txt">{E(named(c["picture"], names))}</p></div>'
                    + "</div></article>")
        sc[0].append(rows[-1])
        t += float(c["secs"])
    refs = "".join(f'<div class="ref"><img src="{uri(r["path"], 1600, 80)}" alt="">'
                   f'<p><b>{E(r["path"])}</b> · {E(r.get("note", ""))}</p></div>' for r in board.get("references", []))
    title = E(board.get("title", "Rough board"))
    n_refs = len(board.get("references", []))
    ids = [c["id"] for c in board["cuts"]]
    drawn = sum((D / "frames" / f"{i}.png").exists() for i in ids)
    passed = sum(checks.get(i) == "pass" for i in ids)
    prog = f'<span class="prog">{drawn} of {len(ids)} drawn, {passed} checked and passing</span> · ' if live else ""
    page = (f"<title>{title}</title>" + ('<meta http-equiv="refresh" content="10">' if live else "")
            + f"<style>{CSS}</style><h1>{title}</h1>"
            f'<p class="sum">{prog}{len(board["cuts"])} cuts · {total:.1f}s</p>'
            + tabs(rows, scenes, refs, n_refs))
    (out / "sheet.html").write_text(page)
    print(f"{out/'sheet.html'}  {total:.1f}s, {len(board['cuts'])} cuts")


if __name__ == "__main__":
    main()
