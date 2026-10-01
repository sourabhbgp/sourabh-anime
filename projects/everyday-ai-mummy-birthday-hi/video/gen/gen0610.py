#!/usr/bin/env python3
"""Scenes 06 to 10 of the mummy-birthday reel: shared CSS + helpers (private to the 06-10 agent)."""
import json, os

OUT = "/Users/sourabh/Desktop/instagram-brand/projects/everyday-ai-mummy-birthday-hi/video/compositions"
SPECS = "/Users/sourabh/Desktop/instagram-brand/projects/everyday-ai-mummy-birthday-hi/video/specs"

LATIN = "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD"

CSS = """
        @font-face { font-family: "Baloo 2"; font-weight: 800; font-style: normal; font-display: block; src: url("assets/fonts/baloo2-latin-800.woff2") format("woff2"); unicode-range: %(LATIN)s; }
        @font-face { font-family: "Baloo 2"; font-weight: 600; font-style: normal; font-display: block; src: url("assets/fonts/baloo2-latin-600.woff2") format("woff2"); unicode-range: %(LATIN)s; }
        @font-face { font-family: "Gaegu"; font-weight: 700; font-style: normal; font-display: block; src: url("assets/fonts/gaegu-700.ttf") format("truetype"); }
        [id="%(SID)s-root"] { position: absolute; inset: 0; }
        .stage { position: absolute; inset: 0; overflow: hidden; background: #2A1810; font-family: "Baloo 2", sans-serif; font-weight: 800; }
        .shot, .sh, .kb { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
        .shot { overflow: hidden; }
        .kb img.panel { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; display: block; }
        .mouth { display: block; }
        .dd { position: absolute; overflow: visible; }
        .dd path { fill: none; stroke-linecap: round; stroke-linejoin: round; }
        .glow { position: absolute; border-radius: 50%%; mix-blend-mode: screen; }
        .shade { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(20,10,4,.30) 0%%, rgba(20,10,4,0) 15%%, rgba(20,10,4,0) 76%%, rgba(20,10,4,.30) 100%%); }
        .stk { position: absolute; transform-origin: 50%% 50%%; }
        .stk-in { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; border: 9px solid #2A1810; border-radius: 40px; box-shadow: 12px 14px 0 #2A1810; line-height: 1; white-space: nowrap; letter-spacing: -0.01em; font-family: "Baloo 2", sans-serif; font-weight: 800; }
        .stk-in span { display: block; padding-top: 8px; }
        /* crayon lettering (same font and colours as 05-sone's lock screen) */
        .crayon { position: absolute; font-family: "Gaegu", sans-serif; font-weight: 700; line-height: 0.95; white-space: nowrap; text-align: center; mix-blend-mode: multiply; transform-origin: 50%% 50%%; }
        .crayon .r { color: #D7263D; } .crayon .b { color: #2D6BD8; }
__CHIPCSS__"""

JS_HEAD = """
          const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
          const NS = "http://www.w3.org/2000/svg";
          const INK = "#2A1810";
          const DEF = {
            lines: { color: "#FFFFFF", out: INK, cw: 8, ow: 16, paths: ["M50 8 L50 36", "M14 30 L32 48", "M86 30 L68 48"] },
            excl: { color: "#FFC83D", out: INK, cw: 10, ow: 20, paths: ["M50 10 L50 62", "M50 84 L50 85"] },
            sparkle: { color: "#FFF3B0", out: INK, cw: 6, ow: 13, fill: true, paths: ["M50 6 C53 36 64 47 94 50 C64 53 53 64 50 94 C47 64 36 53 6 50 C36 47 47 36 50 6 Z"] },
            sweat: { color: "#8FD3FF", out: INK, cw: 7, ow: 14, fill: true, paths: ["M50 8 C44 26 22 48 22 66 C22 84 36 94 50 94 C64 94 78 84 78 66 C78 48 56 26 50 8 Z", "M38 64 C36 72 40 80 46 82"] },
            heart: { color: "#FF6B8A", out: INK, cw: 6, ow: 13, fill: true, paths: ["M50 88 C20 66 8 48 8 32 C8 18 20 10 32 10 C42 10 48 18 50 24 C52 18 58 10 68 10 C80 10 92 18 92 32 C92 48 80 66 50 88 Z"] }
          };
          function doodle(parent, name, kind, x, y, size, rot) {
            const d = DEF[kind];
            const svg = document.createElementNS(NS, "svg");
            svg.setAttribute("viewBox", "0 0 100 100");
            svg.setAttribute("class", "dd");
            svg.setAttribute("id", SID + "-" + name);
            svg.style.left = (x - size / 2) + "px"; svg.style.top = (y - size / 2) + "px";
            svg.style.width = size + "px"; svg.style.height = size + "px";
            gsap.set(svg, { rotation: rot, transformOrigin: "50% 50%", opacity: 0 });
            const segs = [];
            d.paths.forEach((pd, i) => {
              const o = document.createElementNS(NS, "path");
              o.setAttribute("d", pd); o.setAttribute("stroke", d.out); o.setAttribute("stroke-width", d.ow);
              const c = document.createElementNS(NS, "path");
              c.setAttribute("d", pd); c.setAttribute("stroke", d.color); c.setAttribute("stroke-width", d.cw);
              if (d.fill && i === 0) { c.style.fill = d.color; c.style.fillOpacity = "0"; }
              svg.appendChild(o); svg.appendChild(c);
              segs.push([o, c]);
            });
            parent.appendChild(svg);
            segs.forEach((pair) => pair.forEach((p) => { const L = p.getTotalLength() || 1; p.style.strokeDasharray = L; p.style.strokeDashoffset = L; p.__L = L; }));
            return { svg, segs, fill: d.fill ? segs[0][1] : null };
          }
          function draw(tl, dd, t, dur, stag) {
            tl.fromTo(dd.svg, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2)", immediateRender: false }, t);
            dd.segs.forEach((pair, i) => pair.forEach((p) => {
              tl.fromTo(p, { strokeDashoffset: p.__L }, { strokeDashoffset: 0, duration: dur, ease: "power2.out", immediateRender: false }, t + i * stag);
            }));
            if (dd.fill) tl.fromTo(dd.fill, { fillOpacity: 0 }, { fillOpacity: 1, duration: 0.12, ease: "none", immediateRender: false }, t + dur * 0.8);
          }
          function shake(tl, el, t, amp, step) {
            step = step || 0.04;
            const k = [[1, -0.6], [-0.9, 0.8], [0.7, -0.9], [-0.6, 0.5], [0.4, -0.3], [-0.2, 0.2], [0, 0]];
            k.forEach((v, i) => tl.to(el, { x: v[0] * amp, y: v[1] * amp, duration: step, ease: "none" }, t + i * step));
          }
          const tl = gsap.timeline({ paused: true });
          const set0 = (el, v) => { gsap.set(el, v); tl.set(el, v, 0); };
          const cutTo = (from, to, t) => { tl.set(from, { opacity: 0 }, t); tl.set(to, { opacity: 1 }, t); };
          /* BEGIN lipflap */
          function lipflap(tl, ids, states, t0) {  // ids: [m0,m1,m2,m3] element ids; t0: scene time the line starts
            const el = ids.map((i) => document.querySelector('[id="' + i + '"]'));
            el.forEach((e, k) => gsap.set(e, { opacity: k === 0 ? 1 : 0 }));
            let prev = 0;
            states.forEach((s, f) => {
              if (s === prev) return;
              el.forEach((e, k) => tl.set(e, { opacity: k === s ? 1 : 0 }, t0 + f / 30));
              prev = s;
            });
            // rest after, clamped to the scene (each beat's array runs about one frame past the spec duration)
            el.forEach((e, k) => tl.set(e, { opacity: k === 0 ? 1 : 0 }, Math.min(t0 + states.length / 30, DUR)));
          }
          /* END lipflap */
          const mids = (tag) => [0, 1, 2, 3].map((k) => SID + "-" + tag + "m" + k);
          const hooks = [];
          const hook = (fn) => hooks.push(fn);
__CHIPJS__
"""

