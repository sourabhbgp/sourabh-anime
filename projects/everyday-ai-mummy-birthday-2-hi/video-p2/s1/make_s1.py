# Generates video/compositions/s1.html (part 2, S1: 11:06 pm, her room, the call). Run from anywhere:
#   python3 video-p2/s1/make_s1.py        (P2 project root = two levels up from this file)
# Spec: video-p2/s1/STORYBOARD.md. All shot times, panels, moves, mouth boxes and glows live in the tables below;
# the HTML is written out in full (no DOM built at runtime). Phase 2 (new art): drop the panels into
# video/assets/img/p2/ under the same names, fill PANEL_H, FACE, ORIGIN, GLOW, DRIFT for them, re-run.
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
# v12 HOOK REWORK (Sourabh, 2026-10-07; script-roman.txt "S1 v12 HOOK REWORK"): cold open MID-CALL, no ring, no music.
# The approved mp3 (s1-audio.mp3, take 7) is used in TWO untouched slices, both cut inside digital zero (mix.sh asserts it):
#   A = mp3 0.28 to 9.00 at scene 0 (Neha 01 "Mummy, sach sach batao..." from scene 0.22; Mummy 02 "Haan... haan, kiya na!" 5.50 to 8.38)
#   B = mp3 14.30 to the end at scene BACK + 0.15 (Neha 04 "Pakka?..." and Mummy 05 "Arre, busy hoga...")
# Dropped (the v12 block's CUT list): the lock-screen opening, the ring, the call screen, the tap, "Hello... haan beti,
# bolo." (00-hello.wav) and Mummy 03 "Subah subah, sabse pehle." (mp3 12.32 to 14.07), and the hall walk-away.
A0, A1, B0 = 0.28, 9.00, 14.28     # mp3 slice edges (all inside digital zero; a lone 1-LSB sample sits at 14.335)
HALL_AT = 8.70                      # cut to him outside her door, hand raised (he heard her lie)
FREEZE_AT = 9.50                    # FREEZE: the split frame (her lie smile | him in the hall), silent
BARS0 = TITLE0 = FREEZE_AT          # bars and PART 2 come in together (as v10/v11)
NARR_AT = round(FREEZE_AT + 0.16, 2)   # narr.wav (speech 0.34 to 4.66 in the file): speech 10.00 to 14.32
RESTART = round(NARR_AT + 4.66 + 0.50, 2)   # 14.82: 0.50 s of silence after the narrator, then the title fades, bars out
BACK_AT = round(RESTART + 0.55, 2)  # 15.37: back in her room
OFF_A = -A0                         # scene = mp3 + OFF_A (slice A)
OFF_B = round(BACK_AT + 0.15 - B0, 2)   # 1.22: scene = mp3 + OFF_B (slice B)
B_AT = round(B0 + OFF_B, 2)         # 15.52: slice B starts ("Pakka" from 15.64)
DUR = 29.70                         # 891 frames
ST0 = json.load(open(HERE / "states.json"))["states"]   # her voice only (Neha muted), 30 fps, ORIGINAL mp3 time
def st_at(t):   # mouth state at scene time t (slice A, the silent middle, slice B)
    m = t - OFF_A if t < A1 + OFF_A else (t - OFF_B if t >= B_AT else None)
    if m is None: return 0
    i = round(m * 30); return ST0[i] if 0 <= i < len(ST0) else 0
ST = [st_at(f / 30) for f in range(round(DUR * 30) + 1)]   # SCENE time from here on
LEAD = 0.0                          # (v11 compatibility: ST is in scene time now)
json.dump({"DUR": DUR, "A0": A0, "A1": A1, "B0": B0, "OFF_B": OFF_B, "HALL_AT": HALL_AT, "FREEZE_AT": FREEZE_AT, "NARR_AT": NARR_AT,
           "RESTART": RESTART, "BACK_AT": BACK_AT}, open(HERE / "times.json", "w"), indent=1)

# panel heights (all 1440 wide). Placeholders are 1440 x 2560 until the art lands.
PANEL_H = {
    "p1/s6a-thumb": 2606, "p1/s6a-bed-sad": 2555, "p1/s6a-bed": 2555, "p2/p2s1-phone-ins": 2598, "p1/s1a-twirl": 2562, "p1/s1b-two": 2577, "p1/s5r-angry-b": 2552, "p1/s5r-door": 2601, "p1/hk-grip": 2568,
    "p1/hk-open": 2568, "p1/hk-floor": 2571,
    "p2/p2s1-a-talk": 2552, "p2/p2s1-b-talk": 2557, "p2/p2s1-c-talk": 2595, "p2/p2s1-c-drop": 2595, "p2/p2s1-a-talk2": 2552, "p2/p2s1-b-talk2": 2557, "p2/p2s1-c-talk2": 2595, "p2/p2s1-c-drop2": 2595,
    "p2/p2s1-pillow": 2601, "p2/p2s1-a-talk3": 2552, "p2/p2s1-b-talk3": 2557, "p2/p2s1-prep-fall": 2557, "p2/p2s1-hall-up2": 2557, "p2/p2s1-knock-close": 2569, "p2/p2s1-hall-turn": 2569, "p2/p2s1-hall-walk": 2603, "p2/p2s1-hall-up": 2557, "p2/p2s1-hall-down": 2557,
}
PLACEHOLDER = set()   # all art in (2026-10-05)

def fit(h):  # object-fit: cover of a 1440 x h panel into 1080 x 1920 (scale, x crop, y crop)
    s = max(1080 / 1440, 1920 / h)
    return s, (1440 * s - 1080) / 2, (h * s - 1920) / 2

# mouth boxes in HD panel px (x, y = top-left of the square face box given to align_mouths.py crop, size).
# PLACEHOLDER boxes until the art and its mouth grids exist (phase 2: the numbers from align_mouths.py).
FACE = {   # media/art/ART-MAP.md mouth table (align_mouths.py crop boxes)
    "p2s1-a-talk": (230, 740, 380),
    "p2s1-b-talk": (300, 840, 340),
    "p2s1-c-talk": (580, 690, 340),
    # talk2 (lie-face redo, 2026-10-05): same crop boxes, so the overlay boxes and ORIGIN are unchanged
    "p2s1-a-talk2": (230, 740, 380), "p2s1-b-talk2": (300, 840, 340), "p2s1-c-talk2": (580, 690, 340),
    "p2s1-a-talk3": (230, 740, 380), "p2s1-b-talk3": (300, 840, 340),   # v7 lie faces (same crop boxes)
}

