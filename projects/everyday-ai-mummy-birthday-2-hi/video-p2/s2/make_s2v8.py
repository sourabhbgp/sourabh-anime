# S2 v8 (creator, 2026-10-07): the back-view door shot is REMOVED; after the click we stay on the black-monitor
# REFLECTION through the whole inner voice (v7c line, audio unchanged: "Kya karoon... Baarah bajne wale hain... kuch
# samajh nahi aa raha."), his reflected face changing with the words: 8 face expressions p2s2-refl-e1..e8, CROSSFADED
# face-only (each is the same panel with only the face changed; never a warp), on one slow whole-panel push (<= 1.10).
# The last one turns his gaze toward the door: the motivation for S3's search. v7c stays rebuildable (make_s2v7.py).
#   python3 video-p2/s2/make_s2v8.py [--dur | --times]   -> video/compositions/s2v8.html (id s2v8), foley-v8.txt
# Art: media/art/p2s2-refl-eN-hd.png (full panels, face pasted on the guilty base) via refl_art.py; until then labelled
# placeholders (refl_art.py writes them over the face region).
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_s2 as M
import make_s2v7 as V7

CUT = V7.CUT                                  # the v6 walk-in (1.40) is still cut
# v8 tight (2026-10-08, version four, Sourabh: reach the box sooner): the numb hold before the voice 2.90 -> 1.20 (every
# e-swap from e2 on, the phone glow and the voice move HOLD = -1.70; e1 and the click/glass-off stay), and the tail after the
# gaze 0.72 -> 0.42. 7.45 -> 5.45 (render 5.4667). TIGHT=0 rebuilds v8d exactly.
import os
TIGHT = os.environ.get("S2_TIGHT", "1") == "1"
HOLD = -1.70 if TIGHT else 0.0; TAILCUT = 0.30 if TIGHT else 0.0
DUR = round(V7.DUR + HOLD - TAILCUT, 2)          # 7.45: same audio (v7c thought at 2.70, last word 6.65), the gaze at 6.75 (tight: 5.45)
VOICE_AT = round(V7.VOICE_AT + HOLD, 2)
# word onsets on the scene clock (thought-v7c-levelled.wav at 2.70; mlx-whisper large-v3 word times, onsets checked on
# the 10 ms energy: phrase 1 2.90-3.81, phrase 2 4.18-5.22, phrase 3 5.65-6.65)
WORDS = {"kya": 2.90, "karoon": 3.25, "baarah": 4.18, "bajne": 4.48, "wale": 4.80, "hain": 4.98,
         "kuch": 5.65, "samajh": 5.80, "nahi": 6.14, "aa": 6.34, "raha": 6.44, "end": 6.65}
XF = 0.20                                     # face crossfade (face-only: the panels differ only inside the face)
# (expression, the face it shows, in at, crossfade s, out at or None). In DOM order e1..e8, each over the last.
EXPR = [
    ("e1", "numb, still: he has just seen himself (after the glass dies)",   0.70, 0.30, None),
    ("e2", "worried eyes, brows up (on 'Kya karoon')",                       2.82, XF,   None),
    ("e3", "a slow blink, lids closed (end of 'karoon...')",                 3.50, 0.15, 3.80),
    ("e4", "eyes flick DOWN, panic (on 'Baarah')",                           4.14, 0.12, None),
    ("e5", "eyes back UP, brows knit (on 'bajne wale hain')",                4.55, 0.15, None),
    ("e6", "lips pressed, a swallow (in the pause before kuch: held 0.8 s so it reads)", 5.30, XF, None),
    ("e7", "eyes glassy, no tears (on 'nahi aa raha')",                      6.10, XF,   None),
    ("e8", "his gaze moves toward the door (after 'raha', into S3)",         6.75, 0.30, None),
]
EXPR = [(n, w, round(t + HOLD, 2) if t >= 1.0 else t, x, None if o is None else round(o + HOLD, 2)) for n, w, t, x, o in EXPR]   # tight: e2.. move with the voice
WORDS = {k: round(v + HOLD, 2) for k, v in WORDS.items()}
# SINGLE (2026-10-08, Sourabh: one drawing per shot): the reflection holds ONE face, e2 (worried eyes, brows up: it fits the
# whole thought "Kya karoon... Baarah bajne wale hain... kuch samajh nahi aa raha."), on from the cut to the glass, no crossfades
SINGLE = os.environ.get("SINGLE") == "1"
if SINGLE: EXPR = [(n, w, round(0.52, 2), 0.01, None) for n, w, t, x, o in EXPR if n == "e2"]
FACE = (820, 1060, 210, 270)                  # the reflected face in the guilty panel (panel px: cx, cy, rx, ry)

