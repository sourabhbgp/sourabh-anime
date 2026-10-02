# Generates video/compositions/b-s5.html (S5, the scold). Run from the project root:
#   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-v9b/s5/make_b_s5.py
# Shot table, game screen quads and mouth boxes live here; the HTML is written out in full (no DOM built at runtime).
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DUR = 21.06
ST = json.load(open(ROOT / "video-v8/s5/states.json"))["states"]
H = {"s5k-call": 2557, "s5r-angry": 2552, "s5r-glance": 2557, "s5r-ots": 2552, "s5r-hand": 2557,
     "s5k-cover": 2559, "s5r-plate": 2595, "s5r-door": 2601, "s5k-spoon": 2549}
def fit(h):  # object-fit: cover of a 1440 x h panel into 1080 x 1920
    s = max(1080 / 1440, 1920 / h)
    return s, (1440 * s - 1080) / 2, (h * s - 1920) / 2
MOUTH = {"s5k-call": (690, 780, 270), "s5r-angry": (840, 900, 340), "s5r-door": (480, 500, 330)}
# game screen: a GW x GH div warped onto each panel's screen quad (hd px), clipped by the alpha screen mask
sys.path.insert(0, str(ROOT / "video-v8/s5"))
from quads import Q, h as hom, GW, GH

# shots: id, panel, start, end, talking-tag (mouth set) or None, game key or None
SHOTS = [
    ("a", "s5k-call", 0.00, 2.40, "s5k-call", None),     # Mummy calls from the kitchen, bright
    ("b", "s5r-ots", 2.40, 3.90, None, "ots"),           # his monitor: last circle, SQUAD: 1 LEFT (her VO)
    ("c", "s5k-call", 3.90, 5.05, "s5k-call", None),     # "Aaj toh..."
    ("d", "s5r-angry", 5.05, 7.80, "s5r-angry", "angry"),  # HARD CUT on the interruption
    ("e", "s5r-ots", 7.80, 8.95, None, "ots"),           # his VO "Jo banana hai bana lo"
    ("f", "s5r-angry", 8.95, 10.25, "s5r-angry", "angry"),  # "abhi game chal raha hai!"
    ("g", "s5k-spoon", 10.25, 13.00, None, None),        # silence: her back, small, at the stove
    ("h", "s5r-hand", 13.00, 14.50, None, "hand"),       # his hand stops on the mouse; game beeps (14.00, 14.25)
    ("j", "s5k-cover", 14.50, 15.95, None, None),        # her hands set the domed cover over the thali (matches S7)
    ("k", "s5r-door", 15.95, DUR, "s5r-door", "door"),   # "Khaana rakh diya hai, beta... jab time mile, kha lena."
]
# whole-panel moves: origin (frame px), scale from, to, ease
MOVE = {
    "a": ((560, 720), 1.00, 1.04, "sine.out"),
    "b": ((760, 980), 1.02, 1.07, "sine.inOut"),
    "c": ((560, 720), 1.04, 1.06, "sine.out"),
    "d": ((760, 800), 1.00, 1.06, "sine.out"),
    "e": ((760, 980), 1.07, 1.10, "none"),
    "f": ((760, 800), 1.06, 1.08, "none"),
    "g": ((480, 1000), 1.00, 1.04, "sine.inOut"),
    "h": ((640, 1300), 1.00, 1.03, "none"),
    "j": ((560, 1300), 1.00, 1.05, "sine.inOut"),
    "k": ((480, 520), 1.00, 1.05, "sine.inOut"),
}
GLOW = {"ots": (380, 1000), "angry": (1080, 860), "glance": (1080, 900), "hand": (640, 1300), "plate": (1080, 760), "door": (760, 1060)}
SAD_FROM = "g"   # cool grade from the spoon shot on
SHOTS_T = [2.75, 3.15, 3.55, 5.55, 8.05, 8.40, 8.72, 9.55]   # game gunfire (scene time); none after 10.1
BEEP = 14.00

def game_html(tag, key):
    return f'''<div class="gwrap" style="-webkit-mask-image:url(assets/img/v8/{PANEL[tag]}-scr.png);mask-image:url(assets/img/v8/{PANEL[tag]}-scr.png)">
    <div class="gscr{' blur' if key == 'door' else ''}" style="transform:{hom(Q[key])}">
      <div class="gpan" id="b-s5-{tag}pan"><img src="assets/img/v8/s5-game.png" alt="" /><div class="flash" id="b-s5-{tag}fl"></div></div>
      <div class="hud">
        <div class="sq">SQUAD: <b>1 LEFT</b></div>
        <div class="mm"><div class="mmz" id="b-s5-{tag}zone"></div><div class="mmw"></div><div class="mmp"></div></div>
        <div class="team"><i class="ok"><u style="width:38%"></u></i><i class="dn"></i><i class="dn"></i><i class="dn"></i></div>
        <div class="ammo">24 <s>| 120</s></div>
        <div class="xh"></div>
        <div class="dmg" id="b-s5-{tag}dmg"></div>
      </div>
    </div>
  </div>'''

