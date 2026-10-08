# Generates video/compositions/s5.html AND video-p2/s5/foley-v3.txt (part 2, S5 v3: the DOCTOR.md rebuild, 12 shots,
# 22.00 s; the card-making gets its time). v2 stays rebuildable with make_s5.py (it writes the same s5.html).
#   python3 video-p2/s5/make_s5v3.py      (--dur, --lead, --start <shot>, --times)
# Audio APPROVED (unchanged): media/voice/s5/v2/approved/s5-audio.mp3 (14.76 s) at LEAD 1.30. File times (measured):
#   BETA "Mummy ka birthday hai," 0.27-1.42, "ek ghanta bacha hai..." 1.71-2.68, "ye dekho," 2.91-3.36, "mere paas bas
#   ye hai." 3.66-4.90, "Kya banaun?" 5.20-5.59; CHATGPT "Shaadi card ka safed hissa lo," 6.46-8.25, "aur bachpan wali
#   wahi drawing phir se banao." 8.59-10.88, "Perfect nahi chahiye..." 11.21-12.16, "wahi is card ki jaan hogi." 12.48-14.07.
# Sad block warming to hope from "wahi is card ki jaan" (13.78). Sine easing, no pops, no sticker. Every shot moves
# (whole-panel push); pose changes are drawn panels or baked card states, hard swaps; nothing cut out of a panel moves.
# Panels: make_art_v3.py (copies, bakes card faces, writes labelled placeholders for missing art).
import json, math, subprocess, sys
from array import array
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from p2lib import fit, glow, matrix3d, quad_frame, BASE_CSS, FW, FH, frame_db, frame_db2, gate_flap, gate_flap2, gate_flap3

SID = "s5"
IMG = ROOT / "video/assets/img/p2"
ART = ROOT / "media/art"
VOICE = ROOT / "media/voice/s5/v2/approved/s5-audio-v3b.wav"
# V3B (2026-10-08, Sourabh, version 3b): ChatGPT's closing "Perfect nahi chahiye..." removed: the v3b take cut at 11.00 (in the clean silence
# after "...phir se banao." ends 10.90; "Perfect" starts 11.21), a 50 ms fade 10.95 to 11.00 (cut_voice_v3.py). cam3 (under that
# phrase) goes; l2 (his smile) gets 1.05 s; S5 -1.20 s. V3=0: v3b as before.
import os as _os
V3S5 = _os.environ.get("V3B") == "1" and _os.environ.get("V3") == "1" and _os.environ.get("FILLER") == "1"   # (v3b: V3B=1)
if V3S5: VOICE = HERE / "s5-audio-v3-noperfect.wav"   # v3b: the approved take cut at 12.24 (splice_voice_v3b.py): "wahi is card ki jaan hogi" removed
LEAD = 1.30

def opt(name, fallback):   # an optional panel (small-fix sheet / the BR spare): used when its art exists
    return name if (ART / f"{name}-hd.png").exists() else fallback