# shots: id, panel, start, end (SCENE time), mouth set or None, lip flap ("her" = states.json, "hold" = mouth0 only)
B = lambda t: round(t + 2.80 + OFF_B, 2)   # slice B shot times: v11 spliced-voice time + 2.80 = mp3 time, + OFF_B = scene time
SHOTS = [
    ("o1", "p2/p2s1-c-drop2",  0.00, 2.30,  None, None),              # COLD OPEN mid-call: her tired, sad face in the dark, phone lit (the drawn no-smile face); Neha "Mummy, sach sach batao..."
    ("o2", "p2/p2s1-b-talk3",  2.30, 5.20,  "p2s1-b-talk3", "hold"),   # closer, eyes down: "...Bhaiya ne aaj aapko wish kiya ya nahi?", the pause
    ("c", "p2/p2s1-a-talk3",   5.20, HALL_AT, "p2s1-a-talk3", "her"),  # the forced smile: "Haan... haan, kiya na!" (5.50 to 8.38)
    ("sp", "p2/p2s1-hall-up2", HALL_AT, BACK_AT, None, None),          # him outside her door, hand raised; FREEZE 9.50 on the SPLIT (her | him), PART 2, narrator
    ("h", "p2/p2s1-a-talk3",   BACK_AT, B(12.60), "p2s1-a-talk3", "hold"),   # her room: Neha "Pakka?..."; her mouth closed
    ("hc", "p2/p2s1-hall-up2", B(12.60), B(13.80), None, None),        # CUTAWAY: him at her door, listening
    ("h2", "p2/p2s1-a-talk3",  B(13.80), B(14.65), "p2s1-a-talk3", "hold"),
    ("j", "p2/p2s1-c-talk2",   B(14.65), B(22.45), "p2s1-c-talk2", "her"),   # 05 "Arre, busy hoga..."; the smile drops at DROP_AT, 0.80 hold
    ("k", "p2/p2s1-pillow",    B(22.45), B(23.45), None, None),        # phone face down on the pillow, HOLD 1.00
    ("m", "p2/p2s1-hall-up2",  B(23.45), DUR, None, None),             # the hall: hand still raised, mid, down (into S2: his walk)
]
XF = {}                            # every cut is hard
DROP_AT = B(21.65)                 # 25.67: p2s1-c-drop2 hard-swaps in on the same .kb
FLAP_END = {"j": DROP_AT}          # c-talk flaps until the smile drop
CHEEK = False
K_AT = SHOTS[[s[0] for s in SHOTS].index("k")][2]
M_AT = SHOTS[[s[0] for s in SHOTS].index("m")][2]
HALL_MID, HALL_DOWN = round(M_AT + 0.60, 2), round(M_AT + 1.20, 2)   # up2 -> mid -> down2 (hard pose swaps, one push)
SPLIT_X = 170                      # his half: the hall panel slides right so his face (frame x about 640) sits near x 810
PREP = []

# whole-panel moves: transform origin (frame px), scale from, to, ease. Every scale <= 1.10 (check_framing.py).
ORIGIN = {   # faces from the mouth boxes: a (315, 700), b (352, 758), c (562, 632); hall face (640, 570)
    "p": (200, 980), "x": (600, 736), "hu": (640, 640), "kc": (760, 500), "u": (600, 640), "pr": (352, 758), "a": (600, 640), "hh": (315, 700), "a3": (600, 640),
    "hc": (640, 640), "h2": (315, 700), "m4": (560, 760), "m5": (450, 820), "b": (60, 300), "c": (315, 700),
    "g": (352, 758), "h": (315, 700), "i": (352, 758), "j": (562, 632), "k": (470, 1000), "m": (640, 640),
    "o1": (562, 632), "o2": (352, 758),
}
DRIFT = {"x": (-14, 0), "i": (10, 0), "q": (36, 0)}   # q: pans from her toward him on the sofa (left margin at 1.03 to 1.08 about x 1000 is 30 to 80 px)   # px over the shot; i: 10 px toward her face (she sits left of centre)

# glows on present-time shots (frame px, before the push): phone amber on her face and hands; None = waiting for art
GLOW = {
    "pr": "radial-gradient(ellipse 260px 240px at 360px 760px, rgba(255,176,102,.14) 0%, rgba(255,160,90,.05) 55%, rgba(255,150,80,0) 100%), radial-gradient(ellipse 200px 170px at 480px 1060px, rgba(255,190,125,.16) 0%, rgba(255,175,110,0) 100%)",
    "h2": "radial-gradient(ellipse 260px 240px at 330px 720px, rgba(255,176,102,.16) 0%, rgba(255,160,90,.06) 55%, rgba(255,150,80,0) 100%), radial-gradient(ellipse 180px 160px at 460px 860px, rgba(255,190,125,.14) 0%, rgba(255,175,110,0) 100%)",
    "y": "radial-gradient(ellipse 400px 370px at 200px 960px, rgba(255,176,102,.18) 0%, rgba(255,160,90,.08) 40%, rgba(255,150,80,.03) 72%, rgba(255,150,80,0) 100%), radial-gradient(ellipse 230px 230px at 115px 1060px, rgba(255,190,125,.15) 0%, rgba(255,175,110,0) 100%)",
    "hh": "radial-gradient(ellipse 260px 240px at 330px 720px, rgba(255,176,102,.16) 0%, rgba(255,160,90,.06) 55%, rgba(255,150,80,0) 100%), radial-gradient(ellipse 180px 160px at 460px 860px, rgba(255,190,125,.14) 0%, rgba(255,175,110,0) 100%)",
    "s": "radial-gradient(ellipse 260px 240px at 360px 760px, rgba(255,176,102,.14) 0%, rgba(255,160,90,.05) 55%, rgba(255,150,80,0) 100%), radial-gradient(ellipse 200px 170px at 480px 1060px, rgba(255,190,125,.16) 0%, rgba(255,175,110,0) 100%)",
    "w": "radial-gradient(ellipse 400px 370px at 200px 960px, rgba(255,176,102,.18) 0%, rgba(255,160,90,.08) 40%, rgba(255,150,80,.03) 72%, rgba(255,150,80,0) 100%)",
    "p": "radial-gradient(ellipse 400px 370px at 200px 960px, rgba(255,176,102,.18) 0%, rgba(255,160,90,.08) 40%, rgba(255,150,80,.03) 72%, rgba(255,150,80,0) 100%), radial-gradient(ellipse 230px 230px at 115px 1060px, rgba(255,190,125,.15) 0%, rgba(255,175,110,0) 100%)",
    "b": "radial-gradient(ellipse 280px 260px at 565px 680px, rgba(255,176,102,.16) 0%, rgba(255,160,90,.06) 55%, rgba(255,150,80,0) 100%), radial-gradient(ellipse 200px 160px at 585px 930px, rgba(255,190,125,.14) 0%, rgba(255,175,110,0) 100%)",
    # the art already draws the phone light on her; ours is a soft steady lift on the face and hands (no white halo)
    "c": "radial-gradient(ellipse 260px 240px at 330px 720px, rgba(255,176,102,.16) 0%, rgba(255,160,90,.06) 55%, rgba(255,150,80,0) 100%), radial-gradient(ellipse 180px 160px at 460px 860px, rgba(255,190,125,.14) 0%, rgba(255,175,110,0) 100%)",
    "h": "radial-gradient(ellipse 260px 240px at 330px 720px, rgba(255,176,102,.16) 0%, rgba(255,160,90,.06) 55%, rgba(255,150,80,0) 100%), radial-gradient(ellipse 180px 160px at 460px 860px, rgba(255,190,125,.14) 0%, rgba(255,175,110,0) 100%)",
    "g": "radial-gradient(ellipse 260px 240px at 360px 760px, rgba(255,176,102,.14) 0%, rgba(255,160,90,.05) 55%, rgba(255,150,80,0) 100%), radial-gradient(ellipse 200px 170px at 480px 1060px, rgba(255,190,125,.16) 0%, rgba(255,175,110,0) 100%)",
    "i": "radial-gradient(ellipse 260px 240px at 360px 760px, rgba(255,176,102,.14) 0%, rgba(255,160,90,.05) 55%, rgba(255,150,80,0) 100%), radial-gradient(ellipse 200px 170px at 480px 1060px, rgba(255,190,125,.16) 0%, rgba(255,175,110,0) 100%)",
    "j": "radial-gradient(ellipse 280px 260px at 565px 680px, rgba(255,176,102,.16) 0%, rgba(255,160,90,.06) 55%, rgba(255,150,80,0) 100%), radial-gradient(ellipse 200px 160px at 585px 930px, rgba(255,190,125,.14) 0%, rgba(255,175,110,0) 100%)",
}
GLOW["o1"], GLOW["o2"] = GLOW["b"], GLOW["g"]
PILLOW_GLOW = "radial-gradient(ellipse 330px 250px at 470px 1010px, rgba(255,170,90,.30) 0%, rgba(255,150,70,.10) 60%, rgba(255,150,70,0) 100%)"   # fades 25.95 + 0.6
# the drawn glow at the phone edges is dimmed by a darker copy of the panel, masked to the phone, fading in with it
PILLOW_DIM = "radial-gradient(ellipse 360px 300px at 470px 1010px, #000 55%, rgba(0,0,0,0) 100%)"
DOOR_GLOW = "radial-gradient(ellipse 200px 70px at 835px 1345px, rgba(255,170,80,.30) 0%, rgba(255,160,70,0) 100%)"   # the warm line under her door, steady
# night grade (present time): cool blue multiply + vignette; the art is already night, so it is light
GRADE = {"hu": 0.0, "kc": 0.0, "pr": 0.10, "hc": 0.0, "h2": 0.10, "m4": 0.0, "m5": 0.0, "x": 0.0, "y": 0.0, "u": 0.0, "a3": 0.0, "s": 0.10, "hh": 0.10, "w": 0.0, "l": 0.0, "p": 0.0, "a": 0.0, "b": 0.10, "c": 0.10, "g": 0.10, "h": 0.10, "i": 0.10, "j": 0.10, "k": 0.10, "m": 0.0, "o1": 0.10, "o2": 0.10}   # cool multiply; a, b as part 1 S6