_common = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gen", "common.py")).read()
_cc = _common[_common.index("        /* countdown chip: x 640..920"):_common.index("        /* chat: our own plain light UI")]
CSS = CSS.replace("__CHIPCSS__", _cc.replace("%", "%%"))
_cj = _common[_common.index("          /* BEGIN countdown"):_common.index("          /* END countdown */") + len("          /* END countdown */")]
JS_HEAD = JS_HEAD.replace("__CHIPJS__", _cj)
_ch = _common[_common.index('CHIP_HTML = """') + 15:]
_ch = _ch[:_ch.index('"""')].strip().replace("{S}", "%(SID)s")
CHIP_HTML = _ch
_UNUSED_CHIP_HTML = """<div class="cd-chip" id="%(SID)s-cd"><div class="cd-glow" id="%(SID)s-cdglow"></div><div class="cd-lbl">Birthday khatam</div><div class="cd-time"><span id="%(SID)s-cd0">5</span><span id="%(SID)s-cd1">9</span><span class="c">:</span><span id="%(SID)s-cd2">0</span><span id="%(SID)s-cd3">0</span></div></div>"""


def mouths(sid, tag, panel, left, top, size):
    out = []
    for k in range(4):
        out.append('<img class="mouth" id="%s-%sm%d" src="assets/img/mouths/%s/mouth%d.png" style="position:absolute; left:%.1fpx; top:%.1fpx; width:%.1fpx; height:%.1fpx; opacity:%d" alt="" />'
                   % (sid, tag, k, panel, k, left, top, size, size, 1 if k == 0 else 0))
    return "".join(out)


def crayon(sid, name, lines, style):
    """lines: list of (text, font_px). Alternating red/blue letters."""
    html = []
    i = 0
    for text, px in lines:
        spans = []
        for ch in text:
            if ch == " ":
                spans.append(" ")
                continue
            spans.append('<span class="%s">%s</span>' % ("r" if i % 2 == 0 else "b", ch))
            i += 1
        html.append('<div style="font-size:%dpx">%s</div>' % (px, "".join(spans)))
    return '<div class="crayon" id="%s-%s" style="%s">%s</div>' % (sid, name, style, "".join(html))


def page(sid, dur, body, script):
    return """<!doctype html>
<html>
  <head>
    <meta charset="UTF-8" />
  </head>
  <body>
    <template>
      <style>%s      </style>

      <div id="%s-root" data-composition-id="%s" data-width="1080" data-height="1920">
        <div class="stage">
%s
        </div>
      </div>

      <script>
        window.__timelines = window.__timelines || {};
        (function () {
          const SID = "%s", DUR = %s, BS = %s;  // BS = beat start in reel time
%s
%s
          const pr = { t: 0 };
          const render = (t) => hooks.forEach((h) => h(t));
          tl.to(pr, { t: DUR - 0.005, duration: DUR - 0.005, ease: "none", onUpdate: () => render(pr.t) }, 0);
          render(0);
          if (tl.duration() > DUR) console.warn(SID + " timeline too long", tl.duration());
          window.__timelines[SID] = tl;
        })();
      </script>
    </template>
  </body>
</html>
""" % (CSS % {"SID": sid, "LATIN": LATIN}, sid, sid, body, sid, dur, BEAT[sid], JS_HEAD, script)