# (shot, panel, start, end) in SCENE time: DOCTOR.md (f) shot list
SHOTS = [
    # v3c (2026-10-07, headphones fixed): band behind his neck, hands on the cups (0.00) -> cups lifted to his cheeks (0.50)
    # -> fully ON, hands leaving (1.00), hard pose swaps on one push; the cut to whisper on his first word (1.57)
    ("hp",   "p2s5-hpon",      0.00,  1.55),   # 1 the headphones go on (three drawn poses)
    ("w1",   "p2s5-whisper",   1.55,  4.15),   # 2 "Mummy ka birthday hai, ek ghanta bacha hai..."
    ("cam1", "p2s5-pov-hand",  4.15,  6.40),   # 3 POV, his hand holds the phone: "ye dekho...", the feed pans card -> pens -> old card
    ("w2",   opt("p2s5-whisper-plead", "p2s5-whisper"), 6.40, 7.55),   # 4 "Kya banaun?"
    ("l1",   "p2s5-listen2",   7.55,  9.75),   # 5 "Shaadi card ka safed hissa lo": listening hard, eyes to the wedding card
    ("cam2", "p2s5-pov-hand",  9.75, 12.40),   # 6 "aur bachpan wali wahi drawing...": the feed moves from the cream page to the OLD CARD
    # v3b (2026-10-07): ChatGPT's line ends on "Perfect nahi chahiye..." (speech to 13.46); "wahi is card ki jaan hogi"
    # removed, so everything from shot 7's end moves up 0.90 s; the card-making beats keep their lengths
    ("cam3", "p2s5-pov-hand", 12.40, 13.85),   # 7 "Perfect nahi chahiye...": in on the boy and Mummy; the orb drops to the bottom edge
    ("l2",   opt("p2s5-listen2-smile", "p2s5-listen2"), 13.85, 14.65),   # 8 no line now: the smile lands, a breath, he reaches for the scissors
    ("cut",  "p2s5-cut2",      14.65, 16.15),  # 9 scissors mid-cut in the cream page
    ("da",   "p2s5-draw-a-0",  16.15, 17.85),  # 10 yellow pen: sun; + heart at 17.00
    ("db",   "p2s5-draw-b-0",  17.85, 19.05),  # 11 pink pen: + boy; + Mummy at 18.30; the lettering last at 18.70
    ("side", "p2s5-side2",     19.05, 21.10),  # 12 side by side, his fingertips letting go; hold
]
# v3 tight (2026-10-08, version four, TRIM-10S #12/#13): the montage cut 1.50 -> 1.10, da 1.70 -> 1.30 (the heart 0.85 in,
# as before), side 2.05 -> 1.45; db keeps its 1.20 and its beats; foley follows its shot. S5_TIGHT=0 = v3c exactly.
import os
TIGHT = os.environ.get("S5_TIGHT", "1") == "1"
NEWD = {"cut": 1.10, "da": 1.30, "side": 1.45} if TIGHT else {}
# FILLER-CUT.md #8, #9 (version five, FILLER=1): headphones 1.55 -> 1.15 (all three poses: 0.50/1.00 -> 0.38/0.75), the voice and
# every time to the montage -0.40 (SH); the scissors shot dropped (l2 cuts to da, the cut-out window already in the card)
FILLER = os.environ.get("FILLER") == "1" and TIGHT
if FILLER: NEWD.update({"hp": 1.15, "cut": 0})
if FILLER and V3S5: NEWD.update({"cam3": 0, "l2": 1.05})
# V3D (2026-10-08, Sourabh): the headphones-on shot (three poses) goes; S5 opens on him already wearing them, whispering
# (the whisper panel, his mouth set), 0.30 s before his first word: the voice and every later time -26 frames (0.8667 s)
V3D = _os.environ.get('V3D') == '1' and V3S5
D3 = 26 / 30 if V3D else 0.0
if V3D: NEWD.update({"hp": 0, "w1": round(2.60 + 1.15 - D3, 4)})   # w1 opens S5
def SH(t): return round(t - 0.40 - D3, 4) if FILLER and t >= 1.0 else t   # the voice region (1.55 to 14.65) and the cups moment move -0.40   # side 1.45 (not 1.40): keeps S5 on whole frames (19.70 = 591)
_old = {s: (a, b) for s, _, a, b in SHOTS}
def _remap(rows):
    out, t = [], rows[0][2]
    for s_, p_, a, b in rows:
        d = NEWD.get(s_, round(b - a, 2))
        if d == 0: continue   # dropped
        out.append((s_, p_, round(t, 2), round(t + d, 2))); t += d
    return out
SHOTS = _remap(SHOTS)
def MAP(t):   # an old (v3c) time inside a shot -> the same beat in the new shot (offset kept, clipped to the new length)
    for s_, a, b in ((x[0], x[2], x[3]) for x in SHOTS):
        a0, b0 = _old[s_]
        if FILLER and s_ not in ("da", "db", "side"): continue   # (voice region: SH)
        if a0 - 1e-6 <= t < b0 + 1e-6: return round(min(a + (t - a0), b - 0.05), 2)
    return t
