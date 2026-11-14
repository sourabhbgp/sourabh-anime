#!/usr/bin/env python3
"""Convert a posted-reel HyperFrames composition (1080x1920) to the 16:9 stage (1920x1080).

Usage (from copy/):  python3 tools/to_wide.py s1 [hook-c s3 ...]   |   python3 tools/to_wide.py --all  [--seed]
  reads   video/compositions/<name>.html   (never edited)
  reads   panel-map.json + panel-map.d/*.json deep-merged over it (later files win). Never writes them, except
          --seed (setup only, not during parallel builds) which adds empty entries for unseen panels to panel-map.json
  writes  video/wide/<name>.html           (the 16:9 composition, same id, same timeline)
          video/hosts/<name>/              (a host project to render or check that one scene: index.html + symlinks)
          todo/<name>.json                 (static list of every value that must be re-measured; tools/wide_todo.py adds
                                            the runtime origins/drifts and writes todo/<name>.md)

How the conversion works (details in STAGE-NOTES.md):
  * frame: root, .shot, .kb, .jolt and img.panel become 1920x1080; panels fill the frame (object-fit: cover).
  * placement: every value in OLD px (1080x1920 panel coordinates) is mapped to NEW px with a placement
    P = [sx, sy, dx, dy]  (new = s*old + d). Each panel has one placement in the map (default: the old picture
    centred at full height, [0.5625, 0.5625, 656.25, 0], which is exactly right for the placeholder art).
  * overlays (mouths, svgs, phone screens, sprites, stickers, anything that is not a panel or a full-frame fill)
    are wrapped one by one in <div class="wol"> carrying their placement as a CSS matrix; their own content,
    sizes and GSAP x/y stay in old px. A per-overlay placement in the map re-places it on the new art.
  * full-frame fills (tints, glows, vignettes, shade, dips): px gradient centres/sizes are mapped with the
    placement (subject glows), %-centred vignettes are rescaled to the new frame aspect.
  * Ken Burns: the IIFE gets a wrapped gsap; on .kb/.jolt/img.panel elements, transformOrigin "Apx Bpx" is
    mapped by the placement (or replaced by the map's measured origin) and x/y drifts are multiplied by the
    placement scale (or the map's xy factors). Scale amounts, times, eases and cuts are untouched.
"""
import json, re, sys, html
from pathlib import Path

COPY = Path(__file__).resolve().parent.parent
VIDEO = COPY / "video"
SRC_DIR = VIDEO / "compositions"
OUT_DIR = VIDEO / "wide"
MAP = COPY / "panel-map.json"
TODO_DIR = COPY / "todo"
OW, OH, NW, NH = 1080, 1920, 1920, 1080
CENTRE = [0.5625, 0.5625, 656.25, 0.0]
SCENES = ["hook-c", "s1", "s3", "s4", "b-s5", "s6", "b-s7", "s8"]
FRAME_CLS = {"stage", "shot", "kb", "jolt"}
VOID = {"img", "br", "hr", "input", "meta", "link", "source"}


# ---------------------------------------------------------------- tiny HTML tree (hand-written, well-formed input)
class Node:
    def __init__(s, tag, start, tag_end, attrs):
        s.tag, s.start, s.tag_end, s.attrs = tag, start, tag_end, attrs
        s.close_start = s.end = tag_end
        s.children, s.parent = [], None

    def get(s, k):
        m = re.search(r'\b' + k + r'="([^"]*)"', s.attrs)
        return m.group(1) if m else None

    @property
    def cls(s):
        return set((s.get("class") or "").split())


TAG = re.compile(r'<!--.*?-->|<(/?)([a-zA-Z][\w:-]*)((?:[^>"]|"[^"]*")*?)(/?)>', re.S)