PANEL = {}
out = []
for sid, panel, t0, t1, talk, game in SHOTS:
    PANEL[sid] = panel
    s, ox, oy = fit(H[panel])
    body = [f'<img class="panel" src="assets/img/v8/{panel}{"-b" if panel in ("s5r-angry","s5r-ots") else ""}.png" alt="" />']
    if game:
        body.append(f'<div class="hdsp" style="width:1440px;height:{H[panel]}px;transform:translate({-ox:.2f}px,{-oy:.2f}px) scale({s:.6f})">' + game_html(sid, game) + "</div>")
        # the screen's light on the room: a soft glow that flickers with the gunfire / beep
        gx, gy = GLOW[game]
        body.append(f'<div class="sglow" id="b-s5-{sid}gl" style="background:radial-gradient(ellipse 460px 620px at {gx}px {gy}px, rgba(150,200,255,.5) 0%, rgba(150,200,255,0) 100%)"></div>')
    if talk:
        x, y, sz = MOUTH[talk]
        L, T, S = x * s - ox, y * s - oy, sz * s
        for k in range(4):
            body.append(f'<img class="mouth" id="b-s5-{sid}m{k}" src="assets/img/mouths/{talk}/mouth{k}.png" style="left:{L:.1f}px;top:{T:.1f}px;width:{S:.1f}px;height:{S:.1f}px;opacity:{1 if k == 0 else 0}" alt="" />')
    body.append(f'<div class="cool" id="b-s5-{sid}cool"></div><div class="dim" id="b-s5-{sid}dim"></div>')
    out.append(f'<!-- {sid}: {panel} {t0:.2f} to {t1:.2f} -->\n<div class="shot" id="b-s5-{sid}" style="opacity:{1 if sid == "a" else 0}"><div class="kb" id="b-s5-{sid}kb">\n  ' + "\n  ".join(body) + "\n</div></div>")