START = {s: a for s, _, a, _ in SHOTS}
END_ = {s: b for s, _, _, b in SHOTS}
DUR = SHOTS[-1][3]
POV = {s for s in ("cam1", "cam2", "cam3") if s in START}   # (V3: no cam3)
if FILLER: LEAD = SH(LEAD)   # 1.30 -> 0.90
SWAP = {"hp": [("p2s5-hpon-lift", 0.38 if FILLER else 0.50), ("p2s5-hpon-on", 0.75 if FILLER else 1.00)], "da": [("p2s5-draw-a-1", MAP(17.00))],
        "db": [("p2s5-draw-b-1", MAP(18.30)), ("p2s5-draw-b-2", MAP(18.70))]}   # + Mummy 19.20; the lettering LAST, its own beat 19.60
WHISPER = {"w1", "w2"}
# measured (frame px, after the cover fit, on the wall, window and door): hpon-lift's room sits 15 px left, 4 px low of
# hpon's; hpon-on lines up (err 9.4 at 0, 0). Whole panel, never part of it.
POSE_XY = {"p2s5-hpon-lift": (15, -4)}

# camera: (scale from, to, view centre in PANEL px). Character panels <= 1.08. View centres of the new panels: centred
# guesses until the art lands (then on his face / the action).
CAM = {"hp": (1.03, 1.06, (720, 900)), "w1": (1.03, 1.06, (700, 950)), "w2": (1.06, 1.08, (750, 950)),   # measured on the landed art
       "l1": (1.03, 1.06, (720, 950)), "l2": (1.06, 1.08, (720, 950)),
       "cam1": (1.00, 1.03, (648, 1240)), "cam2": (1.00, 1.03, (648, 1240)), "cam3": (1.02, 1.05, (648, 1240)),
       "cut": (1.00, 1.04, (820, 1150)), "da": (1.00, 1.04, (760, 1500)), "db": (1.03, 1.06, (760, 1500)), "side": (1.00, 1.05, (700, 1430))}
COOL = {"hp": .22, "w1": .22, "w2": .22, "l1": .22, "l2": .22, "cam1": .12, "cam2": .12, "cam3": .12, "cut": .08, "da": .08, "db": .08, "side": .06}

# lip flap: whisper only (states.json = scripts/lipflap.py on the approved mp3 cut at file 6.10, capped at 2)
ST = json.load(open(HERE / "states.json"))["states"]
FACE = (610, 790, 380)                                   # media/art/mouths/p2s5-whisper/box.json crop box, hd px

# ---- POV: our voice-mode screen (580 x 1180 units) warped onto the phone screen drawn in p2s5-pov-hand
POV_SCREEN = [(424, 800), (872, 800), (872, 1684), (424, 1684)]   # hd px [TL TR BR BL], measured on p2s5-pov-hand
SCR_W, SCR_H = 580, 1180
# the feed = p2s5-camfeed (baked, cel style). Keys: (time, focus u, focus v, zoom) in FRACTIONS of the feed, the focus
# put at the screen point ANCHOR (above the orb). Clamped so no edge shows. Wedding card top, pens left, old card lower right.
ANCHOR = (290, 500)
FEED = {
    "cam1": [(4.15, 0.49, 0.33, 1.45), (5.30, 0.21, 0.65, 1.45), (6.40, 0.75, 0.67, 1.42)],   # wedding card -> pens -> old card (re-measured)
    "cam2": [(9.75, 0.49, 0.34, 1.45), (12.40, 0.75, 0.67, 1.50)],                          # cream page -> old card (the instruction)
    "cam3": [(12.40, 0.75, 0.67, 1.50), (14.20, 0.75, 0.68, 1.65)],                         # in on the boy and Mummy
}
FEED = {k: [(SH(r[0]),) + tuple(r[1:]) for r in v] for k, v in FEED.items()}
FEED = {k: v for k, v in FEED.items() if k in START}   # (V3: no cam3)
ORB_DOWN = 0.45                                          # cam3: the orb shrinks to the bottom edge over its first 0.45 s

def png_size(p):
    import struct
    d = open(p, "rb").read(24); return struct.unpack(">II", d[16:24])