PHOTO = "assets/img/p1/s6-photo.png"

def img(src, extra=""):
    return f'<img class="panel" src="assets/img/{src}.png" alt=""{extra} />'

def mouths(sid, panel_key, tag, only0=False):
    s, ox, oy = fit(PANEL_H[panel_key])
    if tag == "s1a-twirl":
        L, T, S = 405.0, 246.8, 300.0                       # part 1 S1 numbers (same panel, same cover crop)
    elif tag == "s5r-angry":
        L, T, S = 630.3, 677.1, 255.8                       # part 1 S5 numbers (s5r-angry-b keeps the mouth area)
    else:
        x, y, sz = FACE[tag]; L, T, S = x * s - ox, y * s - oy, sz * s
    ks = [0] if only0 else [0, 1, 2, 3]
    return "".join(f'<img class="mouth" id="s1-{sid}m{k}" src="assets/img/mouths/{tag}/mouth{k}.png" style="left:{L:.1f}px;top:{T:.1f}px;width:{S:.1f}px;height:{S:.1f}px;opacity:{1 if k == 0 else 0}" alt="" />' for k in ks)

# ---- shot 1: our call UI on the s6a-thumb screen (virtual screen 800 x 1680, part 1 S6 quad), thumb in front
LOCK_UI = f'''<div class="lock" id="s1-alock">
    <img class="wp" src="{PHOTO}" alt="" />
    <div class="tint"></div>
    <svg class="lk" viewBox="0 0 40 52"><rect x="4" y="22" width="32" height="26" rx="6" fill="#fff"/><path d="M11 22 V15 A9 9 0 0 1 29 15 V22" stroke="#fff" stroke-width="5" fill="none"/></svg>
    <div class="tm">11:06</div>
    <div class="inc" id="s1-ain">
      <div class="isub">Incoming call</div>
      <div class="crow">
        <div class="cbtn end"><svg viewBox="0 0 64 64"><path d="M8 36 C20 24 44 24 56 36 L52 44 L42 40 L41 33 C35 31 29 31 23 33 L22 40 L12 44 Z" fill="#fff"/></svg></div>
        <div class="cbtn ans" id="s1-aans"><i class="rip" id="s1-arip"></i><svg viewBox="0 0 64 64"><path d="M8 36 C20 24 44 24 56 36 L52 44 L42 40 L41 33 C35 31 29 31 23 33 L22 40 L12 44 Z" fill="#fff" transform="rotate(-135 32 34)"/></svg></div>
        <div class="cbtn"><svg viewBox="0 0 64 64"><path d="M10 14 H54 A4 4 0 0 1 58 18 V42 A4 4 0 0 1 54 46 H26 L14 56 V46 H10 A4 4 0 0 1 6 42 V18 A4 4 0 0 1 10 14 Z" fill="#fff"/></svg></div>
      </div>
    </div>
  </div>'''

def ids(html, pre):   # copy of a UI block with every s1- id prefixed (one id per shot)
    return re.sub(r'id="s1-(\w+)"', lambda m: f'id="s1-{pre}{m.group(1)}"', html)
BLOOM = '<div class="glow" id="s1-{}bloom" style="opacity:0;background:radial-gradient(ellipse 300px 460px at 640px 640px, rgba(255,236,200,.55) 0%, rgba(255,214,160,.18) 55%, rgba(255,200,140,0) 100%)"></div>'
# shot x: our lock screen warped onto the phone in p2s1-phone-ins (screen quad in hd px), clipped by its screen mask (thumb in front)
def homog(dst, w=800, h=1680):
    src = [(0, 0), (w, 0), (w, h), (0, h)]; A = []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y, u]); A.append([0, 0, 0, x, y, 1, -v * x, -v * y, v])
    M = [r[:8] + [r[8]] for r in A]   # Gauss-Jordan on the 8 x 9 system (no numpy in the system python)
    for c in range(8):
        piv = max(range(c, 8), key=lambda r: abs(M[r][c])); M[c], M[piv] = M[piv], M[c]
        M[c] = [v / M[c][c] for v in M[c]]
        for r in range(8):
            if r != c: M[r] = [a - M[r][c] * b for a, b in zip(M[r], M[c])]
    h = [M[r][8] for r in range(8)] + [1.0]; H = [h[0:3], h[3:6], h[6:9]]
    m = [H[0][0], H[1][0], 0, H[2][0], H[0][1], H[1][1], 0, H[2][1], 0, 0, 1, 0, H[0][2], H[1][2], 0, H[2][2]]
    return "matrix3d(" + ",".join(f"{v:.9g}" for v in m) + ")"
XQ = [(650, 528), (1086, 568), (922, 1444), (466, 1402)]   # a little outside the screen; the mask clips it
LOCK_X = ids(LOCK_UI.split('<div class="inc"')[0] + '</div>', "x")
# v10 (Sourabh, 2026-10-06 night): the class 2 photo is ONLY the lock screen in the opening (shot x). When Neha calls, her
# phone shows a plain dark call screen: just "Neha" and the buttons (our own design). The answer button stays at the
# middle slot (x 325, y 895), where the drawn thumb in s6a-thumb-front rests.
ANS_SVG = '<svg viewBox="0 0 64 64"><path d="M8 36 C20 24 44 24 56 36 L52 44 L42 40 L41 33 C35 31 29 31 23 33 L22 40 L12 44 Z" fill="#fff" transform="rotate(-135 32 34)"/></svg>'
END_SVG = '<svg viewBox="0 0 64 64"><path d="M8 36 C20 24 44 24 56 36 L52 44 L42 40 L41 33 C35 31 29 31 23 33 L22 40 L12 44 Z" fill="#fff"/></svg>'
INC_UI = f'''<div class="lock" id="s1-alock" style="background:#17121F">
    <div class="pbg"></div>
    <div class="inc" id="s1-ain" style="top:0;background:none">
      <div class="iname" style="top:430px">Neha</div>
      <div class="crow" style="top:895px">
        <div class="cbtn end">{END_SVG}</div>
        <div class="cbtn ans" id="s1-aans"><i class="rip" id="s1-arip"></i>{ANS_SVG}</div>
      </div>
    </div>
  </div>'''
