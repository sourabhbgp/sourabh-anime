#!/usr/bin/env python3
"""Generate scenes 01-din .. 05-sone (hook section) from one shared boilerplate."""
import json, re, pathlib

V = pathlib.Path("/Users/sourabh/Desktop/instagram-brand/projects/everyday-ai-mummy-birthday-hi/video")
LF = (V / "LIPFLAP.md").read_text()
import importlib.util
_sp = importlib.util.spec_from_file_location("common", "/private/tmp/claude-501/-Users-sourabh-Desktop-instagram-brand/5d38d1e9-e00a-4428-b46c-b7103f741c9c/scratchpad/gen/common.py")
_cm = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_cm)
_c = _cm.CSS
CHIP_CSS = _c[_c.index("        /* countdown chip"):_c.index("        /* chat:")]
_j = _cm.JS
CD_JS = _j[_j.index("          /* BEGIN countdown"):_j.index("/* END countdown */") + len("/* END countdown */")] + "\n"
CHIP_HTML = _cm.CHIP_HTML
TIM = {b["id"]: b["start"] for b in json.load(open(V.parent / "media/voice/timing.json"))["beats"]}
STATES = {m.group(1): m.group(2) for m in re.finditer(r"- `([0-9a-z-]+)`: `(\[[0-9, ]+\])`", LF)}
MOUTH = {}
for m in re.finditer(r"\| (p\d\d) \| \d+x\d+ \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|", LF):
    MOUTH[m.group(1)] = tuple(float(x) for x in m.group(2, 3, 4))

def dur(sid):
    return json.load(open(V / "specs" / f"{sid}.json"))["duration"]

def mouths(sid, tag, panel, only0=False):
    l, t, s = MOUTH[panel]
    out = []
    for k in ([0] if only0 else [0, 1, 2, 3]):
        out.append(f'<img class="mouth" id="{sid}-{tag}m{k}" src="assets/img/mouths/{panel}/mouth{k}.png" '
                   f'style="position:absolute; left:{l}px; top:{t}px; width:{s}px; height:{s}px; opacity:{1 if k == 0 else 0}" alt="" />')
    return "".join(out)

def shot(sid, tag, panel, extra="", hidden=False, talking=True, only0=False):
    m = mouths(sid, tag, panel, only0) if (talking or only0) else ""
    st = ' style="opacity:0"' if hidden else ""
    return (f'<div class="shot" id="{sid}-{tag}"{st}><div class="sh" id="{sid}-{tag}sh"><div class="kb" id="{sid}-{tag}kb">'
            f'<img class="panel" src="assets/img/{panel}.png" alt="" />{m}{extra}</div></div></div>')