def feed_xy(u, v, z):
    fw, fh = png_size(IMG / "p2s5-camfeed.png"); cover = max(SCR_W / fw, SCR_H / fh); S = cover * z
    x = min(0, max(SCR_W - fw * S, ANCHOR[0] - u * fw * S)); y = min(0, max(SCR_H - fh * S, ANCHOR[1] - v * fh * S))
    return round(x, 1), round(y, 1), round(S, 4)

def voice_env():   # voice loudness per frame (30 fps, scene time), 0..1, for the orb and the listen glow
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(VOICE), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    a = array("h"); a.frombytes(raw); hop = 16000 // 30; out = {}
    for f in range(0, int(14.76 * 30)):   # (the v3b file is 12.24 s: the loop stops at its end)
        seg = a[f * hop:(f + 1) * hop]
        if not seg: break
        db = 20 * math.log10(math.sqrt(sum(x * x for x in seg) / len(seg)) / 32768 + 1e-9)
        out[f] = max(0.0, min(1.0, (db + 48) / 30))
    sm, prev = {}, 0.0
    for f in sorted(out):
        v = out[f]; prev = v if v > prev else prev * 0.72 + v * 0.28; sm[f] = round(prev, 3)
    return [(round(f / 30 + LEAD, 3), v) for f, v in sm.items()]

def img(src, extra=""):
    return f'<img class="panel" src="assets/img/p2/{src}.png" alt=""{extra} />'

def panel_h(panel): return png_size(IMG / f"{panel}.png")[1]

def view(panel, s, c):
    h = panel_h(panel); sc, ox, oy = fit(h)
    X, Y = c[0] * sc - ox, c[1] * sc - oy
    x = min(0, max(FW - FW * s, FW / 2 - s * X)); y = min(0, max(FH - FH * s, FH / 2 - s * Y))
    return round(x, 1), round(y, 1)

def mouths(sid, panel):
    s, ox, oy = fit(panel_h(panel)); x, y, sz = FACE
    L, T, S = x * s - ox, y * s - oy, sz * s
    return "".join(f'<img class="mouth" id="s5-{sid}m{k}" src="assets/img/mouths/p2s5-whisper/mouth{k}.png" style="left:{L:.1f}px;top:{T:.1f}px;width:{S:.1f}px;height:{S:.1f}px;opacity:{1 if k == 0 else 0}" alt="" />' for k in range(4))

LISTEN_GLOW = [(720, 900, 200, 190, "185,210,255", .14, False), (860, 1480, 170, 120, "185,210,255", .20, False)]   # face, phone (listen2)
CAM_ICON = ('<svg viewBox="0 0 60 60" width="62" height="62"><rect x="8" y="18" width="34" height="26" rx="6" fill="#E8ECF5"/>'
            '<path d="M42 27 L54 20 L54 42 L42 35 Z" fill="#E8ECF5"/></svg>')
X_ICON = ('<svg viewBox="0 0 60 60" width="60" height="60"><path d="M18 18 L42 42 M42 18 L18 42" stroke="#E8ECF5" '
          'stroke-width="5" stroke-linecap="round"/></svg>')

def screen_ui(sid, panel):
    q = quad_frame(panel_h(panel), POV_SCREEN)
    return (f'<div class="pscr" style="transform:{matrix3d(SCR_W, SCR_H, q)}">'
            f'<img class="feed" id="s5-{sid}feed" src="assets/img/p2/p2s5-camfeed.png" alt="" />'
            f'<div class="pshade"></div><div class="pname">ChatGPT</div><div class="plive"><i></i>Camera</div>'
            f'<div class="orbw" id="s5-{sid}orbw"><div class="orbglow" id="s5-{sid}orbglow"></div><div class="orb" id="s5-{sid}orb"></div></div>'
            f'<div class="pbtn pb1">{CAM_ICON}</div><div class="pbtn pb2">{X_ICON}</div></div>'
            f'<div class="glow" style="background:radial-gradient(ellipse 360px 520px at {sum(p[0] for p in q) / 4:.0f}px {sum(p[1] for p in q) / 4:.0f}px, rgba(150,185,255,.16) 0%, rgba(150,185,255,0) 100%)"></div>')