def parse(text, lo, hi):
    root = Node("#root", lo, lo, "")
    root.close_start = root.end = hi
    stack, pos = [root], lo
    while True:
        m = TAG.search(text, pos, hi)
        if not m:
            break
        pos = m.end()
        if m.group(0).startswith("<!--"):
            continue
        close, tag, attrs, selfc = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        if close:
            while stack[-1].tag != tag:
                stack.pop()  # tolerate unclosed
            n = stack.pop()
            n.close_start, n.end = m.start(), m.end()
            continue
        n = Node(tag, m.start(), m.end(), attrs)
        n.parent = stack[-1]
        stack[-1].children.append(n)
        if tag == "svg":  # opaque: jump to its matching close
            depth, p = 1, m.end()
            for t in re.finditer(r'<(/?)svg\b[^>]*?(/?)>', text[m.end():hi]):
                if t.group(2):
                    continue
                depth += -1 if t.group(1) else 1
                if depth == 0:
                    n.close_start, n.end = m.end() + t.start(), m.end() + t.end()
                    break
            pos = n.end
            continue
        if selfc or tag in VOID:
            continue
        stack.append(n)
    return root


# ---------------------------------------------------------------- CSS helpers
def num(v):
    v = round(v, 4)
    return str(int(v)) if v == int(v) else str(v)


def map_bg(css, P, notes, where):
    """Map px gradient geometry from old panel px to new frame px with placement P; rescale %-centred ones."""
    sx, sy, dx, dy = P

    def radial(m):
        body = m.group(1)
        depth, i = 0, 0
        for i, ch in enumerate(body):
            depth += ch == "("
            depth -= ch == ")"
            if ch == "," and depth == 0:
                break
        pre, rest = body[:i], body[i:]
        g = re.fullmatch(r'\s*(circle|ellipse)?\s*(?:(-?[\d.]+)px)?\s*(?:(-?[\d.]+)px)?\s*'
                         r'(?:at\s+(-?[\d.]+)(px|%)\s+(-?[\d.]+)(px|%))?\s*', pre)
        if not g or "rgb" in pre or "#" in pre:
            if "rgb" in pre or "#" in pre:  # no prelude: centred, farthest-corner: frame-relative already
                return m.group(0)
            notes.append(f"{where}: radial prelude not understood, kept: {pre.strip()}")
            return m.group(0)
        shape, w, h, x, xu, y, yu = g.groups()
        if x is None:  # centred, no position
            if w:
                notes.append(f"{where}: radial without position kept as is")
            return m.group(0)
        if xu == "px":
            nx, ny = sx * float(x) + dx, sy * float(y) + dy
            pos = f"at {num(nx)}px {num(ny)}px"
            if shape == "circle" or (w and not h):
                size = f"circle {num(float(w) * sx)}px" if w else (shape or "")
            else:
                size = f"{shape or 'ellipse'} {num(float(w) * sx)}px {num(float(h) * sy)}px" if w else (shape or "")
        else:  # frame-relative vignette: keep its share of the frame
            pos = f"at {x}% {y}%"
            fx, fy = NW / OW, NH / OH
            if w:
                hh = float(h) if h else float(w)
                size = f"ellipse {num(float(w) * fx)}px {num(hh * fy)}px"
            else:
                size = shape or ""
        return "radial-gradient(" + (size + " " if size else "") + pos + rest + ")"

    def linear(m):
        body = m.group(1)
        head = body.split(",", 1)[0].strip()
        if head in ("180deg", "to bottom", "0deg", "to top"):
            if head in ("0deg", "to top"):
                notes.append(f"{where}: upward linear gradient px stops mapped as if top-down")
            return "linear-gradient(" + re.sub(r'(-?[\d.]+)px', lambda q: num(sy * float(q.group(1)) + dy) + "px", body) + ")"
        if "px" in body:
            notes.append(f"{where}: angled linear gradient with px stops kept: {head}")
        elif head.endswith("deg") and head not in ("90deg", "270deg"):
            notes.append(f"{where}: angled linear gradient ({head}) now spans a wide frame: check the look")
        elif head in ("90deg", "270deg", "to right", "to left"):
            notes.append(f"{where}: horizontal gradient now spans the wide frame: check")
        return m.group(0)

    css = re.sub(r'radial-gradient\(((?:[^()]|\([^()]*\))*)\)', radial, css)
    css = re.sub(r'linear-gradient\(((?:[^()]|\([^()]*\))*)\)', linear, css)
    return css


def css_rules(style):
    """{class: rule body} for simple .class rules (first class in the selector list)."""
    out = {}
    for m in re.finditer(r'(^|\n)([^{}\n@]+)\{([^}]*)\}', style):
        for sel in m.group(2).split(","):
            sel = sel.strip()
            if re.fullmatch(r'\.[\w-]+', sel):
                out[sel[1:]] = m.group(3)
    return out