HEAD = r"""<!doctype html>
<html>
  <head>
    <meta charset="UTF-8" />
  </head>
  <body>
    <template>
      <style>
        @font-face { font-family: "Baloo 2"; font-weight: 800; font-style: normal; font-display: block; src: url("assets/fonts/baloo2-latin-800.woff2") format("woff2"); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }
        @font-face { font-family: "Baloo 2"; font-weight: 600; font-style: normal; font-display: block; src: url("assets/fonts/baloo2-latin-600.woff2") format("woff2"); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }
__EXTRAFONT__
        [id="__SID__-root"] { position: absolute; inset: 0; }
        .stage { position: absolute; inset: 0; overflow: hidden; background: #2A1810; font-family: "Baloo 2", sans-serif; font-weight: 800; }
        .cam, .shot, .sh, .kb { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
        .shot { overflow: hidden; }
        .kb img.panel { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; display: block; }
        .mouth { display: block; }
        .dd { position: absolute; overflow: visible; }
        .dd path { fill: none; stroke-linecap: round; stroke-linejoin: round; }
        .glow { position: absolute; border-radius: 50%; mix-blend-mode: screen; }
        .vig { position: absolute; inset: 0; background: radial-gradient(900px 1300px at 50% 42%, rgba(12,8,24,0) 45%, rgba(12,8,24,.85) 100%); }
        .shade { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(20,10,4,.28) 0%, rgba(20,10,4,0) 14%, rgba(20,10,4,0) 74%, rgba(20,10,4,.32) 100%); }
        .stk { position: absolute; transform-origin: 50% 50%; }
        .stk-in { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; border: 9px solid #2A1810; border-radius: 40px; box-shadow: 12px 14px 0 #2A1810; line-height: 1; white-space: nowrap; letter-spacing: -0.01em; font-family: "Baloo 2", sans-serif; font-weight: 800; }
        .stk-in span { display: block; padding-top: 8px; }
__CHIPCSS____CSS__
      </style>

      <div id="__SID__-root" data-composition-id="__SID__" data-width="1080" data-height="1920">
        <div class="stage">
__MARKUP__
__CHIP__
        </div>
      </div>

      <script>
        window.__timelines = window.__timelines || {};
        (function () {
          const SID = "__SID__", DUR = __DUR__, BS = __BS__;  // BS = beat start in reel time
          const hooks = [];
          const hook = (fn) => hooks.push(fn);

          const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
          const NS = "http://www.w3.org/2000/svg";
          const INK = "#2A1810";
          const DEF = {
            qmark: { color: "#FFC83D", out: INK, cw: 9, ow: 19, paths: ["M28 34 C28 10 74 8 74 34 C74 52 50 52 50 70", "M50 88 L50 89"] },
            sparkle: { color: "#FFF3B0", out: INK, cw: 6, ow: 13, fill: true, paths: ["M50 6 C53 36 64 47 94 50 C64 53 53 64 50 94 C47 64 36 53 6 50 C36 47 47 36 50 6 Z"] },
            glint: { color: "#FFF6C8", out: "#B07A10", cw: 5, ow: 9, fill: true, paths: ["M50 6 C53 36 64 47 94 50 C64 53 53 64 50 94 C47 64 36 53 6 50 C36 47 47 36 50 6 Z"] },
            puff: { color: "#E6EEF8", out: INK, cw: 7, ow: 14, fill: true, paths: ["M22 66 C8 66 8 46 22 46 C22 30 44 26 50 40 C56 26 80 30 78 46 C94 46 94 66 78 66 Z"] },
            lines: { color: "#FFFFFF", out: INK, cw: 8, ow: 16, paths: ["M50 8 L50 36", "M14 30 L32 48", "M86 30 L68 48"] }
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
          function shake(tl, el, t, amp) {
            const k = [[1, -0.6], [-0.9, 0.8], [0.7, -0.9], [-0.6, 0.5], [0.4, -0.3], [-0.2, 0.2], [0, 0]];
            k.forEach((v, i) => tl.to(el, { x: v[0] * amp, y: v[1] * amp, duration: 0.04, ease: "none" }, t + i * 0.04));
          }
          // a deterministic flicker: opacity steps at ~6 Hz from a fixed table
          const FLK = [0.62, 0.38, 0.8, 0.5, 0.7, 0.33, 0.9, 0.55, 0.42, 0.75, 0.6, 0.85, 0.4, 0.66, 0.5, 0.78, 0.36, 0.7, 0.58, 0.88, 0.45, 0.64, 0.52, 0.8];
          function flicker(tl, el, t0, t1, lo, hi) {
            let i = 0;
            for (let t = t0; t < t1 - 0.05; t += 0.167, i++) {
              const o = lo + (hi - lo) * FLK[i % FLK.length];
              tl.to(el, { opacity: o, duration: 0.08, ease: "sine.inOut" }, t);
            }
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
            el.forEach((e, k) => tl.set(e, { opacity: k === 0 ? 1 : 0 }, t0 + states.length / 30));  // rest after
          }
          /* END lipflap */
          const mids = (tag) => [0, 1, 2, 3].map((k) => SID + "-" + tag + "m" + k);
          // the beat's mouth states, cut so the trailing rest stays inside DUR (the tail is all zeros)
          const STATES = __STATES__.slice(0, Math.floor(DUR * 30));

__BODY__

__CDJS__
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
"""

SC = {}