LOCK_U = '<div class="scr ui">' + ids(INC_UI, "u") + '</div>' + BLOOM.format("u")   # her room: Neha calling

CALL_UI = f'''<div class="scr ui">{INC_UI}<div class="call" id="s1-acall" style="opacity:0">
    <div class="pbg"></div>
    <div class="ctop"></div><div class="cbot"></div>
    <div class="cname" id="s1-aname">Neha</div>
    <div class="ctime"><span id="s1-t4">0:00</span><span id="s1-t5" style="opacity:0">0:01</span><span id="s1-t6" style="opacity:0">0:02</span></div>
    <div class="crow">
      <div class="cbtn"><svg viewBox="0 0 64 64"><rect x="24" y="8" width="16" height="30" rx="8" fill="#fff"/><path d="M16 30 A16 16 0 0 0 48 30" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M32 46 V56 M24 56 H40" stroke="#fff" stroke-width="4" stroke-linecap="round"/></svg></div>
      <div class="cbtn spk"><svg viewBox="0 0 64 64"><path d="M10 25 H20 L33 14 V50 L20 39 H10 Z" fill="#fff"/><path d="M40 24 A11 11 0 0 1 40 40" stroke="#fff" stroke-width="4.5" fill="none" stroke-linecap="round"/><path d="M45 17 A20 20 0 0 1 45 47" stroke="#fff" stroke-width="4.5" fill="none" stroke-linecap="round"/></svg><div class="spon" id="s1-spon"><svg viewBox="0 0 64 64"><path d="M10 25 H20 L33 14 V50 L20 39 H10 Z" fill="#2A2233"/><path d="M40 24 A11 11 0 0 1 40 40" stroke="#2A2233" stroke-width="4.5" fill="none" stroke-linecap="round"/><path d="M45 17 A20 20 0 0 1 45 47" stroke="#2A2233" stroke-width="4.5" fill="none" stroke-linecap="round"/></svg></div></div>
      <div class="cbtn end"><svg viewBox="0 0 64 64"><path d="M8 36 C20 24 44 24 56 36 L52 44 L42 40 L41 33 C35 31 29 31 23 33 L22 40 L12 44 Z" fill="#fff"/></svg></div>
    </div>
  </div></div>'''

html_shots = []
def split_html():   # v12 FREEZE: one shot; the hall panel full frame from HALL_AT, at FREEZE_AT her half wipes in from the left
    hall = "\n    ".join([img("p2/p2s1-hall-up2"), f'<div class="glow" style="background:{DOOR_GLOW}"></div>', '<div class="vig"></div>'])
    her = "\n    ".join([img("p2/p2s1-a-talk3"), mouths("spm", "p2/p2s1-a-talk3", "p2s1-a-talk3", only0=True),
                         '<div style="position:absolute;inset:0;mix-blend-mode:multiply;background:rgb(178,214,255)"></div>',
                         f'<div class="glow" style="background:{GLOW["c"]}"></div>', '<div class="cool" style="opacity:0.10"></div><div class="vig"></div>'])
    return f'''<div id="s1-spf" style="position:absolute;inset:0">
  <div class="kb" id="s1-sphkb">
    {hall}
  </div>
  <div id="s1-spm" style="position:absolute;inset:0;clip-path:inset(0% 100% 0% 0%)"><div class="kb" id="s1-spmkb">
    {her}
  </div></div>
  <div id="s1-spd" style="position:absolute;top:0;left:0;width:10px;height:1920px;margin-left:-5px;background:linear-gradient(90deg,#05060A 0%,#0B0C14 40%,#2A2230 50%,#0B0C14 60%,#05060A 100%);opacity:0"></div>
  </div>
  <div id="s1-spfv" style="position:absolute;inset:0;opacity:0;background:radial-gradient(ellipse 620px 1000px at 50% 45%, rgba(0,0,0,0) 45%, rgba(0,0,0,.45) 100%)"></div>'''

for sid, panel, t0, t1, tag, flap in SHOTS:
    if sid == "sp":
        html_shots.append(f'<!-- sp: split freeze (p2s1-hall-up2 | p2s1-a-talk3) {t0:.2f} to {t1:.2f} -->\n<div class="shot" id="s1-sp" style="opacity:0">' + split_html() + '</div>')
        continue
    body = [img(panel, ' id="s1-kcimg"' if sid == "kc" else "")]
    if sid == "pr":   # the slow preparation: face-only edits of b-talk2 over prep-fall, each dissolving in over 0.3 s
        for pid, pimg, _ in PREP: body.append(img("p2/" + pimg, f' id="s1-{pid}" style="opacity:0"'))
    if sid == "kc":   # freeze vignette (the warm line under the door stays warm)
        body.append('<div id="s1-kcfv" style="position:absolute;inset:0;opacity:0;background:radial-gradient(ellipse 620px 1000px at 50% 45%, rgba(0,0,0,0) 45%, rgba(0,0,0,.45) 100%)"></div>')
        body.append('<div class="glow" style="background:radial-gradient(ellipse 330px 70px at 600px 1800px, rgba(255,170,80,.28) 0%, rgba(255,160,70,0) 100%)"></div>')
    if sid in ("hu", "hc"):
        body.append(f'<div class="glow" style="background:{DOOR_GLOW}"></div>')
    if sid == "w":   # the ringing phone light pulsing on her face and hands, in time with the ring
        body.append('<div class="glow" id="s1-wring" style="opacity:0;background:radial-gradient(ellipse 330px 300px at 120px 1010px, rgba(255,214,160,.42) 0%, rgba(255,190,130,.16) 50%, rgba(255,180,120,0) 100%)"></div>')
    if sid == "w":   # freeze vignette (the warm ring light and glows sit outside the filtered panel, so they stay in colour)
        body.append('<div id="s1-wfv" style="position:absolute;inset:0;opacity:0;background:radial-gradient(ellipse 620px 1000px at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,.45) 100%)"></div>')
    if sid == "x":
        s_, ox_, oy_ = fit(PANEL_H[panel])
        body.append(f'<div class="hdsp" style="width:1440px;height:{PANEL_H[panel]}px;transform:translate({-ox_:.2f}px,{-oy_:.2f}px) scale({s_:.6f})"><div class="gwrap" style="-webkit-mask-image:url(assets/img/p2/p2s1-phone-ins-scr.png);mask-image:url(assets/img/p2/p2s1-phone-ins-scr.png)"><div class="scr ui" style="transform:{homog(XQ)}">{LOCK_X}</div></div></div>')
        body.append('<div class="glow" style="background:radial-gradient(ellipse 260px 220px at 330px 1060px, rgba(255,200,140,.22) 0%, rgba(255,190,130,0) 100%)"></div>')
    if sid == "u":
        body.append(LOCK_U); body.append(img("p1/s6a-thumb-front"))
        body.append('<div style="position:absolute;inset:0;mix-blend-mode:soft-light;background:radial-gradient(ellipse 380px 520px at 700px 900px, rgba(255,190,120,.7) 0%, rgba(255,190,120,0) 100%)"></div>')
    if sid == "a3":
        body.append(CALL_A3); body.append(img("p1/s6a-thumb-front"))
        body.append('<div style="position:absolute;inset:0;mix-blend-mode:soft-light;background:radial-gradient(ellipse 380px 520px at 700px 900px, rgba(255,190,120,.7) 0%, rgba(255,190,120,0) 100%)"></div>')
    if sid == "a":
        body.append(CALL_UI)
        body.append(img("p1/s6a-thumb-front"))
        body.append('<div id="s1-aglow" style="position:absolute;inset:0;mix-blend-mode:soft-light;background:radial-gradient(ellipse 380px 520px at 700px 900px, rgba(255,190,120,.7) 0%, rgba(255,190,120,0) 100%)"></div>')
    if tag:
        body.append(mouths(sid, panel, tag, only0=(flap == "hold")))
    if sid == "j":
        body.append(img("p2/p2s1-c-drop2", ' id="s1-jdrop" style="opacity:0"'))
        if CHEEK: body.append('<div id="s1-jcheek" style="position:absolute;inset:0;opacity:0;background:radial-gradient(ellipse 42px 32px at 490px 686px, rgba(232,128,66,.32) 0%, rgba(232,128,66,.16) 55%, rgba(232,128,66,0) 100%), radial-gradient(ellipse 40px 32px at 612px 672px, rgba(236,132,68,.32) 0%, rgba(236,132,68,.16) 55%, rgba(236,132,68,0) 100%)"></div>')   # review 2: flush softened about 30 percent
    if sid == "m":
        body.append(img("p2/p2s1-hall-mid", ' id="s1-mmid" style="opacity:0"'))
        body.append(img("p2/p2s1-hall-down2", ' id="s1-mdown" style="opacity:0"'))
        if DOOR_GLOW: body.append(f'<div class="glow" style="background:{DOOR_GLOW}"></div>')
    if sid == "k" and PILLOW_GLOW:
        body.append(f'<div class="glow" id="s1-kglow" style="background:{PILLOW_GLOW}"></div>')
        body.append(img("p2/p2s1-pillow", f' id="s1-kdim" style="opacity:0;filter:brightness(.5) saturate(.7);-webkit-mask-image:{PILLOW_DIM};mask-image:{PILLOW_DIM}"'))
    if sid in ("p", "y", "w"):   # review 1: the art's phone bloom read near-white; tint it amber and take it down
        body.append('<div style="position:absolute;inset:0;mix-blend-mode:multiply;background:radial-gradient(ellipse 230px 210px at 70px 1070px, rgba(226,150,92,1) 0%, rgba(240,186,140,1) 45%, rgba(255,255,255,1) 100%)"></div>')
    if sid in ("c", "h", "h2", "hh"):   # polish: a-talk came out warmer and brighter than the bed shot and b-talk; match their night grade
        body.append('<div style="position:absolute;inset:0;mix-blend-mode:multiply;background:rgb(178,214,255)"></div>')
    if GLOW.get(sid):
        body.append(f'<div class="glow" style="background:{GLOW[sid]}"></div>')
    if sid == "t":
        pass
    else:
        body.append((f'<div class="cool" style="opacity:{GRADE[sid]}"></div>' if GRADE.get(sid) else "") + '<div class="vig"></div>')
    ph = " placeholder" if panel in PLACEHOLDER else ""
    html_shots.append(f'<!-- {sid}: {panel}{ph} {t0:.2f} to {t1:.2f} -->\n<div class="shot" id="s1-{sid}" style="opacity:{1 if sid == "a" else 0}"><div class="kb" id="s1-{sid}kb">\n  '
                      + "\n  ".join(body) + "\n</div></div>")