def is_full(style):
    s = style.replace(" ", "")
    if re.search(r'(^|;)inset:', s):
        return True
    return all(k in s for k in ("left:0", "top:0", "width:1080px", "height:1920px"))


# ---------------------------------------------------------------- the conversion
MAP_D = COPY / "panel-map.d"


def deep_merge(a, b):
    """b over a: dicts merge key by key (per panel, per scene, per kb/overlay), anything else is replaced."""
    for k, v in b.items():
        if isinstance(v, dict) and isinstance(a.get(k), dict):
            deep_merge(a[k], v)
        else:
            a[k] = v
    return a


def load_base():
    if MAP.exists():
        return json.loads(MAP.read_text())
    return {"_doc": "see STAGE-NOTES.md", "frame": [NW, NH], "default_place": CENTRE, "panels": {}, "src": {}, "scenes": {}}


def load_map():
    """panel-map.json with every panel-map.d/*.json deep-merged over it (sorted by name, later files win).
    Builders write ONLY their own panel-map.d/<builder>.json; nothing in a parallel build writes panel-map.json."""
    M = load_base()
    for f in sorted(MAP_D.glob("*.json")) if MAP_D.is_dir() else []:
        deep_merge(M, json.loads(f.read_text()))
    return M


def convert(sid, M):
    text = (SRC_DIR / f"{sid}.html").read_text()
    t0 = text.index("<template>")
    st_open, st_close = text.index("<style>", t0), text.index("</style>", t0)
    style = text[st_open:st_close]
    rules = css_rules(style)
    root_m = re.search(r'<div id="' + re.escape(sid) + r'-root"', text)
    script_at = text.index("<script>", root_m.start())
    tree = parse(text, root_m.start(), script_at)
    root = tree.children[0]
    SC = M["scenes"].setdefault(sid, {})
    SC.setdefault("kb", {}); SC.setdefault("overlays", {}); SC.setdefault("fills", {})
    todo = {"scene": sid, "panels": [], "kb": [], "overlays": [], "fills": [], "assets": [], "notes": []}
    cfg = {}  # runtime config for frame elements: id -> {p, origin, xy}
    seen_panels = []
    pre = sid + "-"
    short = lambda i: i[len(pre):] if i and i.startswith(pre) else i

    def panel_place(old_src):
        e = M["panels"].get(old_src)
        if e is None:
            e = M["panels"][old_src] = {"src": None, "place": None, "measured": False}
        return e.get("place") or M.get("default_place", CENTRE)

    def first_panel(n):
        for c in n.children:
            if c.tag == "img" and "panel" in c.cls:
                return c.get("src")
        for c in n.children:
            if c.tag != "svg":
                r = first_panel(c)
                if r:
                    return r
        return None

    def ctx_place(container):
        """placement of the innermost frame container's first panel (shot level: its kb's panel)."""
        p = first_panel(container)
        if not p:
            return M.get("default_place", CENTRE), None
        return panel_place(p), p

    def matrix(P):
        return f"matrix({num(P[0])},0,0,{num(P[1])},{num(P[2])},{num(P[3])})"

    repl = {}  # node -> (new_start_tag or None, wrap_open, wrap_close)
    fill_classes = set()

    def set_tag(n, new):
        o = repl.get(n, [None, "", ""])
        o[0] = new
        repl[n] = o

    def wrap(first, last, key, P, what):
        ov = SC["overlays"].setdefault(key, {"place": None})
        Pn = ov.get("place") or P
        a = repl.get(first, [None, "", ""]); a[1] = (f'<div class="wol" data-wol="{key}" style="position:absolute;left:0;top:0;'
                                                   f'width:{OW}px;height:{OH}px;transform-origin:0 0;transform:{matrix(Pn)};pointer-events:none">') + a[1]
        repl[first] = a
        b = repl.get(last, [None, "", ""]); b[2] = b[2] + "</div>"
        repl[last] = b
        todo["overlays"].append({"key": key, "what": what, "default_place": P, "place": Pn, "measured": ov.get("place") is not None})

    def start_tag(n):
        return text[n.start:n.tag_end]

    def restyle(n, fn):
        tag = start_tag(n)
        st = n.get("style")
        if st is None:
            return
        new = fn(html.unescape(st))
        set_tag(n, tag.replace(f'style="{st}"', f'style="{new}"'))

    def describe(n):
        i = n.get("id")
        c = n.get("class")
        src = n.get("src")
        bits = [n.tag]
        if i: bits.append("#" + short(i))
        if c: bits.append("." + ".".join(c.split()))
        if src: bits.append(src.split("/")[-1])
        return " ".join(bits)

    def walk(container):
        P, psrc = ctx_place(container)
        kids = container.children
        i = 0
        while i < len(kids):
            n = kids[i]
            cl = n.cls
            nid = n.get("id")
            if n.tag == "div" and cl & FRAME_CLS:
                if cl & {"kb", "jolt"} and nid:
                    k = short(nid)
                    e = SC["kb"].setdefault(k, {"origin": None, "xy": None})
                    cfg[nid] = {"p": P, "origin": e.get("origin"), "xy": e.get("xy")}
                    todo["kb"].append({"key": k, "panel": psrc, "place": P, "origin": e.get("origin"), "xy": e.get("xy")})
                walk(n)
                i += 1
                continue
            if n.tag == "img" and "panel" in cl:
                src = n.get("src")
                Pp = panel_place(src)
                if src not in seen_panels:
                    seen_panels.append(src)
                if nid:
                    cfg[nid] = {"p": Pp, "origin": None, "xy": None}
                if n.get("style") and "-gradient" in n.get("style"):
                    notes = []
                    restyle(n, lambda s: map_bg(s, Pp, notes, describe(n)))
                    todo["notes"] += notes
                    todo["fills"].append({"key": short(nid) or describe(n), "what": describe(n) + " (panel with a gradient mask)",
                                          "place": Pp})
                i += 1
                continue
            st = html.unescape(n.get("style") or "")
            rule = "".join(rules.get(c, "") for c in cl)
            full = is_full(st) or (is_full(rule) and not re.search(r'(^|;)\s*(left|top|width)\s*:', st))
            has_bg = "background" in st or "background" in rule or "box-shadow" in rule
            if n.tag == "div" and not n.children and full and has_bg:
                fill_classes.update(cl)
                k = short(nid) or describe(n)
                Pf = (SC["fills"].get(k) or {}).get("place") or P
                notes = []
                if "background" in st:
                    restyle(n, lambda s: map_bg(s.replace('left:0;top:0;width:1080px;height:1920px', 'inset:0'), Pf, notes, describe(n)))
                todo["notes"] += notes
                if nid:
                    cfg[nid] = {"p": Pf, "origin": None, "xy": None}
                if "px" in st and "gradient" in st:
                    SC["fills"].setdefault(k, {"place": None})
                    todo["fills"].append({"key": k, "what": describe(n) + " (gradient placed in px)", "place": Pf,
                                          "measured": SC["fills"][k].get("place") is not None})
                i += 1
                continue
            if n.tag == "img" and (full or "fs-bg" in cl):
                if n.get("style"):
                    restyle(n, lambda s: s.replace("width:1080px;height:1920px", f"width:{NW}px;height:{NH}px;object-fit:cover"))
                if n.get("src") not in seen_panels:
                    seen_panels.append(n.get("src"))
                    panel_place(n.get("src"))
                i += 1
                continue
            # overlay: group a mouth set (ids ...m0..m3 in a row)
            j = i
            mm = re.fullmatch(r'(.*m)\d', short(nid) or "")
            if mm and n.tag == "img":
                while j + 1 < len(kids) and re.fullmatch(re.escape(mm.group(1)) + r'\d', short(kids[j + 1].get("id")) or ""):
                    j += 1
                key, what = mm.group(1), f"mouth set {mm.group(1)}0-{short(kids[j].get('id'))[-1]} on {psrc and psrc.split('/')[-1]}"
            else:
                key = short(nid) or f"{short(container.get('id')) or 'stage'}.o{i}"
                what = describe(n)
            wrap(kids[i], kids[j], key, P, what)
            i = j + 1

    walk(root)

    # serialise
    def ser(n):
        if n.tag == "#root":
            out, p = [], n.start
            for c in n.children:
                out.append(text[p:c.start]); out.append(ser(c)); p = c.end
            out.append(text[p:n.end])
            return "".join(out)
        r = repl.get(n, [None, "", ""])
        head = r[0] if r[0] is not None else text[n.start:n.tag_end]
        if n.tag == "svg" or not n.children:
            body = text[n.tag_end:n.end]
        else:
            out, p = [], n.tag_end
            for c in n.children:
                out.append(text[p:c.start]); out.append(ser(c)); p = c.end
            out.append(text[p:n.end])
            body = "".join(out)
        return r[1] + head + body + r[2]

    body = ser(tree)
    body = body.replace(f'data-width="{OW}" data-height="{OH}"', f'data-width="{NW}" data-height="{NH}"', 1)

    # CSS
    notes = []
    def fix_rule(m):
        sel, b = m.group(1), m.group(2)
        bare = re.sub(r'/\*.*?\*/', '', sel, flags=re.S)
        names = set(re.findall(r'\.([\w-]+)', bare))
        if names & {"shot", "kb", "jolt", "panel"}:
            b = b.replace(f"width: {OW}px; height: {OH}px", f"width: {NW}px; height: {NH}px")
        if "fs-bg" in names:
            b = re.sub(r'left: -60px; top: -60px; width: 1200px; height: 2040px', 'left: -40px; top: -40px; width: 2000px; height: 1160px', b)
        if f'id="{sid}-root"' in sel or f'[id="{sid}-root"]' in sel:
            b = b.rstrip().rstrip(";") + "; overflow: hidden; "
        if "gradient" in b and re.fullmatch(r'\s*\.[\w-]+\s*', bare) and names <= fill_classes:
            b = map_bg(b, M.get("default_place", CENTRE), notes, "css " + sel.strip())
        return sel + "{" + b + "}"
    new_style = re.sub(r'([^{}]+)\{([^}]*)\}', fix_rule, style)
    todo["notes"] += notes

    # script: wrapped gsap
    script_end = text.index("</script>", script_at)
    script = text[script_at:script_end]
    assert script.count("(function () {") == 1 and script.rstrip().endswith("})();"), sid + ": unexpected script shape"
    cfg_js = json.dumps(cfg, separators=(",", ":"))
    script = script.replace("(function () {", SHIM + "(function (gsap) {", 1)
    k = script.rstrip().rfind("})();")
    script = script[:k] + f"}})(window.__wideGsap(window.gsap, {cfg_js}));" + script[k + 5:]

    out = text[:st_open] + new_style + text[st_close:root_m.start()] + body + script + text[script_end:]

    # asset src map (mouths, cut-outs, masks, panels): exact path swaps
    used = sorted(set(re.findall(r'(?:src="|url\()(assets/[^")]+)', text)))
    for a in used:
        new = (M["panels"].get(a) or {}).get("src") or M["src"].get(a)
        if new:
            out = out.replace(f'src="{a}"', f'src="{new}"').replace(f'url({a})', f'url({new})')
    for a in seen_panels:
        e = M["panels"].get(a, {})
        todo["panels"].append({"old": a, "src": e.get("src"), "place": e.get("place") or M.get("default_place", CENTRE),
                               "measured": bool(e.get("measured"))})
    for a in used:
        if a in seen_panels:
            continue
        kind = "mouth" if "/mouths/" in a else ("mask" if a.endswith("-scr.png") else "image")
        todo["assets"].append({"old": a, "kind": kind, "new": M["src"].get(a)})
    return out, todo