# ---------------------------------------------------------------- 01-din
sid = "01-din"
glow = '<div class="glow" id="01-din-gg" style="left:190px;top:760px;width:330px;height:330px;background:radial-gradient(closest-side, rgba(120,235,215,.6), rgba(90,200,220,0))"></div>'
plus = '<div class="plus" id="01-din-plus" style="left:400px;top:900px;opacity:0">+10</div>'
SC[sid] = dict(
    css="""        .hook { font-size: 68px; line-height: 0.98; text-align: left; align-items: flex-start; padding: 0 30px; }
        .hook span { padding-top: 6px; }
        .plus { position: absolute; font-size: 70px; color: #FFD23F; -webkit-text-stroke: 12px #2A1810; paint-order: stroke fill; letter-spacing: -0.02em; line-height: 1; }""",
    markup="\n".join([
        shot(sid, "a", "p01", glow + plus),
        '<div class="shade"></div>',
        '<div class="stk" id="01-din-hook" style="left:58px;top:252px;width:572px;height:262px;opacity:1">'
        '<div class="stk-in hook" style="background:#FFFFFF;color:#2A1810;">'
        '<span>Aaj Mummy ka</span><span>birthday hai...</span><span style="color:#D7263D">Beta bhool gaya!</span></div></div>',
    ]),
    body="""
          const akb = P("akb"), ash = P("ash");
          lipflap(tl, mids("a"), STATES, 0);
          // S01: a quick punch toward Mummy's hopeful face, then a slow push on
          gsap.set(akb, { transformOrigin: "859px 652px" });
          set0(akb, { scale: 1.0, y: 0 });
          tl.to(akb, { scale: 1.09, duration: 0.45, ease: "expo.out" }, 0.05);
          tl.to(akb, { scale: 1.15, duration: DUR - 0.5, ease: "sine.inOut" }, 0.5);
          // a hopeful little bob on "pata hai" (1.30 reel)
          tl.to(akb, { y: -12, duration: 0.18, ease: "power2.out" }, 1.22);
          tl.to(akb, { y: 0, duration: 0.3, ease: "sine.inOut" }, 1.4);
          // game glow on Beta's face, behind her
          const gg = P("gg");
          set0(gg, { opacity: 0.6 });
          flicker(tl, gg, 0.05, DUR, 0.25, 0.85);
          // the irony: on "aaj kya din hai" his game scores, he never looks up
          const plus = P("plus");
          set0(plus, { opacity: 0, scale: 0.3, rotation: -12, y: 30 });
          tl.to(plus, { opacity: 1, scale: 1, rotation: 6, y: 0, duration: 0.22, ease: "back.out(2)" }, 2.1);
          tl.to(plus, { y: -60, rotation: 10, duration: 0.5, ease: "sine.out" }, 2.32);
          tl.to(plus, { opacity: 0, duration: 0.2, ease: "power2.in" }, 2.7);
          tl.to(gg, { opacity: 1, scale: 1.25, duration: 0.06, ease: "none" }, 2.1);
          // hook sticker: readable at frame 0 (feed preview), a 1.04 to 1.00 settle, slow drift, out at 3.00
          const hk = P("hook");
          set0(hk, { opacity: 1, scale: 1.04, rotation: -3 });
          tl.to(hk, { scale: 1, rotation: -2, duration: 0.25, ease: "power3.out" }, 0);
          tl.to(hk, { scale: 1.03, y: -6, duration: 2.5, ease: "sine.inOut" }, 0.28);
          tl.to(hk, { opacity: 0, scale: 0.9, y: -30, duration: 0.24, ease: "power2.in" }, 2.8);
          // hopeful sparkle by her gajra on "pata"
          const s1 = doodle(akb, "sp1", "sparkle", 640, 560, 84, 0);
          draw(tl, s1, 1.18, 0.14, 0);
          tl.to(s1.svg, { rotation: 45, scale: 1.15, duration: 0.5, ease: "sine.inOut" }, 1.4);
          tl.to(s1.svg, { opacity: 0, scale: 0.5, duration: 0.25, ease: "power2.in" }, 1.95);
""",
    sfx=[{"t": 0.0, "name": "amb-night", "gain": 0.25}, {"t": 0.0, "name": "game-blips", "gain": 0.12},
         {"t": 2.1, "name": "game-coin", "gain": 0.22}],
)

