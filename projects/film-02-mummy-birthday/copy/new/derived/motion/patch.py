#!/usr/bin/env python3
"""motion: small motion-design touches on the approved art (overlays only, no panel changes).
  kheer steam (kitchen shots), morning dust motes (hall shots with sun shafts), monitor light flicker (his room, game on).

Run LAST, after every other patch step of a scene (to_wide, b2_post, s3fix, b4, phones):
    python3 new/derived/motion/patch.py hook-c b-s5 s1 s3 b-s7      (any subset; no args = all five)
Re-runnable: a patched file has its old MOTION blocks stripped and re-injected, so editing CFG and re-running is safe.

How it works: one paused sub-timeline MO per scene holds every overlay tween (built from 0 with a 6 s pre-roll, so the
steam is already rising on the first frame). The scene timeline drives MO's time with plain fromTo tweens (TIMEMAP),
so a seek renders the same frame every time (seeded random, no Math.random). Overlays sit inside each shot's .kb (they
ride the Ken Burns) right after the panel image, so cut-out front layers, mouths and grades stay on top.
Coordinates are 1920x1080 frame px of the panel (the art is drawn object-fit cover at 1920 wide)."""
import json, os, re, sys

H = os.path.dirname(os.path.abspath(__file__)); COPY = os.path.abspath(os.path.join(H, "../../.."))
WIDE = os.path.join(COPY, "video/wide")
MARK = "<!-- MOTION patched -->"
OFF = 6.0  # pre-roll (s) of the sub-timeline

# ---- steam presets: wisp size [w, h], blur px, life [s], rise px, sideways drift px, curl px, peak opacity, rotation deg
def steam(shot, seed, x, y, n, size, rise, drift, curl, op=(0.14, 0.30), life=(2.6, 3.9), blur=None, rot=10, yj=8,
          haze=None, t=None):
    return dict(shot=shot, seed=seed, x=list(x), y=y, n=n, size=list(size), rise=list(rise), drift=list(drift),
                curl=curl, op=list(op), life=list(life), blur=blur if blur is not None else round(size[0] * 0.14, 1),
                rot=rot, yj=yj, haze=haze, t=t)

# measured on the new art (copy/new/w/*.png scaled to 1920 wide); hands and faces kept clear
POT_CALL = dict(x=(118, 176), y=768, n=9, size=(40, 104), rise=(150, 215), drift=(-34, -6), curl=9,
                haze=[150, 760, 120, 44, 0.10])                       # s5k-call / s5k-hurt: hand x >= 210
POT_GRIP = dict(x=(1490, 1710), y=615, n=11, size=(100, 240), rise=(300, 400), drift=(20, 85), curl=26,
                haze=[1560, 615, 380, 90, 0.10])                      # hk-grip: hand/spoon x < 1350 above y 500
POT_OPEN = dict(x=(1430, 1650), y=615, n=11, size=(100, 240), rise=(300, 400), drift=(20, 85), curl=26,
                haze=[1480, 615, 380, 90, 0.10])                      # hk-open: fingers x < 1320
POT_STILL = dict(x=(1488, 1540), y=590, n=7, size=(32, 74), rise=(90, 130), drift=(4, 22), curl=6, op=(0.22, 0.35),
                 haze=None)                                           # hk-still: small lidded pot right of her arm
POT_SPOON = dict(x=(1468, 1506), y=606, n=8, size=(32, 84), rise=(120, 165), drift=(6, 30), curl=7,
                 haze=[1460, 604, 100, 26, 0.08])                     # s5k-spoon: hand x < 1450
BOWL_COVER = dict(x=(1350, 1480), y=806, n=8, size=(76, 46), rise=(22, 40), drift=(-46, 36), curl=8, op=(0.24, 0.35),
                  life=(2.4, 3.4), rot=6, yj=4, haze=[1415, 800, 180, 30, 0.14])  # under the dome rim (y ~755); fingers y < 745

def motes(shot, seed, a, b, w, n=24, ex=(), t=None):
    return dict(shot=shot, seed=seed, a=list(a), b=list(b), w=w, n=n, ex=[list(e) for e in ex], t=t)

def flick(shot, seed, cx, cy, rx, ry, t0, t1, fade=None, lo=0.04, hi=0.15, col="170,205,255"):
    return dict(shot=shot, seed=seed, grad=f"radial-gradient(ellipse {rx}px {ry}px at {cx}px {cy}px, rgba({col},.5) 0%, rgba({col},0) 100%)",
                t0=t0, t1=t1, fade=fade, lo=lo, hi=hi)