SHIM = r"""window.__wideGsap = window.__wideGsap || function (g, C) {
  // 16:9 stage shim (copy/tools/to_wide.py): on frame elements, map transformOrigin px and scale x/y drifts.
  const L = (window.__wideLog = window.__wideLog || []);
  const cf = (e) => e && e.id && C[e.id];
  const fix = (e, v) => {
    const c = cf(e); if (!c || !v || typeof v !== "object" || Array.isArray(v)) return v;
    const o = Object.assign({}, v);
    if (typeof o.transformOrigin === "string") {
      const m = o.transformOrigin.match(/^\s*(-?[\d.]+)px\s+(-?[\d.]+)px\s*$/);
      if (m) { const a = +m[1], b = +m[2]; const n = c.origin || [c.p[0] * a + c.p[2], c.p[1] * b + c.p[3]];
        o.transformOrigin = n[0] + "px " + n[1] + "px"; L.push({ id: e.id, k: "origin", old: [a, b], now: n, set: !!c.origin }); }
      else L.push({ id: e.id, k: "origin%", old: o.transformOrigin });
    }
    ["x", "y"].forEach((k, i) => { if (typeof o[k] === "number" && o[k] !== 0) { const f = c.xy ? c.xy[i] : c.p[i];
      L.push({ id: e.id, k: k, old: o[k], now: o[k] * f, set: !!c.xy }); o[k] = o[k] * f; } });
    return o;
  };
  const run = (fn, t, vs) => {
    const arr = Array.isArray(t) ? t : [t];
    if (arr.length > 1 && arr.some(cf)) { let r; arr.forEach((e) => { r = fn(e, vs.map((v) => fix(e, v))); }); return r; }
    return fn(t, vs.map((v) => fix(arr[0], v)));
  };
  const W = Object.create(g);
  W.set = (t, v) => run((e, [w]) => g.set(e, w), t, [v]);
  W.timeline = (...a) => {
    const tl = g.timeline(...a);
    const to = tl.to.bind(tl), set = tl.set.bind(tl), from = tl.from.bind(tl), ft = tl.fromTo.bind(tl);
    tl.to = (t, v, p) => run((e, [w]) => to(e, w, p), t, [v]);
    tl.set = (t, v, p) => run((e, [w]) => set(e, w, p), t, [v]);
    tl.from = (t, v, p) => run((e, [w]) => from(e, w, p), t, [v]);
    tl.fromTo = (t, a1, b1, p) => run((e, [w1, w2]) => ft(e, w1, w2, p), t, [a1, b1]);
    return tl;
  };
  return W;
};
"""