def build():
    shots = []
    for sid, panel, t0, t1 in SHOTS:
        h = panel_h(panel); body = [img(panel)]
        if sid in POV: body.append(screen_ui(sid, panel))
        if sid in WHISPER: body.append(mouths(sid, panel))
        for k, (two, _) in enumerate(SWAP.get(sid, [])):
            dx, dy = POSE_XY.get(two, (0, 0))   # a whole-panel shift that lands the redrawn room on the base pose's room
            body.append(f'<div id="s5-{sid}two{k}" style="position:absolute;inset:0;opacity:0;transform:translate({dx}px,{dy}px)">{img(two)}</div>')
        if sid in ("l1", "l2"): body.append(f'<div class="glow" id="s5-{sid}glow" style="background:{glow(h, LISTEN_GLOW)};opacity:.35"></div>')
        if COOL[sid]: body.append(f'<div class="cool" style="opacity:{COOL[sid]}"></div>')
        body.append('<div class="vig"></div>')
        shots.append(f'<!-- {sid}: {panel} {t0:.2f} to {t1:.2f} -->\n<div class="shot" id="s5-{sid}" style="opacity:{1 if sid == SHOTS[0][0] else 0}"><div class="kb" id="s5-{sid}kb">\n  '
                     + "\n  ".join(body) + "\n</div></div>")
    move = []
    for sid, panel, t0, t1 in SHOTS:
        a, b, c = CAM[sid]; xa, ya = view(panel, a, c); xb, yb = view(panel, b, c)
        move.append(f'  gsap.set(P("{sid}kb"), {{ transformOrigin: "0px 0px" }}); set0(P("{sid}kb"), {{ scale: {a:.2f}, x: {xa}, y: {ya} }});')
        move.append(f'  tl.to(P("{sid}kb"), {{ scale: {b:.2f}, x: {xb}, y: {yb}, duration: {t1 - t0:.2f}, ease: "sine.inOut" }}, {t0:.2f});')
    feed = []
    for sid, keys in FEED.items():   # the feed is a picture inside the phone screen, not a camera on a character panel
        x, y, S = feed_xy(*keys[0][1:])
        feed.append(f'  gsap.set(P("{sid}feed"), {{ transformOrigin: "0px 0px" }}); set0(P("{sid}feed"), {{ scale: {S}, x: {x}, y: {y} }}); /* framing-ok */')
        for (ta, *_), (tb, u, v, z) in zip(keys[:-1], keys[1:]):
            x, y, S = feed_xy(u, v, z)
            feed.append(f'  tl.to(P("{sid}feed"), {{ scale: {S}, x: {x}, y: {y}, duration: {tb - ta:.2f}, ease: "sine.inOut" }}, {ta:.2f}); /* framing-ok */')
    flaps = []
    for sid in ("w1", "w2"):
        t0, t1 = START[sid], END_[sid]
        f0, f1 = max(0, round((t0 - LEAD) * 30)), round((t1 - LEAD) * 30)
        lead0 = [0] * max(0, round((LEAD - t0) * 30))
        st_ = (lead0 + ST[f0:f1])[:round((t1 - t0) * 30)]
        if _os.environ.get("V3B") == "1" and V3S5:   # V3B: his whisper flap gated on his real voice (no breath opens the mouth)
            vdb = frame_db(VOICE); en = [vdb[f] if 0 <= f < len(vdb) else None for f in (round((t0 + k / 30 - LEAD) * 30) for k in range(len(st_)))]
            if _os.environ.get('V3D') == '1':   # v3d: word-smooth
                vdb2 = frame_db2(VOICE); en2 = [vdb2[f] if 0 <= f < len(vdb2) else None for f in (round((t0 + k / 30 - LEAD) * 30) for k in range(len(st_)))]
                st_ = gate_flap3(st_, en2)[0]
            else: st_ = gate_flap2(st_, en)[0] if _os.environ.get('GATE2') == '1' else gate_flap(st_, en)   # v3c: the stricter rule
        flaps.append([sid, t0, st_])
    env = voice_env(); GPT0 = LEAD + 6.30
    ORBJS = (f'  set0(P("cam3orbw"), {{ y: 0, scale: 1 }}); tl.to(P("cam3orbw"), {{ y: 250, scale: 0.55, duration: {ORB_DOWN}, ease: "sine.inOut" }}, {START["cam3"]});') if "cam3" in START else ""
    orbs = {sid: [(t, v if t >= GPT0 else round(v * 0.3, 3)) for t, v in env if START[sid] <= t < END_[sid]] for sid in POV}
    lgl = {sid: [(t, v) for t, v in env if START[sid] <= t < END_[sid]] for sid in ("l1", "l2")}
    shots_js = [[sid, t0, t1] for sid, _, t0, t1 in SHOTS]

    JS = f'''window.__timelines = window.__timelines || {{}};
(function () {{
  // generated by video-p2/s5/make_s5v3.py (edit there). S5 v3, {DUR} s; S5 0.00 = the end of S4; the approved voice at {LEAD} s.
  const SID = "{SID}", DUR = {DUR};
  const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
  const tl = gsap.timeline({{ paused: true }});
  const set0 = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};

  // ---- hard cuts
  const SHOTS = {json.dumps(shots_js)};
  SHOTS.forEach(([s, t0], i) => {{ set0(P(s), {{ opacity: i === 0 ? 1 : 0 }}); if (i > 0) {{ tl.set(P(SHOTS[i - 1][0]), {{ opacity: 0 }}, t0); tl.set(P(s), {{ opacity: 1 }}, t0); }} }});

  // ---- one slow whole-panel move per shot (character panels <= 1.08)
{chr(10).join(move)}

  // ---- drawn poses and baked card states: hard swaps on the same push (cups on; + heart; + Mummy)
  {json.dumps([[s + "two" + str(k), t] for s, v in SWAP.items() for k, (_, t) in enumerate(v)])}.forEach(([n, t]) => {{ set0(P(n), {{ opacity: 0 }}); tl.set(P(n), {{ opacity: 1 }}, t); }});

  // ---- lip flap: his whisper only (small shapes, capped at 2)
  const FLAPS = {json.dumps(flaps)};
  FLAPS.forEach(([s, t0, st]) => {{
    const el = [0, 1, 2, 3].map((k) => P(s + "m" + k));
    el.forEach((e, k) => set0(e, {{ opacity: k === 0 ? 1 : 0 }}));
    let prev = 0;
    st.forEach((v, f) => {{ if (v === prev) return; el.forEach((e, k) => tl.set(e, {{ opacity: k === v ? 1 : 0 }}, t0 + f / 30)); prev = v; }});
    el.forEach((e, k) => tl.set(e, {{ opacity: k === 0 ? 1 : 0 }}, t0 + st.length / 30));
  }});

  // ---- POV: the live camera feed drifts inside the screen in his hand
{chr(10).join(feed)}
  const ORBS = {json.dumps(orbs)};
  Object.entries(ORBS).forEach(([s, env]) => {{
    set0(P(s + "orb"), {{ scale: 0.92 }}); set0(P(s + "orbglow"), {{ opacity: 0.35, scale: 0.9 }});
    env.forEach(([t, v]) => {{ tl.to(P(s + "orb"), {{ scale: 0.92 + 0.2 * v, duration: 1 / 30, ease: "none" }}, t); tl.to(P(s + "orbglow"), {{ opacity: 0.35 + 0.6 * v, scale: 0.9 + 0.3 * v, duration: 1 / 30, ease: "none" }}, t); }});
  }});
  // cam3: the orb (and its glow) drops to the bottom edge, small, so nothing sits over the drawing
{ORBJS}

  // ---- listen: the phone's light on his face and hands follows the voice in his ears
  Object.entries({json.dumps(lgl)}).forEach(([s, env]) => {{ set0(P(s + "glow"), {{ opacity: 0.35 }}); env.forEach(([t, v]) => tl.to(P(s + "glow"), {{ opacity: 0.35 + 0.65 * v, duration: 1 / 30, ease: "none" }}, t)); }});

  tl.set({{}}, {{}}, DUR);
  window.__timelines[SID] = tl;
}})();'''

    html = f'''<!doctype html>
<html><head><meta charset="UTF-8" /></head><body>
<template>
<style>
[id="s5-root"] {{ position: absolute; inset: 0; }}
{BASE_CSS}
@font-face {{ font-family: "Baloo 2"; font-weight: 600; src: url("assets/fonts/baloo2-latin-600.woff2") format("woff2"); }}
.mouth {{ position: absolute; display: block; }}
.pscr {{ position: absolute; left: 0; top: 0; width: {SCR_W}px; height: {SCR_H}px; transform-origin: 0 0; border-radius: 56px; overflow: hidden; background: #0C0F18; }}
.feed {{ position: absolute; left: 0; top: 0; display: block; max-width: none; }}
.pshade {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(8,10,18,.62) 0%, rgba(8,10,18,0) 15%, rgba(8,10,18,0) 56%, rgba(8,10,18,.72) 78%, rgba(8,10,18,.86) 100%); }}
.pname {{ position: absolute; top: 64px; left: 0; right: 0; text-align: center; font-family: "Baloo 2", sans-serif; font-weight: 600; font-size: 42px; color: #E8ECF5; letter-spacing: .5px; text-shadow: 0 2px 10px rgba(0,0,0,.5); }}
.plive {{ position: absolute; top: 124px; left: 0; right: 0; text-align: center; font-family: "Baloo 2", sans-serif; font-weight: 600; font-size: 26px; color: #E8ECF5; opacity: .85; }}
.plive i {{ display: inline-block; width: 13px; height: 13px; border-radius: 50%; background: #FF5A5A; margin-right: 10px; vertical-align: 1px; }}
.orbw {{ position: absolute; left: 0; top: 0; width: {SCR_W}px; height: {SCR_H}px; transform-origin: 290px 865px; }}
.orb {{ position: absolute; left: 215px; top: 790px; width: 150px; height: 150px; border-radius: 50%;
  background: radial-gradient(circle at 40% 34%, #FFFFFF 0%, #D6E8FF 26%, #8DBBFF 58%, #3E70E0 100%); }}
.orbglow {{ position: absolute; left: 140px; top: 715px; width: 300px; height: 300px; border-radius: 50%; mix-blend-mode: screen;
  background: radial-gradient(circle, rgba(130,175,255,.55) 0%, rgba(130,175,255,.18) 45%, rgba(130,175,255,0) 70%); }}
.pbtn {{ position: absolute; bottom: 70px; width: 116px; height: 116px; border-radius: 50%; background: rgba(35,38,47,.92); display: flex; align-items: center; justify-content: center; }}
.pb1 {{ left: 110px; }} .pb2 {{ right: 110px; }}
</style>
<div id="s5-root" data-composition-id="s5" data-width="1080" data-height="1920">
<div class="stage">
{chr(10).join(shots)}
</div></div>
<script>
{JS}
</script>
</template></body></html>
'''
    out = ROOT / "video/compositions/s5.html"
    out.write_text(html)
    print("wrote", out.relative_to(ROOT), len(html), "bytes;", sum(len(f[2]) for f in flaps), "flap frames")