# timeline data
shots_js = [[sid, t0, t1] for sid, _, t0, t1, _, _ in SHOTS]
moves = {
    # id: (scale from, scale to, ease); all <= 1.10
    "p": (1.03, 1.065, "sine.inOut"), "x": (1.03, 1.065, "sine.inOut"), "hu": (1.03, 1.06, "sine.inOut"), "kc": (1.04, 1.07, "none"),
    "u": (1.06, 1.08, "sine.inOut"), "pr": (1.00, 1.03, "sine.inOut"), "a": (1.07, 1.08, "sine.inOut"), "hh": (1.02, 1.05, "sine.inOut"), "a3": (1.04, 1.07, "sine.inOut"),
    "hc": (1.06, 1.07, "sine.inOut"), "h2": (1.08, 1.09, "sine.inOut"), "m4": (1.03, 1.055, "sine.inOut"), "m5": (1.03, 1.065, "sine.inOut"), "b": (1.06, 1.10, "sine.inOut"), "c": (1.03, 1.06, "sine.inOut"),
    "g": (1.00, 1.04, "sine.inOut"), "h": (1.06, 1.09, "sine.inOut"), "i": (1.04, 1.07, "sine.inOut"),
    "j": (1.03, 1.09, "sine.inOut"), "k": (1.00, 1.03, "sine.inOut"), "m": (1.03, 1.08, "sine.inOut"),
    "o1": (1.04, 1.075, "sine.inOut"), "o2": (1.03, 1.07, "sine.inOut"), "c": (1.03, 1.065, "sine.inOut"),
}
flaps = []
for sid, panel, t0, t1, tag, flap in SHOTS:
    if flap == "her":
        te = FLAP_END.get(sid, t1)
        st = ST[round((t0 - LEAD) * 30):round((te - LEAD) * 30)]   # states.json is in voice time
        if sid == "c": st = [2 if v == 3 else v for v in st]   # talk2: a-talk2 mouth3 is the round O (reads as surprise on the forced smile); mouth2 is an open smile, kept
        if sid == "g":   # polish: the soft "S" of "Subah" (v7 12.32 to 12.45, now 10.32 to 10.45, about -46 dB) is under lipflap's gate; lips part on it
            for f in range(round((SUBAH[0] - t0) * 30), round((SUBAH[1] - t0) * 30)): st[f] = max(st[f], 1)
        flaps.append([sid, t0, st])
    elif flap == "hello":   # "Hello... haan beti, bolo." (hello1.wav placed at HELLO_AT; the throat clear capped at half-open)
        hs = json.load(open(HERE / "states-hello.json"))["states"][round((HELLO_AT - HW) * 30):]; flaps.append([sid, t0, hs[:round((t1 - t0) * 30)]])   # v10: the wav starts HW, before the cut

move_lines = []
for sid, t0, t1 in shots_js:
    if sid == "sp": continue   # its own moves, in the JS below
    a, b, ease = moves[sid]; ox, oy = ORIGIN[sid]; dx, dy = DRIFT.get(sid, (0, 0))
    move_lines.append(f'  gsap.set(P("{sid}kb"), {{ transformOrigin: "{ox}px {oy}px" }}); set0(P("{sid}kb"), {{ scale: {a:.3f}, x: 0, y: 0 }});')
    d = (FREEZE_AT - t0) if sid == "kc" else (t1 - t0)   # w: linear push killed dead at the freeze (then a slow creep, below)
    move_lines.append(f'  tl.to(P("{sid}kb"), {{ scale: {b:.3f}, x: {dx}, y: {dy}, duration: {d:.2f}, ease: "{ease}" }}, {t0:.2f});')