def host(sid, dur):
    return f"""<!doctype html><html><head><meta charset="UTF-8" />
<meta name="viewport" content="width={NW}, height={NH}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{NW}px;height:{NH}px;overflow:hidden;background:#000}}
#root{{position:relative;width:{NW}px;height:{NH}px;overflow:hidden}}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="{NW}" data-height="{NH}">
<div id="sc-{sid}" data-composition-id="{sid}" data-composition-src="wide/{sid}.html" data-start="0" data-duration="{dur}" data-track-index="1" data-width="{NW}" data-height="{NH}"></div>
</div><script>window.__timelines=window.__timelines||{{}};window.__timelines["main"]=gsap.timeline({{paused:true}});</script></body></html>
"""


def main(argv):
    seed = "--seed" in argv
    argv = [a for a in argv if a != "--seed"]
    names = SCENES if argv == ["--all"] or not argv else argv
    M = load_map()
    OUT_DIR.mkdir(exist_ok=True); TODO_DIR.mkdir(exist_ok=True)
    for sid in names:
        out, todo = convert(sid, M)
        (OUT_DIR / f"{sid}.html").write_text(out)
        dur = json.loads((VIDEO / "specs" / f"{sid}.json").read_text())["duration"]
        hd = VIDEO / "hosts" / sid
        hd.mkdir(parents=True, exist_ok=True)
        (hd / "index.html").write_text(host(sid, dur))
        (hd / "hyperframes.json").write_text('{"name": "wide-%s"}\n' % sid)
        for ln, tgt in (("assets", "../../assets"), ("wide", "../../wide")):
            if not (hd / ln).is_symlink():
                (hd / ln).symlink_to(tgt)
        todo["duration"] = dur
        (TODO_DIR / f"{sid}.json").write_text(json.dumps(todo, indent=1))
        print(f"{sid}: {len(todo['panels'])} panels, {len(todo['kb'])} kb, {len(todo['overlays'])} overlays, "
              f"{len(todo['fills'])} px fills, {len(todo['assets'])} other assets, {len(todo['notes'])} notes")
    if seed:  # setup only, never during parallel builds: add empty entries for unseen panels/kb/overlays to the base map
        base = load_base()
        for k, v in M["panels"].items():
            base["panels"].setdefault(k, {"src": None, "place": None, "measured": False})
        for sid, sc in M["scenes"].items():
            bs = base["scenes"].setdefault(sid, {})
            for part in ("kb", "overlays", "fills"):
                for k in sc.get(part, {}):
                    bs.setdefault(part, {}).setdefault(k, {"origin": None, "xy": None} if part == "kb" else {"place": None})
        MAP.write_text(json.dumps(base, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
