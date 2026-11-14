#!/usr/bin/env python3
"""phones: rewrite the phone-screen shots in video/wide/<sid>.html (s4, s6, b-s7) on the drawn close plates.
Run AFTER tools/to_wide.py <sid> (and after b4's patch.py for b-s7):  python3 new/derived/phones/patch.py s4 s6 b-s7
Reads data.json (build.py). Idempotent: a patched file is detected by its PHONES marker and left alone."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); COPY = os.path.abspath(os.path.join(H, "../../.."))
D = json.load(open(os.path.join(H, "data.json")))
MARK = "<!-- PHONES patched -->"
S_START, S_END = 1.0, 1.3   # s6 gentle push: screen bbox is ~48% of frame height at 1.0, ~62% at 1.3

CSS = """
/* PHONES: drawn close plates, UI warped onto the blank screen (4-corner quad), fingers in front (front layer) */
.phui { position: absolute; left: 0; top: 0; transform-origin: 0 0; overflow: hidden; font-family: "Baloo 2", sans-serif; }
.phsheen { position: absolute; inset: 0; pointer-events: none;
  background: linear-gradient(118deg, rgba(255,255,255,0) 28%, rgba(255,255,255,.11) 38%, rgba(255,255,255,0) 50%),
              linear-gradient(180deg, rgba(255,255,255,.07) 0%, rgba(255,255,255,0) 26%); }