CFG = {
    # hook: a/b s5k-call+hurt, c hk-grip, d hk-open (same framing as c: the steam must not vanish at the cut), f hk-still.
    # The rewind (10.91 to 12.91) plays the steam backwards into the pot, landing on b-s5's frame 0 state (shot g).
    "hook-c": dict(
        steam=[steam("a", 11, **POT_CALL), steam("b", 11, **POT_CALL), steam("c", 21, **POT_GRIP),
               steam("d", 21, **POT_OPEN), steam("f", 31, **POT_STILL)],
        timemap=[[0.0, 10.91, OFF, OFF + 10.91], [10.91, 12.91, OFF + 10.91, OFF]]),
    # b-s5: kitchen a/c (call), g (spoon), j (cover); his room b/d/e/f/h/k flicker while the game runs
    "b-s5": dict(
        steam=[steam("a", 11, **POT_CALL), steam("c", 11, **POT_CALL), steam("g", 41, **POT_SPOON),
               steam("j", 51, **BOWL_COVER)],
        flicker=[flick("b", 61, 1386, 570.7, 830, 1100, 2.4, 3.9), flick("d", 62, 1808.6, 430.6, 660, 890, 5.05, 7.8),
                 flick("e", 63, 1386, 570.7, 830, 1100, 7.8, 8.95), flick("f", 64, 1808.6, 430.6, 660, 890, 8.95, 10.25),
                 flick("h", 65, 1527.3, 344.5, 900, 1150, 13.0, 14.5), flick("k", 66, 1458.4, 643.1, 420, 560, 15.95, 21.06, lo=0.06, hi=0.22)]),
    # s1: a calendar (shafts across the wall from the window, upper left), b wide (window light on the door wall), d beta
    "s1": dict(
        motes=[motes("a", 71, (470, 170), (1120, 900), 360, n=26, ex=[(1480, 380, 230)]),
               motes("b", 72, (1700, 300), (1300, 800), 330, n=18, ex=[(1190, 300, 120)]),
               motes("d", 73, (1830, 170), (1330, 880), 330, n=24, ex=[(380, 360, 230)])]),
    # s3: d wave (window right), e hands (shafts on the back wall), f hurt (big window, beams down to the floor)
    "s3": dict(
        motes=[motes("d", 81, (1660, 280), (1250, 1000), 260, n=20, ex=[(1420, 360, 170), (360, 330, 150)]),
               motes("e", 82, (1880, 60), (860, 330), 230, n=22, ex=[(1370, 120, 110)]),
               motes("f", 83, (1620, 240), (1060, 900), 330, n=26, ex=[(1450, 280, 110), (440, 260, 170)])]),
    # b-s7: a loud game; c frozen, the game runs until ELIMINATED (3.66) then the flicker dies with it. Not on h (dead game).
    "b-s7": dict(
        flicker=[flick("a", 91, 1263, 476, 420, 720, 0.0, 0.8), flick("c", 92, 1722, 407, 540, 1050, 3.15, 3.66, fade=0.35)]),
}

CSS = """/* MOTION css */
.mo { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; pointer-events: none; }
.mo > div { position: absolute; left: 0; top: 0; pointer-events: none; mix-blend-mode: screen; opacity: 0; }
.mfl { position: absolute; inset: 0; pointer-events: none; mix-blend-mode: screen; opacity: 0; }
/* /MOTION css */
"""