# ---------------------------------------------------------------- 02-sunday
sid = "02-sunday"
glow = '<div class="glow" id="02-sunday-gg" style="left:390px;top:800px;width:340px;height:340px;background:radial-gradient(closest-side, rgba(120,235,215,.6), rgba(90,200,220,0))"></div>'
SC[sid] = dict(
    css="""        .plus { position: absolute; font-size: 96px; color: #FFD23F; -webkit-text-stroke: 14px #2A1810; paint-order: stroke fill; letter-spacing: -0.02em; line-height: 1; }""",
    markup="\n".join([
        shot(sid, "a", "p02", glow + '<div class="plus" id="02-sunday-plus" style="left:640px;top:990px;opacity:0">+10</div><div class="plus" id="02-sunday-p5" style="left:300px;top:1000px;opacity:0;font-size:80px">+5</div>'),
        shot(sid, "b", "p03", hidden=True, talking=False, only0=True),
        '<div class="shade"></div>',
    ]),
    body="""
          const A = P("a"), B = P("b");
          const akb = P("akb"), bkb = P("bkb");
          const TC = 1.844;   // 4.95 reel: cut to Mummy (p03), her smile drops
          set0(A, { opacity: 1 }); set0(B, { opacity: 0 });
          cutTo(A, B, TC);
          lipflap(tl, mids("a"), STATES, 0);
          // S02: bored Beta, slow drift 1.00 to 1.04
          gsap.set(akb, { transformOrigin: "559px 917px" });
          set0(akb, { scale: 1.12, x: 50 });
          tl.to(akb, { scale: 1.02, x: 0, duration: 0.28, ease: "expo.out" }, 0);
          tl.to(akb, { scale: 1.06, duration: TC - 0.3, ease: "none" }, 0.3);
          const gg = P("gg");
          set0(gg, { opacity: 0.55 });
          const p5 = P("p5");
          set0(p5, { opacity: 0, scale: 0.3, rotation: 10, y: 30 });
          tl.to(p5, { opacity: 1, scale: 1, rotation: -6, y: 0, duration: 0.22, ease: "back.out(2)" }, 0.12);
          tl.to(p5, { y: -60, duration: 0.45, ease: "sine.out" }, 0.34);
          tl.to(p5, { opacity: 0, duration: 0.18, ease: "power2.in" }, 0.7);
          flicker(tl, gg, 0.05, TC, 0.25, 0.85);
          // "+10" score pops off his phone just before "Sunday" (4.21 reel)
          const plus = P("plus");
          set0(plus, { opacity: 0, scale: 0.3, rotation: -12, x: -40, y: 40 });
          tl.to(plus, { opacity: 1, scale: 1, rotation: 6, x: 0, y: 0, duration: 0.24, ease: "back.out(2)" }, 1.044);
          tl.to(plus, { y: -70, rotation: 10, duration: 0.5, ease: "sine.out" }, 1.29);
          tl.to(plus, { opacity: 0, duration: 0.2, ease: "power2.in" }, 1.6);
          // S03 head: dead still 0.3 s, then the push 1.02 to 1.06 (continues in 03-kaisi, ends at 7.35 reel)
          gsap.set(bkb, { transformOrigin: "540px 630px" });
          set0(bkb, { scale: 1.02 });
          tl.fromTo(bkb, { scale: 1.02 }, { scale: 1.02 + 0.04 * (DUR - TC - 0.3) / 2.1, duration: DUR - TC - 0.3, ease: "none", immediateRender: false }, TC + 0.3);
""",
    sfx=[{"t": 0.0, "name": "whoosh-short", "gain": 0.25}, {"t": 0.12, "name": "game-coin", "gain": 0.25}, {"t": 1.044, "name": "game-coin", "gain": 0.35}],
)

