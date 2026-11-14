#!/usr/bin/env python3
"""End card v2 (Sourabh's notes 2026-11-15): run after `tools/to_wide.py s8` and `new/derived/b4/patch.py`.
Puts the regret plate under the card (s8 only; b-s7 keeps s7b-guilt2) and replaces the old 9:16 card (Baloo, centred,
wrapped at 1.15) with a native 1920x1080 block on the left: Fraunces question, two ask pills, the part 2 line and a
red "Subscribe karo" pill. Ids s8-q, s8-cm, s8-sh, s8-p2, s8-fw stay, so the scene's timeline is unchanged.
  python3 new/derived/b4/endcard.py              patch video/wide/s8.html
  python3 new/derived/b4/endcard.py --preview P  write a standalone still page on plate P (scratch layout check)
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); COPY = os.path.abspath(os.path.join(HERE, "../../.."))
E = json.load(open(f"{HERE}/endcard_data.json")) if os.path.exists(f"{HERE}/endcard_data.json") else {}

FONT = "assets/fonts/fraunces-var.ttf"
CSS = """
@font-face { font-family: "Fraunces"; src: url("%s") format("truetype"); font-weight: 100 900; }
/* end card v2: one block on the left, native 1920x1080 px, 8 px grid, left edge x 136 */
.ec { position: absolute; left: 136px; top: 0; height: 1080px; width: 900px; display: flex; flex-direction: column;
  justify-content: center; align-items: flex-start; font-family: "Fraunces", Georgia, serif; color: #FFF1E2;
  font-variation-settings: "SOFT" 100, "WONK" 0; pointer-events: none; }
.ec-q { font-size: 104px; line-height: 1.0; font-weight: 640; letter-spacing: -0.012em; word-spacing: 0.06em; font-optical-sizing: auto;
  text-shadow: 0 4px 32px rgba(3,4,10,.75), 0 1px 3px rgba(3,4,10,.6); margin: 0 0 64px; }
.ec-row { display: flex; align-items: center; gap: 20px; font-size: 42px; line-height: 1; font-weight: 500; color: #F4E4D2;
  text-shadow: 0 2px 14px rgba(3,4,10,.7); }
.ec-pill { padding: 18px 34px 18px 22px; border-radius: 999px; background: rgba(14,16,30,.52);
  box-shadow: inset 0 0 0 2px rgba(255,236,214,.20); margin-bottom: 18px; }