JS = r"""  // MOTION js (new/derived/motion/patch.py): steam, dust motes, monitor flicker on a seeded sub-timeline
  (function () {
    const G = window.gsap, MO = G.timeline({ paused: true }), OFF = __OFF__, CFG = __CFG__;
    const END = OFF + DUR + 1;
    const rng = (a) => () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
    const rr = (R, a, b) => a + R() * (b - a);
    const mk = (box, css) => { const e = document.createElement("div"); e.style.cssText = css; box.appendChild(e); return e; };
    const ft = (e, a, b, t, d, ease) => MO.fromTo(e, a, Object.assign({ duration: d, ease: ease || "none", immediateRender: false }, b), t);
    const win = (c) => c.t ? [OFF + c.t[0], OFF + c.t[1]] : [0, END];
    // ---- steam: overlapping soft wisps rising off the rim, each cycle new random values (no visible repeat)
    (CFG.steam || []).forEach((c) => {
      const box = P(c.shot + "mo"), R = rng(c.seed), [sw, sh] = c.size, [w0, w1] = win(c);
      const GR = "radial-gradient(ellipse 50% 50% at 50% 56%, rgba(255,250,242,.95) 0%, rgba(255,246,232,.5) 40%, rgba(255,244,228,0) 100%)";
      if (c.haze) {
        const [hx, hy, hw, hh, ho] = c.haze;
        const e = mk(box, `left:${hx - hw / 2}px;top:${hy - hh / 2}px;width:${hw}px;height:${hh}px;border-radius:50%;background:${GR};filter:blur(${Math.max(4, hh * 0.25)}px)`);
        MO.set(e, { opacity: ho * 0.7 }, 0);
        let t = 0, cur = ho * 0.7;
        while (t < END) { const d = rr(R, 1.4, 2.6), nx = ho * rr(R, 0.55, 1.0); ft(e, { opacity: cur }, { opacity: nx }, t, d, "sine.inOut"); cur = nx; t += d; }
      }
      for (let k = 0; k < c.n; k++) {
        const e = mk(box, `left:${-sw / 2}px;top:${-sh / 2}px;width:${sw}px;height:${sh}px;border-radius:50%;background:${GR};filter:blur(${c.blur}px)`);
        MO.set(e, { opacity: 0 }, 0);
        let t = w0 + (k / c.n) * c.life[1] + R() * 0.4;
        while (t < w1) {
          const life = rr(R, c.life[0], c.life[1]), x0 = rr(R, c.x[0], c.x[1]), y0 = c.y + (R() - 0.5) * c.yj;
          const rise = rr(R, c.rise[0], c.rise[1]), dr = rr(R, c.drift[0], c.drift[1]);
          const amp = c.curl * rr(R, 0.5, 1.4) * (R() < 0.5 ? 1 : -1), pk = rr(R, c.op[0], c.op[1]), rot = (R() - 0.5) * 2 * c.rot;
          // path: up with a slow S-curl that widens as it rises, drifting sideways
          const xs = [x0, x0 + dr * 0.25 + amp, x0 + dr * 0.6 - amp * 1.4, x0 + dr];
          const d3 = life / 3;
          for (let i = 0; i < 3; i++) ft(e, { x: xs[i] }, { x: xs[i + 1] }, t + i * d3, d3, "sine.inOut");
          ft(e, { y: y0 }, { y: y0 - rise }, t, life, "power1.out");
          ft(e, { scaleX: 0.5, scaleY: 0.7, rotation: 0 }, { scaleX: 1.55, scaleY: 1.3, rotation: rot }, t, life, "sine.out");
          ft(e, { opacity: 0 }, { opacity: pk }, t, life * 0.3, "sine.out");
          ft(e, { opacity: pk }, { opacity: 0 }, t + life * 0.3, life * 0.7, "sine.in");
          t += life * rr(R, 0.92, 1.12);
        }
      }
    });
    // ---- dust motes: tiny warm specks inside the sun shaft (centre line a->b, width w), wandering and glinting
    (CFG.motes || []).forEach((c) => {
      const box = P(c.shot + "mo"), R = rng(c.seed), [ax, ay] = c.a, [bx, by] = c.b;
      const L = Math.hypot(bx - ax, by - ay), nx = -(by - ay) / L, ny = (bx - ax) / L;
      let made = 0, tries = 0;
      while (made < c.n && tries < 4000) {
        tries++;
        const u = R(), v = R() - 0.5, x = ax + (bx - ax) * u + nx * v * c.w, y = ay + (by - ay) * u + ny * v * c.w;
        if (c.ex.some(([ex, ey, er]) => Math.hypot(x - ex, y - ey) < er)) continue;
        const wgt = Math.min(1, (0.5 - Math.abs(v)) * 3.5, u * 5, (1 - u) * 5);
        if (wgt < 0.25) continue;
        made++;
        const big = R() < 0.2, s = big ? rr(R, 9, 13) : rr(R, 4, 6.5);
        const e = mk(box, `left:${x - s / 2}px;top:${y - s / 2}px;width:${s}px;height:${s}px;border-radius:50%;` +
          `mix-blend-mode:normal;background:radial-gradient(circle, rgba(255,253,243,1) 0%, rgba(255,248,226,.9) 32%, rgba(255,240,205,0) 70%);` + (big ? "filter:blur(2px)" : ""));
        const pk = rr(R, 0.3, 0.4) * wgt * (big ? 0.75 : 1);
        // wander around home: legs of 3 to 6 s to random points within ~34 px, with a slight downward settle
        let t = 0, px = 0, py = 0;
        MO.set(e, { x: 0, y: 0, opacity: pk * 0.6 }, 0);
        while (t < END) { const d = rr(R, 3, 6), qx = rr(R, -34, 34), qy = rr(R, -24, 30);
          ft(e, { x: px, y: py }, { x: qx, y: qy }, t, d, "sine.inOut"); px = qx; py = qy; t += d; }
        // glint: opacity drifts between dim and peak, sometimes a brief catch of the light
        t = 0; let cur = pk * 0.6;
        while (t < END) { const d = rr(R, 0.7, 2.4), nv = R() < 0.15 ? Math.min(0.42, pk * 1.3) : pk * rr(R, 0.45, 1.0);
          ft(e, { opacity: cur }, { opacity: nv }, t, d, "sine.inOut"); cur = nv; t += d; }
      }
    });
    // ---- monitor flicker: the screen glow on him and the wall wobbles a few percent, irregular, while the game runs
    (CFG.flicker || []).forEach((c) => {
      const e = P(c.shot + "mfl"), R = rng(c.seed);
      MO.set(e, { opacity: 0 }, 0);
      let t = OFF + c.t0, cur = (c.lo + c.hi) / 2;
      MO.set(e, { opacity: cur }, t);
      const t1 = OFF + c.t1 + (c.fade ? 0 : 0.1);
      while (t < t1) { const d = rr(R, 0.05, 0.22), nv = R() < 0.12 ? c.hi * 1.25 : rr(R, c.lo, c.hi);
        ft(e, { opacity: cur }, { opacity: nv }, t, d * rr(R, 0.4, 0.8), "none"); cur = nv; t += d; }
      if (c.fade) ft(e, { opacity: cur }, { opacity: 0 }, OFF + c.t1, c.fade, "sine.inOut");
    });
    // ---- drive MO from the scene timeline (piecewise: scene [t0, t1] plays MO from m0 to m1)
    (CFG.timemap || [[0, DUR, OFF, OFF + DUR]]).forEach(([t0, t1, m0, m1]) =>
      tl.fromTo(MO, { time: m0 }, { time: m1, duration: t1 - t0, ease: "none", immediateRender: false, overwrite: false }, t0));
    MO.time(OFF);
  })();
  // /MOTION js
"""