# ---- foley-v3.txt (cue format of mix_v3.sh: time file gain [src_start src_dur] [filter]). Doctor targets are FINAL peaks
# (mix-nomusic-v3.wav): snips -24, rustle -34, pen squeaks -32, cloth breath -36; all high-passed 200 Hz above the strings.
S3_CLOCK_G = 0.0105
CLOCK_G = round(S3_CLOCK_G / 2, 4)
CUPS_ON = 0.75 if FILLER else 1.00
if V3D: CUPS_ON = 0.0
S5S = "video-p2/s5/sfx"
FOLEY = [  # (time, file, gain, extra, note)
    (-1.0 if V3D else CUPS_ON, "P1/media/sfx/swish-soft.mp3", 0.03, "0 0.15 hp1000", "the headphone cups go ON (pose 3 at 1.00)"),
    (SH(4.18), f"{S5S}/ui-tick.wav", 1.0, "", "the camera opens (a tiny UI tick)"),
    (MAP(14.80), f"{S5S}/scissors.wav", 1.05, "0 0.14 hp200", "snip 1 (-24)"),
    (MAP(15.35) if not TIGHT else round(START.get("cut", 0) + 0.55, 2), f"{S5S}/scissors.wav", 1.05, "0.28 0.115 hp200", "snip 2 (-24)"),
    (MAP(15.80) if not TIGHT else round(START.get("cut", 0) + 0.95, 2), "P1/media/sfx/paper-rustle.mp3", 0.0126, "0 0.25 hp200", "the piece comes free (-34)"),
    (MAP(16.20), f"{S5S}/pen-squeak.wav", 1.26, "0 0.235 hp200", "felt tip: the sun (-32)"),
    (MAP(17.05), f"{S5S}/pen-squeak.wav", 1.26, "0 0.235 hp200", "felt tip: the heart (-32)"),
    (MAP(17.90), f"{S5S}/pen-squeak.wav", 1.26, "0 0.235 hp200", "felt tip: the boy (-32)"),
    (MAP(18.32), f"{S5S}/pen-squeak.wav", 1.26, "0 0.235 hp200", "felt tip: Mummy (-32)"),
    (MAP(18.72), f"{S5S}/pen-squeak.wav", 1.26, "0 0.235 hp200", "felt tip: the lettering, last (-32)"),
    (MAP(19.30), "P1/media/sfx/swish-soft.mp3", 0.0071, "0 0.40 hp200", "a breath out, as cloth (-36)"),
]