# ---------------------------------------------------------------- 03-kaisi
sid = "03-kaisi"
SC[sid] = dict(
    css="",
    markup="\n".join([
        shot(sid, "a", "p03"),
        shot(sid, "b", "p04", hidden=True),
        '<div class="shade"></div>',
    ]),
    body="""
          const A = P("a"), B = P("b");
          const akb = P("akb"), bkb = P("bkb"), bsh = P("bsh");
          const TC = 1.953;   // 7.35 reel: cut on action to the twirl (p04)
          set0(A, { opacity: 1 }); set0(B, { opacity: 0 });
          cutTo(A, B, TC);
          lipflap(tl, mids("a"), STATES, 0);
          lipflap(tl, mids("b"), STATES, 0);
          // S03: the push carried over from 02-sunday, 1.0228 to 1.06 by the cut
          const S0 = 1.02 + 0.04 * (2.291 - 1.844 - 0.3) / 2.1;
          gsap.set(akb, { transformOrigin: "540px 630px" });
          set0(akb, { scale: S0, y: 0 });
          tl.to(akb, { scale: 1.06, duration: TC, ease: "none" }, 0);
          // the soft sigh: the panel sinks 8 px and rises (5.6 to 6.2 reel)
          tl.to(akb, { y: 8, duration: 0.3, ease: "sine.inOut" }, 0.2);
          tl.to(akb, { y: 0, duration: 0.3, ease: "sine.inOut" }, 0.5);
          // S04: rotate in -2 to 0 and settle, then push 1.06 to 1.09 on her face
          gsap.set(bsh, { transformOrigin: "540px 960px" });
          set0(bsh, { rotation: -2, scale: 1.04 });
          tl.fromTo(bsh, { rotation: -2, scale: 1.04 }, { rotation: 0, scale: 1.0, duration: 0.25, ease: "power3.out", immediateRender: false }, TC);
          gsap.set(bkb, { transformOrigin: "656px 511px" });
          set0(bkb, { scale: 1.06 });
          tl.fromTo(bkb, { scale: 1.06 }, { scale: 1.09, duration: DUR - TC, ease: "sine.out", immediateRender: false }, TC);
          // sparkles twinkle round the zari border of the fanned pallu
          const SP = [[260, 1060, 96, 2.03], [430, 1210, 80, 2.13], [190, 1190, 66, 2.23], [820, 800, 84, 2.33], [560, 1080, 60, 2.43]];
          SP.forEach((s, i) => {
            const d = doodle(bkb, "sp" + i, "sparkle", s[0], s[1], s[2], i * 17);
            draw(tl, d, s[3], 0.12, 0);
            tl.to(d.svg, { rotation: i * 17 + 45, scale: 0.7, duration: 0.45, ease: "sine.inOut" }, s[3] + 0.25);
            tl.to(d.svg, { rotation: i * 17 + 90, scale: 1.1, duration: 0.45, ease: "sine.inOut" }, s[3] + 0.7);
            // second twinkle on "kaisi lag rahi hoon?"
            tl.to(d.svg, { rotation: i * 17 + 135, scale: 0.75, duration: 0.4, ease: "sine.inOut" }, 3.2 + i * 0.06);
            tl.to(d.svg, { rotation: i * 17 + 180, scale: 1.15, duration: 0.35, ease: "sine.inOut" }, 3.6 + i * 0.06);
            tl.to(d.svg, { opacity: 0, scale: 0.4, duration: 0.25, ease: "power2.in" }, 4.05 + i * 0.02);
          });
""",
    sfx=[{"t": 1.903, "name": "saree-swish", "gain": 0.5}, {"t": 2.153, "name": "sparkle", "gain": 0.2}],
)

# ---------------------------------------------------------------- 04-jaana
sid = "04-jaana"
glow = '<div class="glow" id="04-jaana-gg" style="left:230px;top:740px;width:320px;height:320px;background:radial-gradient(closest-side, rgba(120,235,215,.6), rgba(90,200,220,0))"></div>'
SC[sid] = dict(
    css="",
    markup="\n".join([
        shot(sid, "a", "p05", glow),
        shot(sid, "b", "p06", hidden=True, talking=False, only0=True),
        '<div class="vig" id="04-jaana-vig" style="opacity:0"></div>',
        '<div class="shade"></div>',
    ]),
    body="""
          const A = P("a"), B = P("b");
          const akb = P("akb"), ash = P("ash"), bkb = P("bkb");
          const TC = 2.956;   // 12.80 reel: cut to Mummy (p06), her face falls
          set0(A, { opacity: 1 }); set0(B, { opacity: 0 });
          cutTo(A, B, TC);
          lipflap(tl, mids("a"), STATES, 0);
          // S05: Beta still gaming, slow push; a game-hit jolt as "achhi" lands like a shrug
          gsap.set(akb, { transformOrigin: "390px 800px" });
          set0(akb, { scale: 1.015 });
          tl.to(akb, { scale: 1.06, duration: TC, ease: "none" }, 0);
          shake(tl, ash, 1.006, 6);
          const gg = P("gg");
          set0(gg, { opacity: 0.55 });
          flicker(tl, gg, 0.05, TC, 0.25, 0.85);
          tl.to(gg, { opacity: 1, scale: 1.2, duration: 0.06, ease: "none" }, 1.006);
          // S06 head: holds at 1.01, then a 4 px sink (continues in 05-sone)
          gsap.set(bkb, { transformOrigin: "592px 608px" });
          set0(bkb, { scale: 1.01, y: 0 });
          tl.fromTo(bkb, { y: 0 }, { y: 4, duration: 0.3, ease: "sine.inOut", immediateRender: false }, TC + 0.3);
          tl.fromTo(bkb, { scale: 1.01 }, { scale: 1.025, duration: DUR - TC, ease: "none", immediateRender: false }, TC);
          // the room dims around her: vignette 0 to 0.35 over 12.80 to 15.30 reel
          const vig = P("vig");
          set0(vig, { opacity: 0 });
          tl.fromTo(vig, { opacity: 0 }, { opacity: 0.35 * (DUR - TC) / 2.5, duration: DUR - TC, ease: "none", immediateRender: false }, TC);
""",
    sfx=[{"t": 1.006, "name": "game-hit", "gain": 0.4}],
)