CSS = '''@font-face { font-family: "Baloo 2"; font-weight: 800; src: url("assets/fonts/baloo2-latin-800.woff2") format("woff2"); }
@font-face { font-family: "Baloo 2"; font-weight: 600; src: url("assets/fonts/baloo2-latin-600.woff2") format("woff2"); }
[id="s1-root"] { position: absolute; inset: 0; }
.stage { position: absolute; inset: 0; overflow: hidden; background: #05060C; }
.shk { position: absolute; inset: 0; transform: scale(1.012); }   /* overscan: the whole-frame vibration never shows an edge */
.shot { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; }
.kb { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
.kb img.panel { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; display: block; }
.mouth { position: absolute; display: block; }
.ui { font-family: "Baloo 2", sans-serif; }
.glow { position: absolute; inset: 0; mix-blend-mode: screen; }
.cool { position: absolute; inset: 0; background: #6E7FB8; mix-blend-mode: multiply; }
.vig { position: absolute; inset: 0; background: radial-gradient(ellipse 760px 1150px at 50% 52%, rgba(6,8,20,0) 58%, rgba(6,8,20,.42) 100%); }
.shade { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(20,10,4,.22) 0%, rgba(20,10,4,0) 14%, rgba(20,10,4,0) 78%, rgba(20,10,4,.26) 100%); }
/* our own call screen (no real OS or app look), 800 x 1680 units, warped onto the s6a-thumb screen (part 1 S6 quad) */
.scr { position: absolute; left: 0; top: 0; width: 800px; height: 1680px; transform-origin: 0 0;
  transform: matrix3d(0.38633546,0.04389754,0,-0.0000150394,-0.07400590,0.38600467,0,-0.0000147366,0,0,1,0,484.152,274.627,0,1); }
.call { position: absolute; inset: 0; overflow: hidden; background: #2A2030; }
/* v10: the plain dark call screen (no photo): soft plum and night-blue glows on near-black, like a blurred gradient */
.pbg { position: absolute; inset: 0; background: radial-gradient(ellipse 620px 760px at 220px 360px, rgba(92,64,128,.85) 0%, rgba(92,64,128,0) 100%), radial-gradient(ellipse 640px 820px at 640px 1380px, rgba(44,72,118,.80) 0%, rgba(44,72,118,0) 100%), linear-gradient(180deg, #241C33 0%, #15111E 100%); }
.call .cbg { position: absolute; left: -200px; top: -200px; width: 1200px; height: 2137px; filter: blur(40px) brightness(.7); }
.call .cwp { position: absolute; left: 76px; top: 244px; width: 648px; height: 1153px; filter: brightness(.85);
  -webkit-mask-image: radial-gradient(ellipse 64% 70% at 50% 52%, #000 80%, rgba(0,0,0,0) 100%); mask-image: radial-gradient(ellipse 64% 70% at 50% 52%, #000 80%, rgba(0,0,0,0) 100%); }
.call .ctop { position: absolute; left: 0; right: 0; top: 0; height: 22%; background: linear-gradient(180deg, rgba(14,10,22,.78) 0%, rgba(14,10,22,.45) 60%, rgba(14,10,22,0) 100%); }
.call .cbot { position: absolute; left: 0; right: 0; bottom: 0; height: 30%; background: linear-gradient(0deg, rgba(14,10,22,.55) 0%, rgba(14,10,22,.25) 55%, rgba(14,10,22,0) 100%); }   /* review 3: lighter, so the photo fills the lower third */
.call .cst { position: absolute; left: 60px; right: 50px; top: 34px; height: 44px; font-weight: 600; font-size: 40px; line-height: 44px; color: #fff; }
.call .cgl { position: absolute; right: 0; top: 4px; width: 108px; height: 36px; }
.call .cname { position: absolute; left: 0; right: 0; top: 430px; text-align: center; font-weight: 800; font-size: 110px; line-height: 1; color: #fff; text-shadow: 0 4px 18px rgba(0,0,0,.5); }
.call .ctime { position: absolute; left: 0; right: 0; top: 550px; height: 60px; text-align: center; font-weight: 600; font-size: 56px; line-height: 60px; color: rgba(255,255,255,.88); text-shadow: 0 2px 12px rgba(0,0,0,.75); }
.call .ctime span { position: absolute; left: 0; right: 0; }
.call .crow { position: absolute; left: 0; right: 0; top: 895px; height: 150px; }
.call .cbtn { position: absolute; top: 0; width: 150px; height: 150px; border-radius: 75px; background: rgba(255,255,255,.22); border: 2px solid rgba(255,255,255,.3); }
.call .cbtn:nth-child(1) { left: 115px; } .call .cbtn:nth-child(2) { left: 325px; } .call .cbtn:nth-child(3) { left: 535px; }
.call .cbtn.on { background: #FFFFFF; border-color: #FFFFFF; }
.call .cbtn .spon { position: absolute; left: -2px; top: -2px; width: 150px; height: 150px; border-radius: 75px; background: #FFFFFF; }
/* lock screen (part 1 S6 layout: her thumb rests on his face) and our incoming-call sheet, same 800 x 1680 screen */
.lock { position: absolute; left: 0; top: 0; width: 800px; height: 1680px; overflow: hidden; background: #D9B285; }
.lock img.wp { position: absolute; display: block; left: -110px; top: 500px; width: 1050px; height: 1870px; filter: brightness(.9); }
.lock .tint { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(30,20,40,.34) 0%, rgba(30,20,40,0) 24%); }
.lock .lk { position: absolute; left: 50%; top: 66px; width: 36px; height: 48px; margin-left: -18px; }
.lock .tm { position: absolute; left: 0; right: 0; top: 118px; text-align: center; font-weight: 600; font-size: 150px; line-height: 1; color: #FFFFFF; text-shadow: 0 4px 22px rgba(40,20,40,.45); }
.inc { position: absolute; left: 0; right: 0; top: 560px; bottom: 0; background: linear-gradient(180deg, rgba(14,10,22,0) 0%, rgba(14,10,22,.62) 16%, rgba(14,10,22,.70) 100%); }
.inc .iname { position: absolute; left: 0; right: 0; top: 90px; text-align: center; font-weight: 800; font-size: 104px; line-height: 1; color: #fff; text-shadow: 0 4px 18px rgba(0,0,0,.5); }
.inc .isub { position: absolute; left: 0; right: 0; top: 200px; text-align: center; font-weight: 600; font-size: 48px; line-height: 1; color: rgba(255,255,255,.85); }
.inc .crow { position: absolute; left: 0; right: 0; top: 335px; height: 150px; }
.inc .cbtn { position: absolute; top: 0; width: 150px; height: 150px; border-radius: 75px; background: rgba(255,255,255,.22); border: 2px solid rgba(255,255,255,.3); }
.inc .cbtn:nth-child(1) { left: 115px; } .inc .cbtn:nth-child(2) { left: 325px; } .inc .cbtn:nth-child(3) { left: 535px; }
.inc .cbtn.end { background: #E5484D; border-color: #E5484D; }
.inc .cbtn.ans { background: #2FB36A; border-color: #2FB36A; }
.inc .cbtn svg { position: absolute; left: 35px; top: 35px; width: 80px; height: 80px; }
.inc .rip { position: absolute; left: -2px; top: -2px; width: 150px; height: 150px; border-radius: 75px; border: 6px solid rgba(255,255,255,.9); box-sizing: border-box; opacity: 0; }
.call .cbtn.end { background: #E5484D; border-color: #E5484D; }
.call .cbtn svg { position: absolute; left: 35px; top: 35px; width: 80px; height: 80px; }
/* his monitor (part 1 S5 game, our own art and HUD) */
.hdsp { position: absolute; left: 0; top: 0; transform-origin: 0 0; }
.gwrap { position: absolute; inset: 0; -webkit-mask-size: 100% 100%; mask-size: 100% 100%; }
.gscr { position: absolute; left: 0; top: 0; width: 1600px; height: 1200px; transform-origin: 0 0; overflow: hidden; background: #6FA0D8; }
.gpan { position: absolute; left: 0; top: 0; width: 2133px; height: 1200px; }
.gpan img { position: absolute; left: 0; top: 0; width: 2133px; height: 1200px; display: block; }
.hud { position: absolute; inset: 0; font-family: "Baloo 2", sans-serif; font-weight: 800; color: #fff; }
.sq { position: absolute; left: 470px; top: 46px; padding: 6px 34px 0; height: 128px; line-height: 128px; font-size: 96px; letter-spacing: 2px; background: rgba(10,14,20,.62); border-radius: 18px; text-shadow: 0 3px 0 rgba(0,0,0,.6); }
.sq b { color: #FFD43A; }
.mm { position: absolute; left: 1270px; top: 40px; width: 300px; height: 300px; overflow: hidden; border: 6px solid rgba(255,255,255,.85); border-radius: 8px; background: radial-gradient(circle at 30% 40%, #8DB35A 0%, #6E9447 45%, #5B7E3C 100%); }
.mmz { position: absolute; left: 160px; top: 150px; width: 280px; height: 280px; margin: -140px 0 0 -140px; border-radius: 50%; border: 7px solid #3D8BFF; box-shadow: 0 0 0 600px rgba(40,90,220,.45); }
.mmw { position: absolute; left: 118px; top: 100px; width: 104px; height: 104px; border-radius: 50%; border: 5px solid #fff; }
.mmp { position: absolute; left: 140px; top: 168px; width: 26px; height: 26px; border-radius: 50%; background: #FFD43A; border: 4px solid #111; }
.team { position: absolute; left: 470px; top: 215px; width: 300px; }
.team i { display: block; position: relative; height: 30px; margin-bottom: 16px; background: rgba(10,14,20,.6); border-radius: 6px; }
.team i.ok u { position: absolute; left: 0; top: 0; bottom: 0; background: #E4453A; border-radius: 6px; }
.team i.dn { background: rgba(120,120,120,.55); }
.team i.dn::after { content: ""; position: absolute; left: 124px; top: -8px; width: 46px; height: 46px; background: linear-gradient(45deg, transparent 43%, #E4453A 43%, #E4453A 57%, transparent 57%), linear-gradient(-45deg, transparent 43%, #E4453A 43%, #E4453A 57%, transparent 57%); }
.ammo { position: absolute; left: 640px; top: 1030px; font-size: 104px; line-height: 1; text-shadow: 0 4px 0 rgba(0,0,0,.6); }
.ammo s { text-decoration: none; color: rgba(255,255,255,.7); font-size: 70px; }
.xh { position: absolute; left: 790px; top: 590px; width: 40px; height: 40px; background: linear-gradient(#fff,#fff) center/6px 40px no-repeat, linear-gradient(#fff,#fff) center/40px 6px no-repeat; opacity: .85; }
.sglow { position: absolute; inset: 0; mix-blend-mode: screen; }
/* text: frame 0, the Part 2 pill and the time card (stage level, outside every push) */
.txt { position: absolute; font-family: "Baloo 2", sans-serif; font-weight: 800; color: #FFF4E6; }
.pill { left: 80px; top: 250px; padding: 14px 34px 8px; font-size: 58px; line-height: 68px; letter-spacing: 1px; border-radius: 40px; background: rgba(58,34,70,.82); border: 2px solid rgba(255,230,200,.35); }
.card { left: 80px; top: 1262px; padding: 22px 30px 18px; border-radius: 28px; background: rgba(20,14,30,.55); text-shadow: 0 3px 14px rgba(0,0,0,.5); }
.card .l1 { font-size: 60px; line-height: 70px; }
.card .l2 { font-size: 84px; line-height: 96px; color: #FFC46B; }
/* v5 title over the freeze (stage layer, outside every push): Baloo 2 800 */
.ttl2 { position: absolute; left: 0; top: 1090px; width: 1080px; text-align: center; font-family: "Baloo 2", sans-serif; transform-origin: 540px 150px; }   /* v9: centred in the safe zone (block centre about y 880) */
.lb { position: absolute; left: 0; width: 1080px; height: 211px; background: #000; }   /* v9 letterbox, 11 percent each */
.lbt { top: 0; } .lbb { bottom: 0; }
.ttlsc { position: absolute; inset: 0; background: radial-gradient(ellipse 640px 300px at 540px 1240px, rgba(0,0,0,.42) 0%, rgba(0,0,0,.18) 60%, rgba(0,0,0,0) 100%); }   /* soft dark behind the title (it sits on his forearm) */
.ttl2 .t1 { font-weight: 800; font-size: 190px; line-height: 1; letter-spacing: 2px; color: #FFF4E6; text-shadow: 0 6px 28px rgba(0,0,0,.65); }
.ttl2 .rule { height: 6px; width: 0; margin: 20px auto 0; border-radius: 3px; background: #FFC46B; }
.ttl2 .t2 { font-weight: 600; font-size: 60px; line-height: 70px; margin-top: 14px; color: rgba(255,214,170,.92); text-shadow: 0 3px 14px rgba(0,0,0,.6); }
/* v4 title card (full screen, black): Baloo 2 800, no cursive */
.ttl { position: absolute; inset: 0; background: #000; display: flex; flex-direction: column; align-items: center; justify-content: center; font-family: "Baloo 2", sans-serif; transform-origin: 540px 900px; }
.ttl .t1 { font-weight: 800; font-size: 230px; line-height: 1; letter-spacing: 10px; color: #FFF4E6; text-shadow: 0 0 60px rgba(255,200,140,.18); margin-top: -80px; }
.ttl .t2 { font-weight: 600; font-size: 62px; line-height: 1.2; letter-spacing: 2px; color: rgba(255,214,170,.85); margin-top: 18px; }'''