def spec(sid):
    return json.load(open(os.path.join(SPECS, sid + ".json")))["duration"]


STATES = {
    "06-birthday": [0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 3, 3, 1, 1, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 3, 3, 1, 1, 3, 3, 3, 3, 2, 2, 2, 2, 1, 1, 3, 3, 1, 1, 3, 3, 3, 3, 1, 1, 3, 3, 3, 3, 1, 1, 3, 3, 2, 2, 0, 0, 0, 0, 0, 0, 0],
    "07-soan": [0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 2, 2, 3, 3, 1, 1, 2, 2, 3, 3, 3, 3, 0, 0, 0, 0, 2, 2, 2, 2, 1, 1, 1, 1, 0, 0, 3, 3, 3, 3, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 0, 0, 0, 0, 0, 0],
    "08-teen-ghar": [0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 3, 3, 2, 2, 0, 0, 0, 0, 0, 0, 3, 3, 2, 2, 3, 3, 3, 3, 1, 1, 1, 1, 1, 1, 3, 3, 3, 3, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 0, 0, 3, 3, 3, 3, 2, 2, 2, 2, 1, 1, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    "09-class2": [0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 0, 0, 2, 2, 2, 2, 2, 2, 3, 3, 0, 0, 2, 2, 3, 3, 1, 1, 2, 2, 1, 1, 2, 2, 3, 3, 1, 1, 2, 2, 3, 3, 2, 2, 3, 3, 0, 0, 2, 2, 3, 3, 1, 1, 1, 1, 1, 1, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    "10-phir-se": [0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 3, 3, 1, 1, 0, 0, 0, 0, 0, 0, 3, 3, 2, 2, 1, 1, 3, 3, 2, 2, 2, 2, 2, 2, 1, 1, 1, 1, 3, 3, 3, 3, 1, 1, 3, 3, 3, 3, 1, 1, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 1, 1, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0],
}

BEAT = {"06-birthday": 19.734, "07-soan": 22.463, "08-teen-ghar": 24.531, "09-class2": 27.61, "10-phir-se": 30.042}

# Seam constants shared between files (scene boundary states)
P11_END = 1.14            # p11 scale at the end of 06 = start of 07
SAREE_END = 1.02          # "Isliye nayi saree!" drift scale at the end of 06
P14_A, P14_B = 1.02, 1.10 # p14 push over reel 27.10 to 27.86
P14_SEAM = P14_A + (P14_B - P14_A) * (27.61 - 27.28) / (27.86 - 27.28)

def sfx(sid, cues):
    with open(os.path.join(OUT, sid + ".sfx.json"), "w") as f:
        f.write("[\n" + ",\n".join(" " + json.dumps(c) for c in cues) + "\n]\n")


def stk(sid, name, left, top, w, h, bg, color, px, text, extra=""):
    return ('<div class="stk" id="%s-%s" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;opacity:0%s"><div class="stk-in" style="background:%s;color:%s;font-size:%dpx"><span>%s</span></div></div>'
            % (sid, name, left, top, w, h, extra, bg, color, px, text))


def saree(sid):
    return stk(sid, "saree", 110, 1140, 790, 130, "#FFFFFF", "#E0218A", 76, "Isliye nayi saree!")


def write(sid, body, script, cues):
    dur = spec(sid)
    html = page(sid, dur, body, script)
    open(os.path.join(OUT, sid + ".html"), "w").write(html)
    sfx(sid, cues)


# ------------------------------------------------------------------ 06-birthday
def s06():
    sid = "06-birthday"
    st = STATES[sid]
    cut = 46  # frame of the p10 -> p11 cut (reel 21.267)
    body = f"""<div class="shot" id="{sid}-a"><div class="sh" id="{sid}-ash"><div class="kb" id="{sid}-akb"><img class="panel" src="assets/img/p10.png" alt="" />{mouths(sid, "a", "p10", 386.2, 374.2, 352.5)}<div class="glow" id="{sid}-pg" style="left:225px;top:610px;width:300px;height:300px;background:radial-gradient(closest-side, rgba(190,225,255,.75), rgba(150,200,255,0))"></div></div></div></div>
<div class="shot" id="{sid}-b" style="opacity:0"><div class="sh" id="{sid}-bsh"><div class="kb" id="{sid}-bkb"><img class="panel" src="assets/img/p11.png" alt="" />{mouths(sid, "b", "p11", 592.5, 291.8, 315.0)}<div class="glow" id="{sid}-dg" style="left:300px;top:960px;width:390px;height:170px;background:radial-gradient(closest-side, rgba(255,200,110,.85), rgba(255,170,80,0))"></div></div></div></div>
<div class="shade"></div>
<div class="nt" id="{sid}-nt" style="position:absolute;left:66px;top:240px;width:556px;height:214px;opacity:0;background:#FFFFFF;border-radius:34px;box-shadow:0 16px 34px rgba(0,0,0,.40);font-family:'Baloo 2',sans-serif">
  <div style="position:absolute;left:22px;top:24px;width:92px;height:92px;border-radius:50%;background:#B9C0CB;color:#FFFFFF;font-weight:800;font-size:52px;line-height:92px;text-align:center"><span style="display:block;padding-top:6px">M</span></div>
  <div style="position:absolute;left:136px;top:20px;font-weight:800;font-size:44px;line-height:1.2;color:#1C1F24">Mausi</div>
  <div style="position:absolute;right:26px;top:28px;font-weight:600;font-size:30px;line-height:1.2;color:#8A9099">11:00 PM</div>
  <div style="position:absolute;left:136px;top:76px;width:410px;font-weight:600;font-size:44px;line-height:1.18;color:#2E333B;white-space:normal">Mummy ko birthday wish kiya?</div>
</div>
{saree(sid)}
{CHIP_HTML % {"SID": sid}}"""
    script = f"""
          const A = P("a"), B = P("b"), akb = P("akb"), bkb = P("bkb");
          const T1 = {cut}/30;
          set0(A, {{ opacity: 1 }}); set0(B, {{ opacity: 0 }});
          cutTo(A, B, T1);
          const ST = {json.dumps(st)};
          lipflap(tl, mids("a"), ST.slice(0, {cut}), 0);
          lipflap(tl, mids("b"), ST.slice({cut}), T1);
          // ---- S10: the notification lands, the gasp, a shake, push toward his face
          gsap.set(akb, {{ transformOrigin: "565px 520px" }});
          set0(akb, {{ scale: 1.03 }});
          tl.to(akb, {{ scale: 1.12, duration: T1 - 0.15, ease: "sine.inOut" }}, 0.15);
          shake(tl, P("ash"), 0.15, 10);
          const pg = P("pg");
          set0(pg, {{ opacity: 0.35 }});
          tl.to(pg, {{ opacity: 1, duration: 0.12, ease: "power2.out" }}, 0.12);
          [0.6, 0.9, 0.55, 0.85, 0.6].forEach((o, i) => tl.to(pg, {{ opacity: o, duration: 0.18, ease: "sine.inOut" }}, 0.4 + i * 0.22));
          const nt = P("nt");
          set0(nt, {{ y: -270, opacity: 0, scale: 0.96 }});
          tl.to(nt, {{ y: 0, opacity: 1, scale: 1, duration: 0.36, ease: "expo.out" }}, 0.08);
          tl.to(nt, {{ y: 10, duration: 1.5, ease: "sine.inOut" }}, 0.44);
          tl.to(nt, {{ y: -260, opacity: 0, duration: 0.18, ease: "power2.in" }}, 2.0);
          const ex = doodle(akb, "ex", "excl", 268, 540, 120, -12);
          draw(tl, ex, 0.18, 0.12, 0.05);
          tl.to(ex.svg, {{ rotation: -4, scale: 1.12, duration: 0.5, ease: "sine.inOut" }}, 0.4);
          const ln = doodle(akb, "ln", "lines", 820, 470, 150, 40);
          draw(tl, ln, 0.2, 0.12, 0.03);
          tl.to(ln.svg, {{ scale: 1.15, duration: 0.4, ease: "sine.inOut" }}, 0.45);
          // ---- S11: reverse angle, guilty Beta, her door glowing; push toward his face
          gsap.set(bkb, {{ transformOrigin: "700px 150px" }});
          tl.fromTo(bkb, {{ scale: 1.04 }}, {{ scale: {P11_END}, duration: DUR - T1, ease: "none", immediateRender: false }}, T1);
          const dg = P("dg");
          set0(dg, {{ opacity: 0.4 }});
          tl.to(dg, {{ opacity: 0.9, duration: 0.4, ease: "sine.inOut" }}, T1 + 0.05);
          tl.to(dg, {{ opacity: 0.55, duration: 0.4, ease: "sine.inOut" }}, T1 + 0.45);
          tl.to(dg, {{ opacity: 0.8, duration: 0.3, ease: "sine.inOut" }}, T1 + 0.85);
          const sw = doodle(bkb, "sw", "sweat", 590, 420, 80, -10);
          draw(tl, sw, T1 + 0.1, 0.14, 0.05);
          tl.to(sw.svg, {{ y: 34, duration: 0.85, ease: "sine.in" }}, T1 + 0.3);
          // "Isliye nayi saree!" lands on "hai" (reel 21.95); still on screen at the cut (exits in 07)
          const sr = P("saree");
          set0(sr, {{ opacity: 0, scale: 0.4, rotation: -10 }});
          tl.to(sr, {{ opacity: 1, scale: 1, rotation: -3, duration: 0.2, ease: "back.out(1.6)" }}, 21.95 - {BEAT[sid]});
          tl.to(sr, {{ scale: {SAREE_END}, duration: DUR - (21.95 - {BEAT[sid]} + 0.2), ease: "none" }}, 21.95 - {BEAT[sid]} + 0.2);
          // countdown chip slams in at reel 22.30, 6 px frame shake
          const TC = 22.30 - {BEAT[sid]};
          const chip = P("cd");
          // the chip is on screen from reel 0; here it turns urgent: one bright pulse as he realises
          const cg = P("cdglow");
          tl.to(chip, {{ scale: 1.14, rotation: -4, duration: 0.06, ease: "power2.out" }}, TC);
          tl.to(chip, {{ scale: 1, rotation: 0, duration: 0.1, ease: "back.out(2)" }}, TC + 0.06);
          tl.to(cg, {{ opacity: 1, duration: 0.05, ease: "none" }}, TC);
          tl.to(cg, {{ opacity: 0, duration: 0.11, ease: "power1.out" }}, TC + 0.05);
          shake(tl, P("bsh"), TC, 6, 0.022);
"""
    B = BEAT[sid]
    cues = [
        {"t": 0.15, "name": "impact-bass-1", "gain": 0.35},
        {"t": 0.17, "name": "notification", "gain": 0.45},
        {"t": round(21.95 - B, 3), "name": "pop", "gain": 0.35},
        {"t": round(22.05 - B, 3), "name": "shutter-rattle", "gain": 0.25},
        {"t": round(22.30 - B, 3), "name": "stamp-thud", "gain": 0.45},
        {"t": round(22.30 - B, 3), "name": "clock-tick-fast", "gain": 0.4},
    ]
    write(sid, body, script, cues)


# ------------------------------------------------------------------ 07-soan
def s07():
    sid = "07-soan"
    st = STATES[sid]
    B = BEAT[sid]
    streaks = "".join(f'<div class="streak" id="{sid}-sk{i}" style="position:absolute;left:0;top:{y}px;width:{w}px;height:{h}px;border-radius:{h}px;background:rgba(255,255,255,.85);opacity:0"></div>'
                      for i, (y, w, h) in enumerate([(520, 520, 10), (760, 380, 7), (980, 600, 12), (1180, 420, 8), (640, 300, 6)]))
    body = f"""<div class="shot" id="{sid}-a"><div class="sh" id="{sid}-ash"><div class="kb" id="{sid}-akb"><img class="panel" src="assets/img/p11.png" alt="" /></div></div></div>
<div class="shot" id="{sid}-b"><div class="sh" id="{sid}-bsh"><div class="kb" id="{sid}-bkb"><img class="panel" src="assets/img/p12.png" alt="" />{mouths(sid, "b", "p12", 340.9, 413.3, 353.2)}<div class="glow" id="{sid}-bg" style="left:600px;top:380px;width:470px;height:400px;background:radial-gradient(closest-side, rgba(255,230,140,.8), rgba(255,210,100,0))"></div></div></div></div>
<div class="shade"></div>
{streaks}
{stk(sid, "kz", 66, 262, 556, 118, "#F2B33D", "#2A1810", 58, "Mummy ka khazana")}
{saree(sid)}
{CHIP_HTML % {"SID": sid}}"""
    script = f"""
          const A = P("a"), Bs = P("b"), akb = P("akb"), bkb = P("bkb");
          lipflap(tl, mids("b"), {json.dumps(st)}, 0);
          // ---- whip pan: p11 (held at 06's end scale) flies left, p12 arrives from the right
          gsap.set(akb, {{ transformOrigin: "700px 150px" }});
          set0(akb, {{ scale: {P11_END} }});
          set0(A, {{ x: 0 }}); set0(Bs, {{ x: 1080 }});
          const W0 = 0.04, WD = 0.17;
          tl.to(A, {{ x: -1080, duration: WD, ease: "power2.inOut" }}, W0);
          tl.to(Bs, {{ x: 0, duration: WD, ease: "power2.inOut" }}, W0);
          [0, 1, 2, 3, 4].forEach((i) => {{
            const s = P("sk" + i);
            set0(s, {{ x: 1150 + i * 40, opacity: 0 }});
            tl.to(s, {{ opacity: 0.9, duration: 0.04, ease: "none" }}, W0 + i * 0.012);
            tl.to(s, {{ x: -700, duration: 0.2, ease: "power1.in" }}, W0 + i * 0.012);
            tl.to(s, {{ opacity: 0, duration: 0.06, ease: "none" }}, W0 + 0.15 + i * 0.012);
          }});
          // "Isliye nayi saree!" carried over from 06, exits by reel 22.75
          const sr = P("saree");
          set0(sr, {{ opacity: 1, scale: {SAREE_END}, rotation: -3 }});
          tl.to(sr, {{ opacity: 0, scale: 0.6, duration: 0.09, ease: "power2.in" }}, 22.75 - {B} - 0.09);
          // ---- S12: trophy pose, push toward his face, bob + glow before "papdi"
          gsap.set(bkb, {{ transformOrigin: "517px 540px" }});
          set0(bkb, {{ scale: 1.03 }});
          tl.to(bkb, {{ scale: 1.10, duration: DUR - (W0 + WD), ease: "none" }}, W0 + WD);
          const kz = P("kz");
          set0(kz, {{ opacity: 0, scale: 0.5, rotation: -9, y: -20 }});
          tl.to(kz, {{ opacity: 1, scale: 1, rotation: -3, y: 0, duration: 0.24, ease: "back.out(1.7)" }}, 0.15);
          tl.to(kz, {{ scale: 1.03, rotation: -2, y: 6, duration: DUR - 0.39, ease: "sine.inOut" }}, 0.39);
          const TB = 23.55 - {B};
          tl.to(P("bsh"), {{ y: -12, duration: 0.12, ease: "power2.out" }}, TB);
          tl.to(P("bsh"), {{ y: 0, duration: 0.3, ease: "back.out(2)" }}, TB + 0.12);
          const bg = P("bg");
          set0(bg, {{ opacity: 0 }});
          tl.to(bg, {{ opacity: 0.85, duration: 0.15, ease: "power2.out" }}, TB);
          tl.to(bg, {{ opacity: 0.35, duration: 0.6, ease: "sine.inOut" }}, TB + 0.3);
          const s1 = doodle(bkb, "s1", "sparkle", 640, 470, 76, 0);
          const s2 = doodle(bkb, "s2", "sparkle", 930, 760, 92, 15);
          const s3 = doodle(bkb, "s3", "sparkle", 690, 750, 56, 0);
          [s1, s2, s3].forEach((s, i) => {{
            draw(tl, s, TB + 0.02 + i * 0.07, 0.12, 0);
            tl.to(s.svg, {{ rotation: 60 + i * 10, scale: 1.2, duration: 0.55, ease: "sine.inOut" }}, TB + 0.25 + i * 0.07);
          }});
"""
    cues = [
        {"t": 0.03, "name": "whoosh-short", "gain": 0.45},
        {"t": 0.12, "name": "drawer-open", "gain": 0.4},
        {"t": 0.16, "name": "pop", "gain": 0.3},
        {"t": round(23.55 - B, 3), "name": "sparkle", "gain": 0.25},
        {"t": round(23.60 - B, 3), "name": "tada-sting", "gain": 0.5},
    ]
    write(sid, body, script, cues)


# ------------------------------------------------------------------ 08-teen-ghar
TAGS = [("Padosan ki taraf se", 25.08, 26.10, -2), ("Chachi ki taraf se", 25.42, 26.26, 1.5), ("Bua ki taraf se", 25.76, 26.42, -1.5)]
T_INSERT = 27.28  # cut to the drawer insert (later than the storyboard 27.10 so the tags read longer)


def s08():
    sid = "08-teen-ghar"
    st = STATES[sid]
    B = BEAT[sid]
    tags = ""
    for i, (txt, _, _, _) in enumerate(TAGS):
        top = 936 + i * 114
        tags += (f'<div class="tag" id="{sid}-tg{i}" style="position:absolute;left:110px;top:{top}px;width:820px;height:96px;opacity:0;transform-origin:30px 48px">'
                 f'<div style="position:absolute;inset:0;background:#E3BC84;border:7px solid #2A1810;border-radius:14px 24px 24px 14px;box-shadow:9px 10px 0 #2A1810"></div>'
                 f'<div style="position:absolute;left:24px;top:31px;width:34px;height:34px;border-radius:50%;background:#2A1810"></div>'
                 f'<div style="position:absolute;left:84px;top:0;height:96px;font-size:62px;line-height:96px;color:#2A1810;font-weight:800;white-space:nowrap"><span style="display:block;padding-top:5px">{txt}</span></div>'
                 f'<div id="{sid}-tx{i}" style="position:absolute;left:66px;top:42px;width:{50 + len(txt) * 30}px;height:13px;border-radius:7px;background:#E53935;transform-origin:0 50%"></div>'
                 f'</div>')
    body = f"""<div class="shot" id="{sid}-a"><div class="sh" id="{sid}-ash"><div class="kb" id="{sid}-akb"><img class="panel" src="assets/img/p13.png" alt="" />{mouths(sid, "a", "p13", 360.0, 462.8, 360.0)}</div></div></div>
<div class="shot" id="{sid}-b" style="opacity:0"><div class="sh" id="{sid}-bsh"><div class="kb" id="{sid}-bkb"><img class="panel" src="assets/img/p14.png" alt="" /><div class="glow" id="{sid}-cg" style="left:260px;top:380px;width:640px;height:700px;background:radial-gradient(closest-side, rgba(255,214,150,.55), rgba(255,200,120,0))"></div>{crayon(sid, "lt", [("Happy Birthday", 44), ("Mummy", 58)], "left:480px; top:458px; width:300px; transform:rotate(-9deg)")}</div></div></div>
<div class="shade"></div>
{tags}
{CHIP_HTML % {"SID": sid}}"""
    tag_js = ""
    for i, (_, tr, ts, rot) in enumerate(TAGS):
        t = round(tr - B, 3); tx = round(ts - B, 3)
        tag_js += f"""
          {{ const g = P("tg{i}"), x = P("tx{i}");
            set0(g, {{ opacity: 0, scale: 0.3, rotation: -14 }}); set0(x, {{ scaleX: 0 }});
            tl.to(g, {{ opacity: 1, scale: 1, rotation: {rot}, duration: 0.18, ease: "back.out(2)" }}, {t});
            tl.to(x, {{ scaleX: 1, duration: 0.14, ease: "power2.out" }}, {tx});
            tl.to(g, {{ scale: 1.06, duration: 0.07, ease: "power2.out", yoyo: true, repeat: 1 }}, {tx});
            tl.to(g, {{ rotation: {rot} + 2.5, y: 10, duration: 0.3, ease: "power2.out" }}, TS + {i} * 0.04);
            tl.set(g, {{ opacity: 0 }}, TI); }}"""
    script = f"""
          const A = P("a"), Bs = P("b"), akb = P("akb"), bkb = P("bkb");
          const TI = {T_INSERT} - {B};   // cut to the drawer insert
          set0(A, {{ opacity: 1 }}); set0(Bs, {{ opacity: 0 }});
          cutTo(A, Bs, TI);
          lipflap(tl, mids("a"), {json.dumps(st)}, 0);
          // ---- S13: deadpan, slow push; the tags pop on the count and get struck out
          gsap.set(akb, {{ transformOrigin: "540px 600px" }});
          set0(akb, {{ scale: 1.0 }});
          tl.to(akb, {{ scale: 1.06, duration: TI, ease: "none" }}, 0);
          const TS = 26.70 - {B};   // he lowers the box: the joke deflates
          tl.to(P("ash"), {{ y: 10, duration: 0.25, ease: "power2.out" }}, TS);
{tag_js}
          // ---- S14: the crayon card in the drawer, push onto it (continues into 09)
          gsap.set(bkb, {{ transformOrigin: "570px 700px" }});
          tl.fromTo(bkb, {{ scale: {P14_A} }}, {{ scale: {P14_SEAM:.5f}, duration: DUR - TI, ease: "none", immediateRender: false }}, TI);
          const cg = P("cg");
          set0(cg, {{ opacity: 0 }});
          tl.to(cg, {{ opacity: 0.6, duration: DUR - TI, ease: "sine.out" }}, TI);
          const sp = doodle(bkb, "sp", "sparkle", 300, 478, 80, 0);
          const TSP = 27.42 - {B};
          draw(tl, sp, TSP, 0.12, 0);
          tl.to(sp.svg, {{ rotation: 30, duration: DUR - TSP - 0.2, ease: "sine.inOut" }}, TSP + 0.2);
"""
    cues = [{"t": round(tr - B, 3), "name": "pop-soft", "gain": 0.5} for (_, tr, _, _) in TAGS]
    cues += [{"t": round(ts - B, 3), "name": "marker-squeak", "gain": 0.25} for (_, _, ts, _) in TAGS]
    cues += [
        {"t": round(26.75 - B, 3), "name": "deflate", "gain": 0.45},
        {"t": round(27.30 - B, 3), "name": "paper-rustle", "gain": 0.4},
        {"t": round(27.42 - B, 3), "name": "sparkle", "gain": 0.2},
    ]
    cues.sort(key=lambda c: c["t"])
    write(sid, body, script, cues)


# ------------------------------------------------------------------ 09-class2
def s09():
    sid = "09-class2"
    st = STATES[sid]
    B = BEAT[sid]
    T08 = spec("08-teen-ghar")
    TSP08 = 27.30 - BEAT["08-teen-ghar"]
    body = f"""<div class="shot" id="{sid}-a"><div class="sh" id="{sid}-ash"><div class="kb" id="{sid}-akb"><img class="panel" src="assets/img/p14.png" alt="" /><div class="glow" id="{sid}-cg" style="left:260px;top:380px;width:640px;height:700px;background:radial-gradient(closest-side, rgba(255,214,150,.55), rgba(255,200,120,0))"></div>{crayon(sid, "lta", [("Happy Birthday", 44), ("Mummy", 58)], "left:480px; top:458px; width:300px; transform:rotate(-9deg)")}</div></div></div>
<div class="shot" id="{sid}-b" style="opacity:0"><div class="sh" id="{sid}-bsh"><div class="kb" id="{sid}-bkb"><img class="panel" src="assets/img/p15.png" alt="" />{mouths(sid, "b", "p15", 393.8, 295.5, 375.0)}<div class="glow" id="{sid}-wg" style="left:250px;top:560px;width:660px;height:640px;background:radial-gradient(closest-side, rgba(255,210,140,.5), rgba(255,190,110,0))"></div>{crayon(sid, "ltb", [("Happy Birthday Mummy", 31)], "left:474px; top:726px; width:310px; transform:rotate(-4deg)")}</div></div></div>
<div class="shade"></div>
<div id="{sid}-pol" style="position:absolute;left:90px;top:260px;width:270px;height:240px;opacity:0;background:#FBF8F1;border-radius:6px;box-shadow:8px 12px 0 rgba(42,24,16,.55);transform-origin:50% 50%">
  <div style="position:absolute;left:14px;top:14px;width:242px;height:172px;overflow:hidden;border-radius:2px;background:#ccc"><img src="assets/img/p09.png" alt="" style="position:absolute;left:0;top:0;width:242px;height:172px;object-fit:cover;object-position:50% 50%;opacity:.92" /><div style="position:absolute;inset:0;background:rgba(255,236,200,.18)"></div></div>
  <div style="position:absolute;left:90px;top:-14px;width:96px;height:30px;background:rgba(236,222,180,.85);transform:rotate(4deg)"></div>
</div>
{CHIP_HTML % {"SID": sid}}"""
    script = f"""
          const A = P("a"), Bs = P("b"), akb = P("akb"), bkb = P("bkb");
          const TC = 27.86 - {B};   // cut to p15 on "Ye toh"
          set0(A, {{ opacity: 1 }}); set0(Bs, {{ opacity: 0 }});
          cutTo(A, Bs, TC);
          const ST = {json.dumps(st)};
          lipflap(tl, mids("b"), ST.slice(8), 8 / 30);
          // ---- S14 tail: same scale, glow and sparkle as the end of 08, push finishes at 1.10
          gsap.set(akb, {{ transformOrigin: "570px 700px" }});
          set0(akb, {{ scale: {P14_SEAM:.5f} }});
          tl.to(akb, {{ scale: {P14_B}, duration: TC, ease: "none" }}, 0);
          set0(P("cg"), {{ opacity: 0.6 }});
          const sp = doodle(akb, "sp", "sparkle", 300, 478, 80, 30);
          gsap.set(sp.svg, {{ opacity: 1 }}); sp.segs.forEach((pr) => pr.forEach((p) => {{ p.style.strokeDashoffset = 0; }})); sp.fill.style.fillOpacity = "1";
          tl.to(sp.svg, {{ rotation: 45, scale: 0.4, opacity: 0, duration: TC, ease: "power1.in" }}, 0);
          // ---- S15: the soft beat. Very slow push, warm glow breathing, the polaroid callback
          gsap.set(bkb, {{ transformOrigin: "580px 640px" }});
          set0(bkb, {{ scale: 1.0 }});
          tl.to(bkb, {{ scale: 1.06, duration: DUR - TC, ease: "sine.inOut" }}, TC);
          const wg = P("wg");
          set0(wg, {{ opacity: 0.2 }});
          tl.to(wg, {{ opacity: 0.6, duration: 0.9, ease: "sine.inOut" }}, TC + 0.1);
          tl.to(wg, {{ opacity: 0.35, duration: 0.8, ease: "sine.inOut" }}, TC + 1.0);
          tl.to(wg, {{ opacity: 0.55, duration: DUR - TC - 1.8, ease: "sine.inOut" }}, TC + 1.8);
          const pol = P("pol");
          set0(pol, {{ opacity: 0, x: -50, y: -40, rotation: -16, scale: 0.9 }});
          const TP = 28.46 - {B};
          tl.to(pol, {{ opacity: 1, x: 0, y: 0, rotation: -6, scale: 1, duration: 0.5, ease: "power3.out" }}, TP - 0.4);
          tl.to(pol, {{ rotation: -4, y: 10, scale: 1.02, duration: DUR - TP - 0.1, ease: "sine.inOut" }}, TP + 0.1);
          // two small hearts rise off the card just before "card"
          const h1 = doodle(bkb, "h1", "heart", 450, 650, 64, -12);
          const h2 = doodle(bkb, "h2", "heart", 740, 610, 50, 10);
          const TH = 29.35 - {B} - 0.2;
          draw(tl, h1, TH, 0.18, 0);
          draw(tl, h2, TH + 0.12, 0.18, 0);
          tl.to(h1.svg, {{ y: -60, rotation: -4, duration: DUR - TH - 0.2, ease: "sine.out" }}, TH + 0.2);
          tl.to(h2.svg, {{ y: -50, rotation: 16, duration: DUR - TH - 0.32, ease: "sine.out" }}, TH + 0.32);
"""
    cues = [
        {"t": round(28.46 - B - 0.4, 3), "name": "swish-soft", "gain": 0.2},
        {"t": round(28.50 - B, 3), "name": "soft-chime", "gain": 0.35},
    ]
    write(sid, body, script, cues)


# ------------------------------------------------------------------ 10-phir-se
def s10():
    sid = "10-phir-se"
    st = STATES[sid]
    B = BEAT[sid]
    body = f"""<div class="shot" id="{sid}-a"><div class="sh" id="{sid}-ash"><div class="kb" id="{sid}-akb"><img class="panel" src="assets/img/p16.png" alt="" />{mouths(sid, "a", "p16", 405.0, 283.9, 345.0)}<div class="glow" id="{sid}-rg" style="left:380px;top:760px;width:480px;height:420px;background:radial-gradient(closest-side, rgba(255,220,150,.65), rgba(255,200,120,0))"></div></div></div></div>
<div class="shade"></div>
{stk(sid, "ms", 70, 262, 490, 118, "#FFFFFF", "#2A1810", 64, "Mission: card")}
{CHIP_HTML % {"SID": sid}}"""
    script = f"""
          const akb = P("akb"), ash = P("ash");
          lipflap(tl, mids("a"), {json.dumps(st)}, 0);
          // ---- S16: he is up and going: a quick settle-in, then push 1.00 to 1.08
          gsap.set(akb, {{ transformOrigin: "577px 430px" }});
          set0(akb, {{ scale: 1.06 }});
          set0(ash, {{ y: 24 }});
          tl.to(akb, {{ scale: 1.0, duration: 0.3, ease: "expo.out" }}, 0);
          tl.to(ash, {{ y: 0, duration: 0.3, ease: "expo.out" }}, 0);
          tl.to(akb, {{ scale: 1.08, duration: DUR - 0.3, ease: "none" }}, 0.3);
          const rg = P("rg");
          set0(rg, {{ opacity: 0 }});
          tl.to(rg, {{ opacity: 0.7, duration: 0.3, ease: "power2.out" }}, 0.25);
          tl.to(rg, {{ opacity: 0.3, duration: 1.2, ease: "sine.inOut" }}, 0.6);
          const s1 = doodle(akb, "s1", "sparkle", 790, 800, 80, 0);
          const s2 = doodle(akb, "s2", "sparkle", 320, 900, 60, 20);
          draw(tl, s1, 0.28, 0.12, 0);
          draw(tl, s2, 0.4, 0.12, 0);
          tl.to(s1.svg, {{ rotation: 90, scale: 0.7, duration: 1.4, ease: "sine.inOut" }}, 0.5);
          tl.to(s2.svg, {{ rotation: -60, scale: 0.6, opacity: 0, duration: 1.2, ease: "sine.in" }}, 0.6);
          // "Mission: card" lands before "card" (reel 31.95)
          const ms = P("ms");
          const TM = 31.85 - {B};
          set0(ms, {{ opacity: 0, scale: 0.4, rotation: -10 }});
          tl.to(ms, {{ opacity: 1, scale: 1, rotation: -3, duration: 0.2, ease: "back.out(1.7)" }}, TM - 0.12);
          tl.to(ms, {{ scale: 1.04, rotation: -2, y: 6, duration: DUR - TM - 0.1, ease: "sine.inOut" }}, TM + 0.08);
          // the resolve nod on "banaunga"
          const TN = 32.80 - {B};
          tl.to(ash, {{ y: 12, duration: 0.1, ease: "power2.out" }}, TN);
          tl.to(ash, {{ y: 0, duration: 0.3, ease: "back.out(2)" }}, TN + 0.1);
          tl.to(rg, {{ opacity: 0.8, duration: 0.12, ease: "power2.out" }}, TN);
          tl.to(rg, {{ opacity: 0.45, duration: 0.5, ease: "sine.inOut" }}, TN + 0.15);
          const s3 = doodle(akb, "s3", "sparkle", 300, 760, 70, 0);
          const s4 = doodle(akb, "s4", "sparkle", 840, 1060, 56, 15);
          draw(tl, s3, TN + 0.02, 0.12, 0);
          draw(tl, s4, TN + 0.08, 0.12, 0);
          tl.to(s3.svg, {{ rotation: 45, duration: DUR - TN - 0.25, ease: "sine.inOut" }}, TN + 0.22);
          tl.to(s4.svg, {{ rotation: -45, duration: DUR - TN - 0.3, ease: "sine.inOut" }}, TN + 0.28);
"""
    cues = [
        {"t": round(30.15 - B, 3), "name": "whoosh-short", "gain": 0.35},
        {"t": 0.3, "name": "sparkle", "gain": 0.18},
        {"t": round(31.85 - B - 0.12, 3), "name": "pop", "gain": 0.4},
        {"t": round(32.80 - B, 3), "name": "sparkle", "gain": 0.22},
    ]
    write(sid, body, script, cues)


if __name__ == "__main__":
    for f in (s06, s07, s08, s09, s10):
        f()
    print("P14_SEAM", P14_SEAM)