.ph4 { position: absolute; inset: 0;
  background: radial-gradient(circle at 22% 18%, #F4B6A6 0%, rgba(244,182,166,0) 46%), radial-gradient(circle at 82% 42%, #B8A5DD 0%, rgba(184,165,221,0) 52%),
              radial-gradient(circle at 30% 86%, #F0C68E 0%, rgba(240,198,142,0) 50%), radial-gradient(circle at 78% 92%, #D99BB8 0%, rgba(217,155,184,0) 45%), #CDB8D3; }
.ph4 .plk { position: absolute; left: 50%; top: 34px; width: 22px; height: 29px; margin-left: -11px; }
.ph4 .ptime { position: absolute; left: 0; right: 0; top: 64px; text-align: center; font-weight: 600; font-size: 100px; line-height: 1; color: #FFFFFF; text-shadow: 0 3px 12px rgba(80,40,70,.25); }
.pcard4 { position: absolute; left: 22px; width: 326px; height: 152px; border-radius: 30px; background: rgba(255,255,255,.93); box-shadow: 0 6px 18px rgba(70,40,70,.18); color: #2B2340; }
.pcard4 .pav4 { position: absolute; left: 16px; top: 16px; width: 44px; height: 44px; border-radius: 50%; color: #fff; font-weight: 800; font-size: 26px; line-height: 50px; text-align: center; }
.pcard4 .pnm4 { position: absolute; left: 72px; top: 15px; font-weight: 800; font-size: 30px; line-height: 48px; }
.pcard4 .pab4 { position: absolute; right: 18px; top: 26px; font-weight: 600; font-size: 22px; line-height: 1; color: #8C8398; }
.pcard4 .ptx4 { position: absolute; left: 18px; right: 18px; top: 66px; font-weight: 600; font-size: 38px; line-height: 40px; }
.ph6 { position: absolute; inset: 0; overflow: hidden; background: linear-gradient(180deg, #D9B285 0%, #DDB488 100%); }
.ph6 img { position: absolute; display: block; }
.ph6 .ptint { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(30,20,40,.18) 0%, rgba(30,20,40,0) 22%); }
.ph6 .plk { position: absolute; left: 50%; top: 24px; width: 16px; height: 21px; margin-left: -8px; }
.ph6 .ptime { position: absolute; left: 0; right: 0; top: 46px; text-align: center; font-weight: 600; font-size: 62px; line-height: 1; color: #FFFFFF; text-shadow: 0 2px 4px rgba(30,15,30,.55), 0 4px 16px rgba(30,15,30,.55); }
/* the photo is the full lock-screen wallpaper (cover-fit: screen is 300 x 640, photo 0.56 wide-to-tall) */
.ph6 .pwall { position: absolute; inset: 0; width: 300px; height: 640px; object-fit: cover; object-position: 50% 50%; }
.phoff { position: absolute; inset: 0; background: linear-gradient(160deg, #15141B 0%, #0D0C12 55%, #121118 100%); }
"""
LOCK = ('<svg class="plk" viewBox="0 0 40 52"><rect x="4" y="22" width="32" height="26" rx="6" fill="#fff"/>'
        '<path d="M11 22 V15 A9 9 0 0 1 29 15 V22" stroke="#fff" stroke-width="5" fill="none"/></svg>')
CARDS = [("N", "#0E8C8C", "Neha", "Happy birthday Mummy!"), ("M", "#E2457A", "Mausi", "Janamdin mubarak ho didi"),
         ("P", "#F28C28", "Padosan", "Happy birthday bhabhi ji")]

def ui_box(d, inner, extra=""):
    w, h = d["ui"]
    return (f'<div class="phui" style="width:{w}px;height:{h}px;transform:{d["m"]}{extra}">' + inner +
            '<div class="phsheen"></div></div>')

def lock4(ids):
    cards = "".join(f'<div class="pcard4"{(" id=" + chr(34) + ids[i] + chr(34)) if ids else ""} style="top:{200 + i * 166}px">'
                    f'<div class="pav4" style="background:{c}">{a}</div><div class="pnm4">{n}</div><div class="pab4">abhi</div>'
                    f'<div class="ptx4">{t}</div></div>' for i, (a, c, n, t) in enumerate(CARDS))
    return f'<div class="ph4">{LOCK}<div class="ptime">12:10</div>{cards}</div>'

def lock6():
    return ('<div class="ph6"><img class="pwall" src="assets/new/w/s6-photo.png" alt="" /><div class="ptint"></div>'
            f'{LOCK}<div class="ptime">10:45</div></div>')

def ui2frame(d, x, y):
    """screen (ui) point -> frame px through the matrix3d of the screen quad"""
    m = [float(v) for v in re.search(r"matrix3d\(([^)]*)\)", d["m"]).group(1).split(",")]
    w = m[3] * x + m[7] * y + m[15]
    return [round((m[0] * x + m[4] * y + m[12]) / w, 1), round((m[1] * x + m[5] * y + m[13]) / w, 1)]

def block(html, start, end_marker):
    i = html.index(start); j = html.index(end_marker, i); return i, j

def set_cfg(html, kid, origin, key="origin"):
    m = re.search(r'"' + re.escape(kid) + r'":(\{[^{}]*\})', html)
    d = json.loads(m.group(1)); d[key] = origin
    return html[:m.start(1)] + json.dumps(d, separators=(",", ":")) + html[m.end(1):]

def add_css(html):
    i = html.index("</style>"); return html[:i] + CSS + html[i:]

def add_js(html, js):
    k = html.rindex("  tl.set({}, {}, DUR);"); return html[:k] + js + html[k:]

# ------------------------------------------------------------------------------------------------ s4
def s4(html):
    d = D["s4fs"]
    new = ('<div class="shot" id="s4-fs"><div class="kb" id="s4-fskb">\n'
           f'  <img class="panel" src="{d["plate"]}" alt="" />\n'
           f'  {ui_box(d, lock4(["s4-fc0", "s4-fc1", "s4-fc2"]))}\n'
           f'  <img class="panel" src="{d["front"]}" alt="" />\n'
           '</div></div>\n\n')
    i, j = block(html, '<div class="shot" id="s4-fs">', "<!-- 2.")
    html = html[:i] + new + html[j:]
    # shot 3 (s4i-ots redrawn WITHOUT a phone: shot 1 already shows it): no lock-screen UI, no screen quad, no front layer,
    # no box layer, no screen-off. Cut from the wrapper through the box layer, keep the panel and the cool wash.
    i = html.index('<div class="wol" data-wol="otskb.o1"') if 'data-wol="otskb.o1"' in html else html.index('<div class="phui"', html.index('id="s4-ots"'))
    j = html.index('</div><div id="s4-cool"', i)
    html = html[:i] + html[j:]
    html = re.sub(r'\n\s*<img class="panel" src="[^"]*s4i-ots-(front|box)\.png"[^>]*/>', "", html)
    html = re.sub(r'  set0\(P\("off"\)[^\n]*\n', "", html)
    html = set_cfg(html, "s4-fskb", d["origin"])
    # the posted lift (y -58 -> +34 old px) at the placement scale opened a 40 px black band at the bottom: damp it
    # push origin aimed at him at the window (right third, chest height), the lift damped so no band opens
    html = set_cfg(html, "s4-otskb", [0, 0.40], key="xy")
    html = set_cfg(html, "s4-otskb", [1480, 380])
    return html

# ------------------------------------------------------------------------------------------------ s6
def s6(html):
    d = D["s6"]
    one = ('<div class="shot" id="%s" style="opacity:0"><div class="kb" id="%s">\n'
           f'  <img class="panel" src="{d["plate4"]}" alt="" />\n'
           '  %s\n'
           f'  <img class="panel" src="{d["front4"]}" alt="" />\n'
           '</div></div>\n\n')
    fs = one % ("s6-fs", "s6-fskb", ui_box(d, lock6(), ";filter:brightness(.9)"))
    off = '<div class="phoff" id="s6-thoff" style="opacity:0"></div>'
    th = one % ("s6-th", "s6-thkb", ui_box(d, lock6() + off, ";filter:brightness(.9)"))
    # the posted screen-off still dims the whole shot at T.off (thdim); thglow stays as an inert element the timeline drives
    th = th.replace("</div></div>\n\n", '  <div id="s6-thglow" style="position:absolute;inset:0;opacity:0"></div>\n'
                    '  <div id="s6-thdim" style="position:absolute;inset:0;background:rgba(4,6,16,.62);opacity:0"></div>\n</div></div>\n\n')
    i, j = block(html, '<div class="shot" id="s6-fs"', "<!-- 4.")
    html = html[:i] + fs + html[j:]
    i, j = block(html, '<div class="shot" id="s6-th"', "<!-- 5.")
    html = html[:i] + th + html[j:]
    # ONE push on ONE plate: both shots are the same picture, one wrapper scale (sine.inOut) from 6.4 to 12.0. Origin chosen so the
    # screen centre C glides to the frame centre F as the scale reaches S_END: O = (S*C - F) / (S - 1)
    C = [sum(q[0] for q in d["corners4"]) / 4, sum(q[1] for q in d["corners4"]) / 4]
    fo = [max(0, round((S_END * C[0] - 960) / (S_END - 1), 1)), max(0, round((S_END * C[1] - 540) / (S_END - 1), 1))]  # clamped >= 0 so the plate edge never shows
    html = set_cfg(html, "s6-fskb", fo); html = set_cfg(html, "s6-thkb", fo)
    for pat in (r'  tl\.to\(P\("fskb"\)[^\n]*\n', r'  tl\.to\(P\("thkb"\)[^\n]*\n'):
        html = re.sub(pat, "", html)
    js = """  // PHONES: shots 4 and 5 are one plate (phone-s6): ONE push (sine.inOut) from the phone-screen shot's start to the dark cut
  tl.fromTo([P("fskb"), P("thkb")], { scale: %S0% }, { scale: %S1%, duration: T.dk - T.fs, ease: "sine.inOut" }, T.fs);
"""
    js = js.replace("%S0%", str(S_START)).replace("%S1%", str(S_END))
    return add_js(html, js)

# ------------------------------------------------------------------------------------------------ b-s7
def bs7(html):
    d = D["s7"]
    i, j = block(html, '<div class="shot" id="b-s7-b"', "<!-- c:")
    old = html[i:j]
    k = old.index('<div class="pst">'); e = old.index('<div class="ripple"'); e = old.index("</div>", e) + 6
    inner = old[k:e]
    # status bar stays at the top; the voice note sits low (a chat's newest message), the play button under his fingertip
    ps = inner.index('<div class="pav">')
    pst, body = inner[:ps], inner[ps:]
    tx, ty = d["tip_ui"]; off = round(ty - 668)
    def sq(m):  # squeeze the waveform so it ends before the button
        x = float(m.group(1)); return f'left:{54 + (x - 54) * 0.80:.1f}px;width:7.2px'
    body = re.sub(r"left:([0-9.]+)px;width:8\.8px", sq, body)
    bx = round(tx - 30 - 58)
    body = body.replace('<div class="pbtn" style="left:418px;top:610px">', f'<div class="pbtn" style="left:{bx}px;top:610px">')
    body = body.replace('<div class="ripple" id="b-s7-rip" style="left:406px;top:598px">', f'<div class="ripple" id="b-s7-rip" style="left:{bx - 32}px;top:578px">')
    w, h = d["ui"]
    ui = (f'<div class="phui pscr" style="width:{w}px;height:{h}px;transform:{d["m"]};filter:brightness(.92)">' + pst +
          f'<div style="position:absolute;left:0;top:{off}px;width:600px;height:1000px">' + body + '</div><div class="phsheen"></div></div>')
    cx = sum(p[0] for p in d["corners"]) / 4; cy = sum(p[1] for p in d["corners"]) / 4
    new = ('<div class="shot" id="b-s7-b" style="opacity:0"><div class="kb" id="b-s7-bkb">\n'
           f'  <img class="panel" src="{d["plate"]}" alt="" />\n  {ui}\n'
           f'  <img class="panel" src="{d["front"]}" alt="" />\n'
           f'  <div class="sglow" id="b-s7-bgl" style="opacity:.5;background:radial-gradient(ellipse 420px 300px at {cx:.0f}px {cy:.0f}px, rgba(160,190,255,.40) 0%, rgba(160,190,255,0) 100%)"></div>\n'
           '  <div class="cool" id="b-s7-bcool"></div>\n</div></div>\n')
    html = html[:i] + new + html[j:]
    return set_cfg(html, "b-s7-bkb", d["origin"])

FN = {"s4": s4, "s6": s6, "b-s7": bs7}
for sid in sys.argv[1:] or FN:
    p = os.path.join(COPY, "video/wide", sid + ".html"); html = open(p).read()
    if MARK in html: print(sid, "already patched"); continue
    html = FN[sid](html); html = add_css(html).replace("<template>", "<template>" + MARK, 1)
    open(p, "w").write(html); print(sid, "patched")