def patch():
    M.SHOTS = [("b", "p2s2-switch", 0.00, round(M.SWITCH_CUT - CUT, 2)), ("c", M.GUILTY, round(M.SWITCH_CUT - CUT, 2), DUR)]
    M.DUR = DUR; M.SWITCH_CUT -= CUT; M.SCREEN_OFF = round(M.SCREEN_OFF - CUT, 2)
    M.BLINK = None; M.BLINK_T = (DUR, DUR)
    M.ORIGIN["c"] = (FACE[0], FACE[1])   # v8c (creator): the slow push (1.03 -> 1.10) aims at his reflected face, so the expressions grow with the line
    # v8d: the glass reads DARK again (v8b's 0.25 + sheen looked like a lit blank screen): the black stays 0.40 as v6/v7 and
    # the REFLECTION itself is lifted instead (its own exposure and contrast inside the screen mask), so the face reads
    M.GLASS_BLACK = 0.40
    M.GLASS_FILTER = "blur(0.6px) saturate(.55) brightness(1.55) contrast(1.18)"
    M.PHONE_GLOW = [(round(t - CUT + HOLD, 2), o, d) for t, o, d in M.PHONE_GLOW]   # (all after the voice starts)
    for n, *_ in EXPR: M.EYES[f"p2s2-refl-{n}"] = [] if n in ("e3", "e8") else M.EYES[M.GUILTY]   # no eye catch on the blink / the turned gaze

def build():
    out = M.ROOT / "video/compositions/s2.html"; keep = out.read_text() if out.exists() else None
    patch(); M.build()
    html = out.read_text()
    h = M.ph(M.GUILTY)
    layers = "\n  ".join(M.glass_pose(f"p2s2-refl-{n}", h, 0, f"c{n}") for n, *_ in EXPR)
    anchor = '<div id="s2-cdown"'
    i = html.index(anchor); html = html[:i] + layers + "\n  " + html[i:]
    swap = re.search(r"  set0\(P\(\"cdown\"\), \{ opacity: 0 \}\); tl\.set\(P\(\"cdown\"\), \{ opacity: 1 \}, [0-9.]+\);", html)
    assert swap, "cdown swap line not found"
    js = [f'  // ---- v8: his reflected face changes with the words (face-only crossfades, each expression over the last)',
          f'  set0(P("cdown"), {{ opacity: 0 }});']
    for k, (n, what, t, xf, off) in enumerate(EXPR):
        js.append(f'  set0(P("c{n}"), {{ opacity: 0 }}); tl.to(P("c{n}"), {{ opacity: 1, duration: {xf}, ease: "sine.inOut" }}, {t});   // {what}')
        if off is not None:   # back to the face under it (the blink opens again)
            js.append(f'  tl.to(P("c{n}"), {{ opacity: 0, duration: 0.15, ease: "sine.inOut" }}, {off});')
        if k > 0 and EXPR[k - 1][4] is None and n != "e3":   # the face under it can go once covered
            pn = EXPR[k - 1][0] if EXPR[k - 1][0] != "e3" else EXPR[k - 2][0]
            js.append(f'  tl.set(P("c{pn}"), {{ opacity: 0 }}, {round(t + xf + 0.01, 3)});')
    html = html[:swap.start()] + "\n".join(js) + html[swap.end():]
    # v8d: no pale flash at the cut: the glass starts DARK (the lit-screen fill and its desk spill off from frame 0, the room
    # already at its darker exposure); the screen is off when we arrive, his reflection is waiting in it
    for old, new in (('set0(P("clit"), { opacity: 1 }); set0(P("cmglow"), { opacity: 1 }); set0(P("cdark"), { opacity: 0 });',
                      f'set0(P("clit"), {{ opacity: 0 }}); set0(P("cmglow"), {{ opacity: 0 }}); set0(P("cdark"), {{ opacity: {M.DARKER} }});'),):
        assert old in html, old; html = html.replace(old, new)
    html = html.replace('"s2-', '"s2v8-').replace('data-composition-id="s2"', 'data-composition-id="s2v8"').replace('const SID = "s2"', 'const SID = "s2v8"')
    html = html.replace('[id="s2-root"]', '[id="s2v8-root"]').replace('[id="s2-stamp"]', '[id="s2v8-stamp"]')
    html = html.replace("Silent scene,", "v8 (the reflection through the whole thought, 8 face expressions; door shot removed), silent scene,")
    assert '"s2-' not in html and "'s2-" not in html
    (M.ROOT / "video/compositions/s2v8.html").write_text(html)
    if keep is not None: out.write_text(keep)
    else: out.unlink()
    print("wrote video/compositions/s2v8.html", DUR, "s; shots", [(s, a, b) for s, _, a, b in M.SHOTS])

def foley():
    """v7c's foley minus the door step (he never moves now)"""
    V7.foley()
    L = [ln for ln in (HERE / "foley-v7.txt").read_text().splitlines() if not ("step-slide" in ln and not ln.startswith("#"))]
    L[0] = "# GENERATED by make_s2v8.py: make_s2v7.py's foley (v7c) without the door step (v8 stays on the reflection)"
    if TIGHT: L = [ln for ln in L if ln.startswith("#") or not ln.split() or float(ln.split()[0]) < DUR - 0.05]   # tight: the clock grid ends with the scene
    (HERE / "foley-v8.txt").write_text("\n".join(L) + "\n")

if __name__ == "__main__":
    if "--dur" in sys.argv: print(f"{DUR:.2f}")
    elif "--voice-at" in sys.argv: print(f"{VOICE_AT:.2f}")
    elif "--times" in sys.argv: print(json.dumps({"expr": [(n, t) for n, _, t, _, _ in EXPR], "words": WORDS, "dur": DUR}))
    else: build(); foley(); print("wrote foley-v8.txt")