# ---------------------------------------------------------------- 05-sone
sid = "05-sone"
lock = (
    '<div class="bgp" id="05-sone-dbg"><img src="assets/img/p08.png" alt="" /></div>'
    '<div class="phone" id="05-sone-ph"><div class="scr">'
    '<img class="wp" src="assets/img/p09.png" alt="" />'
    '<div class="fade"></div>'
    '<div class="cray" id="05-sone-cray"><span>' +
    "".join(f'<i style="color:{"#D7263D" if k % 2 == 0 else "#2D6BD8"}">{c}</i>' for k, c in enumerate("Happy Birthday")) +
    '</span><span>' + "".join(f'<i style="color:{"#2D6BD8" if k % 2 == 0 else "#D7263D"}">{c}</i>' for k, c in enumerate("Mummy")) +
    '</span></div>'
    '<div class="ltime">10:58</div>'
    '<div class="tear" id="05-sone-tdrop"></div>'
    '<div class="splat" id="05-sone-splat"></div>'
    '<div class="splat sm" id="05-sone-spl2"></div>'
    '</div></div>')
SC[sid] = dict(
    extrafont='        @font-face { font-family: "Gaegu"; font-weight: 700; font-style: normal; font-display: block; src: url("assets/fonts/gaegu-700.ttf") format("truetype"); }',
    css="""        .bgp { position: absolute; inset: 0; overflow: hidden; }
        .bgp img { position: absolute; left: -54px; top: -96px; width: 1188px; height: 2112px; object-fit: cover; filter: blur(16px) brightness(.42) saturate(.8); }
        .phone { position: absolute; left: 250px; top: 410px; width: 580px; height: 1070px; border-radius: 74px; background: #111; box-shadow: 0 0 0 4px #3a3a40, 0 30px 80px rgba(0,0,0,.6); }
        .scr { position: absolute; left: 18px; top: 18px; right: 18px; bottom: 18px; border-radius: 58px; overflow: hidden; background: #000; }
        .scr img.wp { position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 50%; filter: saturate(.82) sepia(.14) contrast(.95); }
        .scr .fade { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.38) 0%, rgba(0,0,0,0) 26%), rgba(255,240,220,.12); }
        .ltime { position: absolute; left: 0; right: 0; top: 70px; text-align: center; color: #FFFFFF; font-family: "Baloo 2", sans-serif; font-weight: 600; font-size: 132px; line-height: 1; letter-spacing: 0.01em; font-variant-numeric: tabular-nums; text-shadow: 0 4px 18px rgba(0,0,0,.35); }
        .cray { position: absolute; font-family: "Gaegu", sans-serif; font-weight: 700; font-size: 38px; line-height: 0.95; transform: rotate(-4deg); text-align: center; }
        .cray span { display: block; white-space: nowrap; }
        .cray i { font-style: normal; }
        .tear { position: absolute; width: 46px; height: 64px; border-radius: 50% 50% 50% 50% / 62% 62% 40% 40%; background: radial-gradient(circle at 38% 62%, rgba(255,255,255,.95) 0 9%, rgba(200,230,255,.55) 22%, rgba(140,190,240,.35) 60%, rgba(110,160,220,.55) 100%); box-shadow: inset -4px -6px 8px rgba(40,80,140,.35); }
        .splat { position: absolute; width: 200px; height: 170px; border-radius: 48% 52% 46% 54% / 55% 45% 55% 45%; background: radial-gradient(ellipse at 40% 40%, rgba(255,255,255,.75) 0 6%, rgba(220,240,255,.22) 18%, rgba(200,225,255,.12) 55%, rgba(255,255,255,.4) 88%, rgba(255,255,255,0) 100%); box-shadow: inset 0 0 0 4px rgba(255,255,255,.6), inset 6px 8px 14px rgba(255,255,255,.25); }
        .splat.sm { width: 46px; height: 40px; }""",
    markup="\n".join([
        shot(sid, "a", "p06"),
        shot(sid, "b", "p07", hidden=True),
        shot(sid, "c", "p08", hidden=True, talking=False,
             extra='<div class="glow" id="05-sone-cg" style="left:380px;top:620px;width:420px;height:420px;background:radial-gradient(closest-side, rgba(170,205,255,.45), rgba(150,190,255,0))"></div>'),
        f'<div class="shot" id="05-sone-d" style="opacity:0"><div class="sh" id="05-sone-dsh">{lock}</div></div>',
        '<div class="vig" id="05-sone-vig" style="opacity:0"></div>',
        '<div class="shade"></div>',
    ]),
    body="""
          const A = P("a"), B = P("b"), C = P("c"), D = P("d");
          const akb = P("akb"), bkb = P("bkb"), ckb = P("ckb"), csh = P("csh");
          const T1 = 1.895, T2 = 3.745, T3 = 5.145;   // 15.30, 17.15, 18.55 reel
          set0(A, { opacity: 1 }); set0(B, { opacity: 0 }); set0(C, { opacity: 0 }); set0(D, { opacity: 0 });
          cutTo(A, B, T1); cutTo(B, C, T2); cutTo(C, D, T3);
          lipflap(tl, mids("a"), STATES, 0);
          lipflap(tl, mids("b"), STATES, 0);
          // S06: carried from 04-jaana (1.0105, sunk 4 px), very slow push to 1.04
          gsap.set(akb, { transformOrigin: "592px 608px" });
          set0(akb, { scale: 1.025, y: 4 });
          tl.to(akb, { scale: 1.10, duration: T1, ease: "sine.inOut" }, 0);
          tl.to(akb, { y: 14, duration: 0.35, ease: "sine.inOut" }, 0.15);
          tl.to(akb, { y: 8, duration: 0.5, ease: "sine.inOut" }, 0.6);
          const pf = doodle(akb, "puff", "puff", 790, 660, 170, 0);
          draw(tl, pf, 0.2, 0.18, 0);
          tl.to(pf.svg, { x: 50, y: 40, scale: 1.3, duration: 0.6, ease: "sine.out" }, 0.4);
          tl.to(pf.svg, { opacity: 0, duration: 0.25, ease: "power2.in" }, 0.85);
          const vig = P("vig");
          set0(vig, { opacity: 0.35 * 0.605 / 2.5 });
          tl.to(vig, { opacity: 0.35, duration: T1, ease: "none" }, 0);
          // S07: at her door, looking back; slow pull 1.06 to 1.02 (she is leaving)
          gsap.set(bkb, { transformOrigin: "653px 552px" });
          set0(bkb, { scale: 1.06 });
          tl.fromTo(bkb, { scale: 1.06 }, { scale: 1.02, duration: T2 - T1, ease: "sine.out", immediateRender: false }, T1);
          // S08: her room, silent. push 1.02 to 1.05, the jhumka comes off: 6 px dip and a gold glint
          gsap.set(ckb, { transformOrigin: "560px 700px" });
          set0(ckb, { scale: 1.02, y: 0 });
          tl.fromTo(ckb, { scale: 1.02 }, { scale: 1.05, duration: T3 - T2, ease: "none", immediateRender: false }, T2);
          tl.fromTo(ckb, { y: 0 }, { y: 6, duration: 0.1, ease: "power2.out", immediateRender: false }, 4.195);
          tl.to(ckb, { y: 0, duration: 0.3, ease: "sine.inOut" }, 4.3);
          const gl = doodle(ckb, "gl", "glint", 690, 815, 70, 0);
          draw(tl, gl, 4.2, 0.1, 0);
          tl.to(gl.svg, { rotation: 90, scale: 1.25, duration: 0.35, ease: "sine.inOut" }, 4.4);
          tl.to(gl.svg, { opacity: 0, scale: 0.4, duration: 0.25, ease: "power2.in" }, 4.75);
          const cg = P("cg");
          set0(cg, { opacity: 0.5 });
          [0.7, 0.45, 0.65, 0.4, 0.6, 0.5].forEach((o, i) => tl.to(cg, { opacity: o, duration: 0.2, ease: "sine.inOut" }, T2 + 0.05 + i * 0.23));
          // S09: her lock screen (little Beta, class 2), push 1.00 to 1.06; a tear lands at 19.05 reel and spreads
          const dsh = P("dsh"), ph = P("ph");
          gsap.set(dsh, { transformOrigin: "540px 945px" });
          set0(dsh, { scale: 1.0 });
          tl.fromTo(dsh, { scale: 1.0 }, { scale: 1.06, duration: DUR - T3, ease: "none", immediateRender: false }, T3);
          const dbg = P("dbg");
          set0(dbg, { scale: 1.0 });
          tl.fromTo(dbg, { scale: 1.0, x: 0 }, { scale: 1.04, x: -14, duration: DUR - T3, ease: "none", immediateRender: false }, T3);
          // crayon lettering on the card's top band (right of the sun)
          const cray = P("cray");
          gsap.set(cray, { left: CRX + "px", top: CRY + "px", rotation: -4 });
          // the tear: falls from above, splats on the glass
          const td = P("tdrop"), sp = P("splat"), s2 = P("spl2");
          const TX = 160, TY = 800;   // splat centre inside the screen, over the grass and clear of the child's face
          gsap.set(td, { left: TX - 23 + "px", top: TY - 32 + "px" });
          gsap.set(sp, { left: TX - 100 + "px", top: TY - 85 + "px" });
          gsap.set(s2, { left: TX + 80 + "px", top: TY - 70 + "px" });
          set0(td, { opacity: 0, y: -380, scaleY: 1.0 });
          set0(sp, { opacity: 0, scale: 0.2 });
          set0(s2, { opacity: 0, scale: 0.2 });
          tl.fromTo(td, { opacity: 0, y: -380 }, { opacity: 1, y: -300, duration: 0.08, ease: "none", immediateRender: false }, 5.43);
          tl.to(td, { y: 0, duration: 0.135, ease: "power2.in" }, 5.51);
          tl.to(td, { scaleY: 0.4, scaleX: 1.6, opacity: 0, duration: 0.09, ease: "power2.out" }, 5.645);
          tl.to(sp, { opacity: 1, scale: 1, duration: 0.35, ease: "expo.out" }, 5.645);
          tl.to(s2, { opacity: 1, scale: 1, x: 10, y: -6, duration: 0.3, ease: "expo.out" }, 5.67);
          tl.to(sp, { scale: 1.12, rotation: 4, opacity: 0.8, duration: DUR - 6.0 - 0.01, ease: "sine.out" }, 6.0);
""",
    sfx=[{"t": 3.745, "name": "door-close-soft", "gain": 0.45}, {"t": 3.745, "name": "amb-bedroom", "gain": 0.3},
         {"t": 4.195, "name": "earring-tink", "gain": 0.35}, {"t": 5.645, "name": "soft-drip", "gain": 0.45},
         {"t": 6.195, "name": "phone-buzz", "gain": 0.5}],
)