html = '''<!doctype html>
<html><head><meta charset="UTF-8" /></head><body>
<template>
<style>
@font-face { font-family: "Baloo 2"; font-weight: 800; src: url("assets/fonts/baloo2-latin-800.woff2") format("woff2"); }
[id="b-s5-root"] { position: absolute; inset: 0; }
.stage { position: absolute; inset: 0; overflow: hidden; background: #1A1410; }
.shot { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; }
.kb { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
.kb img.panel { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; display: block; }
.mouth { position: absolute; display: block; }
/* game screen, laid out in the panel's own hd pixels, then scaled to the cover crop */
.hdsp { position: absolute; left: 0; top: 0; transform-origin: 0 0; }
.gwrap { position: absolute; inset: 0; -webkit-mask-size: 100% 100%; mask-size: 100% 100%; }
.gscr { position: absolute; left: 0; top: 0; width: 1600px; height: 1200px; transform-origin: 0 0; overflow: hidden; background: #6FA0D8; }
.gscr.blur { filter: blur(3px); }
.gpan { position: absolute; left: 0; top: 0; width: 2133px; height: 1200px; }
.gpan img { position: absolute; left: 0; top: 0; width: 2133px; height: 1200px; display: block; }
.flash { position: absolute; left: 990px; top: 690px; width: 90px; height: 90px; border-radius: 50%;
  background: radial-gradient(circle, rgba(255,250,210,1) 0%, rgba(255,200,80,.85) 35%, rgba(255,140,30,0) 72%); opacity: 0; }
.hud { position: absolute; inset: 0; font-family: "Baloo 2", "Arial Black", sans-serif; font-weight: 800; color: #fff; }
.sq { position: absolute; left: 470px; top: 46px; padding: 6px 34px 0; height: 128px; line-height: 128px; font-size: 96px; letter-spacing: 2px;
  background: rgba(10,14,20,.62); border-radius: 18px; text-shadow: 0 3px 0 rgba(0,0,0,.6); }
.sq b { color: #FFD43A; }
.mm { position: absolute; left: 1270px; top: 40px; width: 300px; height: 300px; overflow: hidden; border: 6px solid rgba(255,255,255,.85); border-radius: 8px;
  background: radial-gradient(circle at 30% 40%, #8DB35A 0%, #6E9447 45%, #5B7E3C 100%); }
.mmz { position: absolute; left: 160px; top: 150px; width: 280px; height: 280px; margin: -140px 0 0 -140px; border-radius: 50%;
  border: 7px solid #3D8BFF; box-shadow: 0 0 0 600px rgba(40,90,220,.45); }
.mmw { position: absolute; left: 118px; top: 100px; width: 104px; height: 104px; border-radius: 50%; border: 5px solid #fff; }
.mmp { position: absolute; left: 140px; top: 168px; width: 26px; height: 26px; border-radius: 50%; background: #FFD43A; border: 4px solid #111; }
.team { position: absolute; left: 470px; top: 215px; width: 300px; }
.team i { display: block; position: relative; height: 30px; margin-bottom: 16px; background: rgba(10,14,20,.6); border-radius: 6px; }
.team i.ok u { position: absolute; left: 0; top: 0; bottom: 0; background: #E4453A; border-radius: 6px; }
.team i.dn { background: rgba(120,120,120,.55); }
.team i.dn::after { content: ""; position: absolute; left: 124px; top: -8px; width: 46px; height: 46px;
  background: linear-gradient(45deg, transparent 43%, #E4453A 43%, #E4453A 57%, transparent 57%), linear-gradient(-45deg, transparent 43%, #E4453A 43%, #E4453A 57%, transparent 57%); }
.ammo { position: absolute; left: 640px; top: 1030px; font-size: 104px; line-height: 1; text-shadow: 0 4px 0 rgba(0,0,0,.6); }
.ammo s { text-decoration: none; color: rgba(255,255,255,.7); font-size: 70px; }
.xh { position: absolute; left: 790px; top: 590px; width: 40px; height: 40px;
  background: linear-gradient(#fff,#fff) center/6px 40px no-repeat, linear-gradient(#fff,#fff) center/40px 6px no-repeat; opacity: .85; }
.dmg { position: absolute; inset: 0; box-shadow: inset 0 0 160px 50px rgba(230,30,30,.85); opacity: 0; }
.sglow { position: absolute; inset: 0; mix-blend-mode: screen; opacity: 0;
  background: radial-gradient(ellipse 520px 700px at 1080px 900px, rgba(150,200,255,.5) 0%, rgba(150,200,255,0) 100%); }
.cool { position: absolute; inset: 0; background: #2E4A6B; mix-blend-mode: multiply; opacity: 0; }
.dim { position: absolute; inset: 0; background: rgb(12,22,44); opacity: 0; }
.shade { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(20,10,4,.22) 0%, rgba(20,10,4,0) 14%, rgba(20,10,4,0) 78%, rgba(20,10,4,.26) 100%); }
</style>
<div id="b-s5-root" data-composition-id="b-s5" data-width="1080" data-height="1920">
<div class="stage">
''' + "\n".join(out) + '''
<div class="shade"></div>
</div></div>
<script>
window.__timelines = window.__timelines || {};
(function () {
  // generated by video-v9b/s5/make_b_s5.py (edit there). Scene time 0 = reel 61.00, DUR 21.06.
  // voice (scene time, whisper + silencedetect): Mummy "Beta!" 0.0 to 0.47, "Aaj kheer banaun ya gajar ka halwa?" 0.6 to 3.45,
  // "Aaj toh..." 3.8 to 5.06; Beta cuts in 5.06: "Kya hai yaar Mummy!" to 5.96, "Subah se dimaag kha rahi ho!" 6.26 to 7.5,
  // "Jo banana hai bana lo," 7.9 to 8.9, "abhi game chal raha hai!" 9.26 to 10.14; silence 10.18 to 15.98;
  // Mummy "Khaana rakh diya hai, beta..." 15.98 to 17.62, "jab time mile," 18.06 to 19.18, "kha lena." 19.36 to 19.96; hold to 21.06
  const SID = "b-s5", DUR = ''' + str(DUR) + ''';
  const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
  const tl = gsap.timeline({ paused: true });
  const set0 = (el, v) => { gsap.set(el, v); tl.set(el, v, 0); };
  const ST = ''' + json.dumps(ST) + ''';
  // mouth states for one talking shot: the scene's states from t0 to t1, closed outside
  function lipflap(tag, t0, t1) {
    const el = [0, 1, 2, 3].map((k) => P(tag + "m" + k));
    el.forEach((e, k) => set0(e, { opacity: k === 0 ? 1 : 0 }));
    const f0 = Math.round(t0 * 30), f1 = Math.min(ST.length, Math.round(t1 * 30));
    let prev = 0;
    for (let f = f0; f < f1; f++) { const s = ST[f]; if (s === prev) continue; el.forEach((e, k) => tl.set(e, { opacity: k === s ? 1 : 0 }, f / 30)); prev = s; }
    el.forEach((e, k) => tl.set(e, { opacity: k === 0 ? 1 : 0 }, f1 / 30));
  }
  const SHOTS = ''' + json.dumps([[s[0], s[2], s[3], bool(s[4]), bool(s[5])] for s in SHOTS]) + ''';
  const MOVE = ''' + json.dumps(MOVE) + ''';
  const GUN = ''' + json.dumps(SHOTS_T) + ''', BEEP = ''' + str(BEEP) + ''';
  SHOTS.forEach(([s, t0, t1, talk, game], i) => {
    // hard cuts everywhere except a 0.4 s dissolve from the scold into the silent kitchen (sad mode)
    if (i > 0) {
      if (s === "''' + SAD_FROM + '''") { tl.to(P(s), { opacity: 1, duration: 0.01, ease: "none" }, t0); }
      else tl.set(P(s), { opacity: 1 }, t0);
      tl.set(P(SHOTS[i - 1][0]), { opacity: 0 }, t0 + (s === "''' + SAD_FROM + '''" ? 0.01 : 0));
    }
    const [o, a, b, ease] = MOVE[s];
    gsap.set(P(s + "kb"), { transformOrigin: o[0] + "px " + o[1] + "px" }); set0(P(s + "kb"), { scale: a });
    tl.to(P(s + "kb"), { scale: b, duration: t1 - t0, ease: ease }, t0);
    if (talk) lipflap(s, t0, t1);
    if (game) {
      // the game is alive: one continuous slow pan by scene time (so every cut-in agrees), the blue zone closes in
      set0(P(s + "pan"), { x: -60 }); tl.to(P(s + "pan"), { x: -320, duration: DUR, ease: "none" }, 0);
      set0(P(s + "zone"), { scale: 1.0 }); tl.to(P(s + "zone"), { scale: 0.62, duration: DUR, ease: "none" }, 0);
      set0(P(s + "fl"), { opacity: 0 }); set0(P(s + "gl"), { opacity: 0.55 });
      GUN.forEach((g) => { tl.set(P(s + "fl"), { opacity: 1 }, g); tl.set(P(s + "fl"), { opacity: 0 }, g + 0.07);
        tl.set(P(s + "gl"), { opacity: 0.85 }, g); tl.to(P(s + "gl"), { opacity: 0.55, duration: 0.18, ease: "none" }, g + 0.03); });
      // the beep: the screen pulses red (zone damage), pulling him back
      set0(P(s + "dmg"), { opacity: 0 });
      tl.to(P(s + "dmg"), { opacity: 1, duration: 0.08, ease: "none" }, BEEP); tl.to(P(s + "dmg"), { opacity: 0, duration: 0.4, ease: "sine.out" }, BEEP + 0.12);
      tl.to(P(s + "dmg"), { opacity: 0.8, duration: 0.08, ease: "none" }, BEEP + 0.25); tl.to(P(s + "dmg"), { opacity: 0, duration: 0.4, ease: "sine.out" }, BEEP + 0.37);
    }
    // cool, darker grade from the silent kitchen on (sad mode); the spoon shot eases into it
    // one set per layer (two tl.set calls at time 0 on one element raced on seek and left shot j ungraded
    // except for one frame at 15.80); shot j is graded from its first frame
    let coolV = 0, dimV = 0;
    if (s === "j") { coolV = 0.30; dimV = 0.16; }
    else if (s !== "''' + SAD_FROM + '''" && t0 > 10.2) coolV = 0.16;
    set0(P(s + "cool"), { opacity: coolV }); set0(P(s + "dim"), { opacity: dimV });
    if (s === "''' + SAD_FROM + '''") { tl.to(P(s + "cool"), { opacity: 0.30, duration: 2.5, ease: "sine.inOut" }, t0); tl.to(P(s + "dim"), { opacity: 0.16, duration: 2.5, ease: "sine.inOut" }, t0); }
  });
  tl.set({}, {}, DUR);
  window.__timelines[SID] = tl;
})();
</script>
</template></body></html>
'''
(ROOT / "video/compositions/b-s5.html").write_text(html)
(ROOT / "video/specs/b-s5.json").write_text(json.dumps({"duration": DUR}) + "\n")
print("wrote b-s5.html", len(html))