JS = f'''window.__timelines = window.__timelines || {{}};
(function () {{
  // generated by video-p2/s1/make_s1.py (edit there). v12 (the hook rework): all times come from make_s1.py. Scene time 0 = part 2 start. DUR {DUR}.
  // Voice = two untouched slices of the approved s1-audio.mp3 (A at 0: Neha 01 from 0.22, Mummy 02 5.50 to 8.38; B from {B_AT}: Neha 04, Mummy 05) + the narrator at {NARR_AT}.
  // Every hard cut sits in a voice gap. Sad mode: sine easing only, no pops, no bounce.
  const SID = "s1", DUR = {DUR};
  const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
  const tl = gsap.timeline({{ paused: true }});
  const set0 = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};
  const tw = (el, a, b, t, d, ease) => tl.fromTo(el, a, Object.assign({{ duration: d, ease: ease || "none", immediateRender: false }}, b), t);

  // ---- hard cuts
  const SHOTS = {json.dumps(shots_js)};
  const XF = {json.dumps(XF)};   // soft dissolves (centred on the cut), every other cut hard
  SHOTS.forEach(([s, t0], i) => {{ set0(P(s), {{ opacity: i === 0 ? 1 : 0 }}); if (i > 0) {{
    if (XF[s]) {{ const d = XF[s]; tl.fromTo(P(s), {{ opacity: 0 }}, {{ opacity: 1, duration: d, ease: "sine.inOut", immediateRender: false }}, t0 - d / 2); tl.set(P(SHOTS[i - 1][0]), {{ opacity: 0 }}, t0 + d / 2); }}
    else {{ tl.set(P(SHOTS[i - 1][0]), {{ opacity: 0 }}, t0); tl.set(P(s), {{ opacity: 1 }}, t0); }} }} }});

  // ---- one slow whole-panel move per shot (scale <= 1.10; gutter panels start at 1.03)
{chr(10).join(move_lines)}

  // ---- lip flap: her voice only (states.json from the Neha-and-shout-muted copy)
  const FLAPS = {json.dumps(flaps)};
  FLAPS.forEach(([s, t0, st]) => {{
    const el = [0, 1, 2, 3].map((k) => P(s + "m" + k));
    el.forEach((e, k) => set0(e, {{ opacity: k === 0 ? 1 : 0 }}));
    let prev = 0;
    st.forEach((v, f) => {{ if (v === prev) return; el.forEach((e, k) => tl.set(e, {{ opacity: k === v ? 1 : 0 }}, t0 + f / 30)); prev = v; }});
    el.forEach((e, k) => tl.set(e, {{ opacity: k === 0 ? 1 : 0 }}, t0 + st.length / 30));
  }});

  // ---- v12 sp: him outside her door (hall-up2 full frame, a slow push), then the FREEZE at FREEZE_AT: a 1-frame flash,
  // her half (the lie smile) wipes in from the left over 0.30 s while the hall slides right so his face sits in the right
  // half; a thin dark seam divides them; v11's freeze grade (brightness .85, saturate .4) and vignette; both halves creep
  gsap.set(P("sphkb"), {{ transformOrigin: "640px 600px" }}); set0(P("sphkb"), {{ scale: 1.03, x: 0, y: 0 }});
  tl.to(P("sphkb"), {{ scale: 1.05, duration: {FREEZE_AT - HALL_AT:.2f}, ease: "none" }}, {HALL_AT});
  tl.to(P("sphkb"), {{ x: {SPLIT_X}, duration: 0.30, ease: "sine.inOut" }}, {FREEZE_AT});
  tl.to(P("sphkb"), {{ scale: 1.08, duration: {BACK_AT - FREEZE_AT - 0.30:.2f}, ease: "sine.inOut" }}, {FREEZE_AT + 0.30:.2f});
  gsap.set(P("spmkb"), {{ transformOrigin: "315px 700px" }}); set0(P("spmkb"), {{ scale: 1.03, x: -20 }});
  tl.to(P("spmkb"), {{ scale: 1.065, x: 0, duration: {BACK_AT - FREEZE_AT:.2f}, ease: "sine.inOut" }}, {FREEZE_AT});
  set0(P("spm"), {{ clipPath: "inset(0% 100% 0% 0%)" }});
  tl.to(P("spm"), {{ clipPath: "inset(0% 50% 0% 0%)", duration: 0.30, ease: "sine.inOut" }}, {FREEZE_AT});
  set0(P("spd"), {{ x: 0, opacity: 0 }}); tl.set(P("spd"), {{ opacity: 1 }}, {FREEZE_AT});
  tl.to(P("spd"), {{ x: 540, duration: 0.30, ease: "sine.inOut" }}, {FREEZE_AT});
  set0(P("spf"), {{ filter: "brightness(1) saturate(1) contrast(1)" }});
  tl.set(P("spf"), {{ filter: "brightness(1.18) saturate(1) contrast(1)" }}, {FREEZE_AT});
  tl.to(P("spf"), {{ filter: "brightness(0.85) saturate(0.4) contrast(1.06)", duration: 0.10, ease: "sine.out" }}, {FREEZE_AT + 1/30:.4f});
  set0(P("spfv"), {{ opacity: 0 }}); tl.to(P("spfv"), {{ opacity: 1, duration: 0.3, ease: "sine.out" }}, {FREEZE_AT});
  // the cinematic title moment (silent, v9 to v11): bars and PART 2 together, the narrator, 0.5 s of silence, then the
  // title fades and the bars slide out, and we are back in her room at BACK_AT
  set0(P("lbt"), {{ y: -215 }}); set0(P("lbb"), {{ y: 215 }});
  tl.to(P("lbt"), {{ y: 0, duration: 0.6, ease: "sine.inOut" }}, {BARS0}); tl.to(P("lbb"), {{ y: 0, duration: 0.6, ease: "sine.inOut" }}, {BARS0});
  set0(P("ttl2"), {{ opacity: 0, scale: 1.04 }}); tl.to(P("ttl2"), {{ opacity: 1, scale: 1.0, duration: 0.7, ease: "sine.out" }}, {TITLE0 + 0.20:.2f});
  set0(P("ttlt"), {{ letterSpacing: "2px" }}); tl.to(P("ttlt"), {{ letterSpacing: "14px", duration: 2.2, ease: "sine.out" }}, {TITLE0 + 0.20:.2f});
  set0(P("ttlr"), {{ width: 0 }}); tl.to(P("ttlr"), {{ width: 360, duration: 0.7, ease: "sine.inOut" }}, {TITLE0 + 0.50:.2f});
  set0(P("ttl2b"), {{ opacity: 0, y: 8 }}); tl.to(P("ttl2b"), {{ opacity: 1, y: 0, duration: 0.6, ease: "sine.out" }}, {TITLE0 + 0.60:.2f});
  set0(P("ttlsc"), {{ opacity: 0 }}); tl.to(P("ttlsc"), {{ opacity: 1, duration: 0.7, ease: "sine.out" }}, {TITLE0 + 0.20:.2f});
  tl.to([P("ttl2"), P("ttlsc")], {{ opacity: 0, duration: 0.40, ease: "sine.in" }}, {RESTART:.2f});
  tl.to(P("lbt"), {{ y: -215, duration: 0.5, ease: "sine.inOut" }}, {RESTART + 0.05:.2f}); tl.to(P("lbb"), {{ y: 215, duration: 0.5, ease: "sine.inOut" }}, {RESTART + 0.05:.2f});

  // ---- shot j: the call ends, the smile drops at once (c-drop, a face-only edit, on the same push)
  set0(P("jdrop"), {{ opacity: 0 }}); tl.set(P("jdrop"), {{ opacity: 1 }}, {DROP_AT});
  const jc = P("jcheek"); if (jc) {{ set0(jc, {{ opacity: 0 }}); tl.set(jc, {{ opacity: 1 }}, {DROP_AT}); }}

  // ---- shot k: the glow leaking from under the phone dies away
  const kg = P("kglow"); if (kg) {{ set0(kg, {{ opacity: 1 }}); tl.to(kg, {{ opacity: 0, duration: 0.6, ease: "sine.inOut" }}, {K_AT + 0.20:.2f}); }}
  const kd = P("kdim"); if (kd) {{ set0(kd, {{ opacity: 0 }}); tl.to(kd, {{ opacity: 1, duration: 0.6, ease: "sine.inOut" }}, {K_AT + 0.20:.2f}); }}

  // ---- shot m: hand up, then the hand comes down (a drawn pose, dissolved in 0.5 s; the room is pixel-identical)
  set0(P("mmid"), {{ opacity: 0 }}); set0(P("mdown"), {{ opacity: 0 }});
  tl.set(P("mmid"), {{ opacity: 1 }}, {HALL_MID}); tl.set(P("mdown"), {{ opacity: 1 }}, {HALL_DOWN}); tl.set(P("mmid"), {{ opacity: 0 }}, {HALL_DOWN + 0.05:.2f});

  tl.set({{}}, {{}}, DUR);
  window.__timelines[SID] = tl;
}})();'''

html = f'''<!doctype html>
<html><head><meta charset="UTF-8" /></head><body>
<template>
<style>
{CSS}
</style>
<div id="s1-root" data-composition-id="s1" data-width="1080" data-height="1920">
<div class="stage"><div class="shk" id="s1-shk">
{chr(10).join(html_shots)}
</div>
<div class="ttlsc" id="s1-ttlsc"></div>
<div class="lb lbt" id="s1-lbt"></div><div class="lb lbb" id="s1-lbb"></div>
<div class="ttl2" id="s1-ttl2"><div class="t1" id="s1-ttlt">PART 2</div><div class="rule" id="s1-ttlr"></div><div class="t2" id="s1-ttl2b">Mummy ka birthday</div></div>
</div></div>
<script>
{JS}
</script>
</template></body></html>
'''
out = ROOT / "video/compositions/s1.html"
out.write_text(html)
print("wrote", out, len(html), "bytes;", sum(len(f[2]) for f in flaps), "flap frames")