# crayon lettering position inside the screen. Screen 544x1144; p09 1440x2488 covered: s = max(544/1440, 1144/2488)
s = max(544 / 1440, 1034 / 2488)
ox = (1440 * s - 544) / 2
oy = (2488 * s - 1034) / 2
# band right of the sun: panel x 640..1180, y 1300..1500 -> centre (910, 1400)
cx, cy = 910 * s - ox, 1400 * s - oy
SC["05-sone"]["body"] = SC["05-sone"]["body"].replace("CRX", str(round(cx - 138))).replace("CRY", str(round(cy - 42)))

for sid, d in SC.items():
    html = (HEAD.replace("__EXTRAFONT__", d.get("extrafont", ""))
            .replace("__CSS__", d["css"]).replace("__MARKUP__", d["markup"]).replace("__BODY__", d["body"])
            .replace("__STATES__", STATES[sid]).replace("__CHIPCSS__", CHIP_CSS).replace("__CDJS__", CD_JS)
            .replace("__CHIP__", CHIP_HTML.replace("{S}", sid)).replace("__BS__", str(TIM[sid])).replace("__DUR__", str(dur(sid))).replace("__SID__", sid))
    (V / "compositions" / f"{sid}.html").write_text(html)
    (V / "compositions" / f"{sid}.sfx.json").write_text("[\n" + ",\n".join(" " + json.dumps(c) for c in d["sfx"]) + "\n]\n")
    print("wrote", sid)
print("crayon centre in screen", round(cx), round(cy), "scale", round(s, 4))