.ec-pill + .ec-row:not(.ec-pill) { margin-top: 30px; }
.ec-ic { width: 48px; height: 48px; flex: none; }
.ec-ic path, .ec-ic circle { fill: none; stroke: #F2B66D; stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round; }
.ec-p2 { font-size: 38px; color: rgba(244,228,210,.88); padding-left: 22px; }
.ec-p2 .ec-ic { width: 44px; height: 44px; }
.ec-sub { margin-top: 22px; display: flex; align-items: center; gap: 18px; padding: 22px 46px 22px 34px; border-radius: 999px;
  background: #FF0033; color: #FFFFFF; font-size: 50px; line-height: 1; font-weight: 700; letter-spacing: -0.005em;
  box-shadow: 0 10px 34px rgba(255,0,51,.30), 0 2px 6px rgba(0,0,0,.35), inset 0 1px 0 rgba(255,255,255,.18); }
.ec-sub svg { width: 48px; height: 48px; flex: none; }
""" % FONT

IC_COMMENT = '<svg class="ec-ic" viewBox="0 0 48 48"><path d="M10 9 H38 A5 5 0 0 1 43 14 V30 A5 5 0 0 1 38 35 H22 L13 42 V35 H10 A5 5 0 0 1 5 30 V14 A5 5 0 0 1 10 9 Z"/><path d="M14 19 H34 M14 26 H27"/></svg>'
IC_SEND = '<svg class="ec-ic" viewBox="0 0 48 48"><path d="M27 10 L42 23 L27 36 V28 C17 28 10 31 6 39 C7 27 13 19 27 18 Z"/></svg>'
IC_CLOCK = '<svg class="ec-ic" viewBox="0 0 48 48"><circle cx="24" cy="25" r="17"/><path d="M24 15 V25 L31 30"/></svg>'
IC_BELL = ('<svg viewBox="0 0 48 48"><path fill="#fff" d="M24 5 C25.7 5 27 6.3 27 8 V9.2 C32.8 10.6 36.5 15.6 36.5 21.6 V30 L40.5 35 '
           'V37 H7.5 V35 L11.5 30 V21.6 C11.5 15.6 15.2 10.6 21 9.2 V8 C21 6.3 22.3 5 24 5 Z"/>'
           '<path fill="#fff" d="M19 39.5 H29 C28.6 42.3 26.5 44 24 44 C21.5 44 19.4 42.3 19 39.5 Z"/></svg>')
HTML = f"""<div class="ec">
  <div class="ec-q" id="s8-q">Aap Sourabh hote<br />toh kya karte?</div>
  <div class="ec-row ec-pill" id="s8-cm">{IC_COMMENT}<span>Comment karo</span></div>
  <div class="ec-row ec-pill" id="s8-sh">{IC_SEND}<span>Us bhai ya behen ko bhejo</span></div>
  <div class="ec-row ec-p2" id="s8-p2">{IC_CLOCK}<span>Part 2 jald aa raha hai</span></div>
  <div class="ec-sub" id="s8-fw">{IC_BELL}<span>Subscribe karo</span></div>
</div>"""

def sub(t, old, new, label, count=1):
    if old not in t: sys.exit(f"endcard miss: {label}: {old[:80]}")
    return t.replace(old, new, count)

def patch(t):
    # 1. the plate under the card: regret, face visible (s8 only)
    if E.get("plate", True):
        t = sub(t, 'src="assets/new/w/s7b-guilt2.png"', 'src="assets/new/w/endcard-regret.png"', "plate")
    if E.get("screen") == "drawn":       # the dead game is drawn into the plate: drop the screen overlay
        t = re.sub(r'<div class="wol" data-wol="gukb\.o1".*?</div></div></div>\n', "", t, count=1, flags=re.S) if 'data-wol="gukb.o1"' in t else t
    elif E.get("screen"):
        t = sub(t, "s7b-guilt2-scr.png", "endcard-regret-scr.png", "mask", count=2)
        t = re.sub(r'(<div class="gscr" style="width:2133px;transform:)matrix3d\([^)]*\)', r"\1" + E["screen"]["matrix"], t, count=1)
    t = t.replace("<!-- 3. him, head bowed, hands in his hair;", "<!-- 3. him, regret, face to camera (endcard-regret);", 1)
    t = re.sub(r"\n  <!-- s7b-guilt2 is 1440x2598[^\n]*-->", "", t, count=1)
    if E.get("origin"):
        t = sub(t, '"s8-gukb":{"p":[0.8,0.8,760,-150],"origin":[1350,380]', '"s8-gukb":{"p":[0.8,0.8,760,-150],"origin":%s' % json.dumps(E["origin"]).replace(" ", ""), "origin")
    # 2. the card: old css rules out, new css in; old wrapped card divs out, new block in
    t = re.sub(r"/\* the end card: Hinglish only.*?\.fw span \{[^}]*\}\n", CSS.lstrip("\n"), t, count=1, flags=re.S)
    t, n = re.subn(r'<div class="wol" data-wol="q".*?data-wol="fw"[^\n]*\n', HTML + "\n", t, count=1, flags=re.S)
    if n != 1 or ".ec-q" not in t: sys.exit("endcard miss: card block")
    return t

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--preview":
        plate = os.path.abspath(sys.argv[2]); out = sys.argv[3]
        grad = "linear-gradient(90deg, rgba(5,6,14,.66) 0%, rgba(5,6,14,.58) 46%, rgba(5,6,14,0) 72%)"
        page = (f'<!doctype html><html><head><meta charset="utf-8"><base href="file://{COPY}/video/"><style>html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:#000}}'
                f'{CSS}</style></head><body><img src="file://{plate}" style="position:absolute;inset:0;width:1920px;height:1080px;object-fit:cover">'
                f'<div style="position:absolute;inset:0;background:{grad}"></div>{HTML}</body></html>')
        open(out, "w").write(page); print(out); sys.exit()
    p = f"{COPY}/video/wide/s8.html"
    t = patch(open(p).read()); open(p, "w").write(t); print("endcard patched s8")