def strip(html):
    html = html.replace(MARK, "")
    html = re.sub(r"<!--mo-->.*?<!--/mo-->", "", html, flags=re.S)
    html = re.sub(r"/\* MOTION css \*/.*?/\* /MOTION css \*/\n", "", html, flags=re.S)
    html = re.sub(r"  // MOTION js .*?// /MOTION js\n", "", html, flags=re.S)
    return html

def shot_span(html, sid, s):
    i = html.index(f'<div class="shot" id="{sid}-{s}"')
    m = re.compile(r'<div class="shot" id="|<div class="shade"|</div></div>\s*<script>|<div class="(?:dip|vig)"').search(html, i + 10)
    return i, (m.start() if m else len(html))

def insert_after_panel(html, sid, s, block):
    i, j = shot_span(html, sid, s)
    m = re.compile(r'<img class="panel"[^>]*>').search(html, i, j)
    if not m: raise SystemExit(f"{sid}-{s}: no panel img")
    return html[:m.end()] + block + html[m.end():]

def insert_after_glow(html, sid, s, block):
    i, j = shot_span(html, sid, s)
    m = re.compile(r'<div class="sglow" id="' + re.escape(f"{sid}-{s}gl") + r'"[^>]*></div>').search(html, i, j)
    if not m: raise SystemExit(f"{sid}-{s}: no sglow")
    return html[:m.end()] + block + html[m.end():]

def patch(sid):
    path = os.path.join(WIDE, sid + ".html")
    html = strip(open(path).read())
    cfg = CFG[sid]
    shots = sorted({c["shot"] for k in ("steam", "motes") for c in cfg.get(k, [])})
    for s in shots:
        html = insert_after_panel(html, sid, s, f'<!--mo--><div class="mo" id="{sid}-{s}mo"></div><!--/mo-->')
    for c in cfg.get("flicker", []):
        html = insert_after_glow(html, sid, c["shot"], f'<!--mo--><div class="mfl" id="{sid}-{c["shot"]}mfl" style="background:{c["grad"]}"></div><!--/mo-->')
    i = html.index("</style>"); html = html[:i] + CSS + html[i:]
    js = JS.replace("__OFF__", str(OFF)).replace("__CFG__", json.dumps({k: v for k, v in cfg.items()}, separators=(",", ":")))
    k = html.rindex("  tl.set({}, {}, DUR);"); html = html[:k] + js + html[k:]
    html = html.replace("<template>", "<template>" + MARK, 1)
    open(path, "w").write(html)
    n = {k: len(cfg.get(k, [])) for k in ("steam", "motes", "flicker")}
    print(f"{sid}: patched {n}")

if __name__ == "__main__":
    for sid in (sys.argv[1:] or list(CFG)):
        patch(sid)