if FILLER: FOLEY = [r for r in FOLEY if "scissors" not in r[1] and "comes free" not in r[4]]   # the cut shot is gone
def write_foley():
    sys.path.insert(0, str(HERE.parent)); import bedpos
    d3 = bedpos.s3_dur(); d4 = bedpos.S4_DUR
    k = math.ceil(d3 + d4 - 0.25 - 1e-6); t = round(0.25 + k - (d3 + d4), 2)
    L = ["# GENERATED by make_s5v3.py (edit FOLEY there). Part 2 S5 v3 foley: time file gain [src_start src_dur] [filter]",
         "# (scene time; P1 = part 1 project dir; filter: a number = low-pass Hz, hpN = high-pass, lpN = low-pass).",
         f"# Hall clock through his shut door (S3 {d3:.2f} + S4 {d4:.2f} s grid), gain {CLOCK_G}, lp 1.2 kHz; from {CUPS_ON} s (cups on) lp 700, x0.6"]
    while t < DUR - 0.05:
        on = t >= CUPS_ON
        L.append(f"{t:<6.2f} P1/media/sfx/clock-tick.mp3 {round(CLOCK_G * (0.6 if on else 1), 4)} {'0.40' if k % 2 == 0 else '0.90'} 0.30 {700 if on else 1200}")
        t = round(t + 1, 2); k += 1
    for tt, f, g, ex, note in FOLEY:
        if tt < 0: continue   # (V3D: the cups-on sound goes with the headphones shot)
        L.append(f"# {note}"); L.append(f"{tt:<6.2f} {f} {g} {ex}".rstrip())
    (HERE / "foley-v3.txt").write_text("\n".join(L) + "\n")

if __name__ == "__main__":
    if "--dur" in sys.argv: print(f"{DUR:.2f}")
    elif "--lead" in sys.argv: print(f"{LEAD:.2f}")
    elif "--start" in sys.argv: print(f"{START[sys.argv[sys.argv.index('--start') + 1]]:.2f}")
    elif "--times" in sys.argv: print(json.dumps({"start": START, "end": END_, "dur": DUR, "lead": LEAD}))
    else: build(); write_foley(); print("wrote foley-v3.txt;", " ".join(f"{s_}:{a_:.2f}" for s_, _, a_, _ in SHOTS), "end", DUR)
