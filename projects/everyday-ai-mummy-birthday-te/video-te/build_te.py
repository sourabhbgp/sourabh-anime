"""Job 3B: Telugu compositions for the posted reel (out/final-instagram-c.mp4 of the Hindi project).

Reads the Hindi compositions (never writes there), changes only on-screen text and the mouth states, and writes
video-te/compositions/<id>.html plus one render folder per scene (video-te/r-<id>/).

Mouths: every Telugu beat (dub json) goes through scripts/lipflap.py on its own; its states are placed on the posted
timeline (30 fps) in its speaker's track (MUMMY or BETA). Each talking shot then reads ONLY the track of the person
whose mouth is on screen, from the shot's first frame to its last, so a mouth never moves on someone else's voice.

Usage (system python3: PIL and fontTools):  python3 build_te.py <dub json> [--out compositions]
"""
import json, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path("/Users/sourabh/Desktop/sourabh-anime")
HI = ROOT / "projects/everyday-ai-mummy-birthday-hi"
TE = ROOT / "projects/everyday-ai-mummy-birthday-te"
OUT = TE / "video-te"
CIN = HI / "video/compositions"
VPY = ROOT / ".venv-voice/bin/python"
LIPFLAP = ROOT / "scripts/lipflap.py"
FONTS = Path("/private/tmp/claude-501/s/681571598548/scratchpad/fonts")  # TTF copies of the Baloo 2 woff2 (measuring only)

# posted reel layout (frames, 30 fps): hook 417, then version B's scenes (join-b.sh frame counts)
START = {"hook-c": 0, "s1": 417, "b-s2": 992, "s3": 1419, "s4": 1685, "b-s5": 2045, "s6": 2677, "b-s7": 3097, "s8": 3603}
FRAMES = {"hook-c": 417, "s1": 575, "b-s2": 427, "s3": 266, "s4": 360, "b-s5": 632, "s6": 420, "b-s7": 506, "s8": 620}
TOTAL = 4223
DURS = {k: json.loads((HI / f"video/specs/{k}.json").read_text())["duration"] for k in START}
M, B = "MUMMY", "BETA"


def width(text, size, weight=800):
    from PIL import ImageFont
    return ImageFont.truetype(str(FONTS / f"baloo2-{weight}.ttf"), size).getlength(text)


def fit(text, size, maxw, weight=800):
    """largest font size (px, at most `size`) at which `text` is no wider than maxw"""
    s = size
    while s > 20 and width(text, s, weight) > maxw:
        s -= 1
    return s


# ---------------------------------------------------------------- beats -> per-speaker mouth tracks
def load_beats(path):
    d = json.loads(Path(path).read_text())
    spk = {x["id"]: x["spk"] for x in json.loads((TE / "lines.json").read_text())}
    out = []

    def wav(x, default):
        f = x.get("file") or x.get("wav") or default
        p = Path(f) if Path(f).is_absolute() else TE / f
        if not p.exists():
            sys.exit(f"missing beat file {p}")
        return p

    for x in d["beats"] + d.get("echoes", []):
        bid = x["id"]
        s = x.get("spk") or x.get("speaker") or spk.get(bid)
        if s not in (M, B):
            continue
        out.append((bid, s, wav(x, f"voice/beats/{bid}.wav"), x["posted_start"]))
    for x in d.get("hook", []):
        piece = x.get("piece") or x.get("id")
        s = x.get("spk") or x.get("speaker") or (B if piece in ("shout", "H3") else M)
        out.append(("hook-" + piece, s, wav(x, f"voice/hook-{piece}.wav"), x.get("posted_start", x.get("at"))))
    return out


def tracks(beats):
    tr = {M: [0] * TOTAL, B: [0] * TOTAL}
    log = []
    for bid, s, w, t in beats:
        st = json.loads(subprocess.run([str(VPY), str(LIPFLAP), str(w)], capture_output=True, text=True, check=True).stdout)["states"]
        f0 = round(t * 30)
        for i, v in enumerate(st):
            if 0 <= f0 + i < TOTAL:
                tr[s][f0 + i] = max(tr[s][f0 + i], v)
        log.append({"beat": bid, "spk": s, "file": str(w.relative_to(TE)) if TE in w.parents else str(w), "start_frame": f0,
                    "frames": len(st), "open_frames": sum(1 for v in st if v)})
    return tr, log


def seg(tr, spk, scene, f0, f1):
    """speaker track for scene frames f0..f1 (scene-relative)"""
    a = START[scene]
    return tr[spk][a + f0:a + f1]


def comp(scene, tr, rng):
    """one scene-length array: inside each talking shot, the on-screen speaker's states; 0 elsewhere"""
    out = [0] * FRAMES[scene]
    for t0, t1, spk in rng:
        f0, f1 = round(t0 * 30), min(FRAMES[scene], round(t1 * 30))
        out[f0:f1] = seg(tr, spk, scene, f0, f1)
    return out


def sub1(html, old, new, scene):
    n = html.count(old)
    if n < 1:
        sys.exit(f"{scene}: text not found: {old[:80]}")
    return html.replace(old, new)


def sub_re(html, pat, new, scene, count=1):
    h, n = re.subn(pat, lambda m: new, html, count=count, flags=re.S)
    if n != count:
        sys.exit(f"{scene}: pattern {pat[:60]} matched {n}")
    return h


CHANGES = []  # (scene, old, new) for the report


def text(html, scene, old, new, note=""):
    CHANGES.append((scene, old, new, note))
    return sub1(html, old, new, scene)


# ---------------------------------------------------------------- per scene
def hook(h, tr):
    st = seg(tr, M, "hook-c", 0, 83)
    return sub_re(h, r"const ST = \[[^\]]*\];", "const ST = " + json.dumps(st) + ";", "hook-c")


def s1(h, tr):
    st = {"tw": seg(tr, M, "s1", 180, 294), "be": seg(tr, B, "s1", 294, 363), "as": seg(tr, M, "s1", 429, 500)}
    h = sub_re(h, r"const ST = \{.*?\};", "const ST = " + json.dumps(st) + ";", "s1")
    h = text(h, "s1", '<div class="ink" id="s1-mummy" style="left:615px;top:1000px">Mummy</div>',
             '<div class="ink" id="s1-mummy" style="left:615px;top:1000px">Amma</div>', "calendar ink under the heart")
    return h


def s3(h, tr):
    st = {"g1": seg(tr, M, "s3", 0, 74), "g2": seg(tr, M, "s3", 117, 162), "w2": seg(tr, B, "s3", 162, 201)}
    return sub_re(h, r"const ST = \{.*?\};", "const ST = " + json.dumps(st, separators=(",", ":")) + ";", "s3")


def s4(h, tr):
    TXW = 776 - 144 - 28  # card text room (card width minus text left minus right margin)
    wishes = [("Neha", "N", "Happy birthday Mummy!", "Neha", "N", "Happy birthday Amma!"),
              ("Mausi", "M", "Janamdin mubarak ho didi", "Chinni", "C", "Puttinaroju subhakankshalu Akka!"),
              ("Padosan", "P", "Happy birthday bhabhi ji", "Pakkinti aunty", "P", "Happy birthday aunty garu!")]
    for nm0, av0, tx0, nm1, av1, tx1 in wishes:
        fs = fit(tx1, 46, TXW, 600)
        style = "" if fs == 46 else f' style="font-size:{fs}px"'
        old = f'<div class="av" style="background:{{c}}">{av0}</div><div class="nm">{nm0}</div><div class="ab">abhi</div><div class="tx">{tx0}</div>'
        col = re.search(r'background:(#[0-9A-F]{6})">' + av0 + r'</div><div class="nm">' + nm0, h).group(1)
        o = old.replace("{c}", col)
        n = f'<div class="av" style="background:{col}">{av1}</div><div class="nm">{nm1}</div><div class="ab">ippude</div><div class="tx"{style}>{tx1}</div>'
        h = sub1(h, o, n, "s4")
        CHANGES.append(("s4", f"{nm0}: {tx0} (abhi)", f"{nm1}: {tx1} (ippude)", f"lock-screen wish, text {fs}px" if fs != 46 else "lock-screen wish"))
    return h


def b_s5(h, tr):
    # SHOTS talk flags: a, c = her at the stove (s5k-call); d, f = him shouting (s5r-angry); k = her at his door (s5r-door)
    rng = [(0.0, 2.4, M), (3.9, 5.05, M), (5.05, 7.8, B), (8.95, 10.25, B), (15.95, 21.06, M)]
    return sub_re(h, r"const ST = \[[^\]]*\];", "const ST = " + json.dumps(comp("b-s5", tr, rng)) + ";", "b-s5")


def b_s7(h, tr):
    # grey flashes: d = the twirl (her "ela unnanu?"), e = the box (her "nee kaju katli"), f = his shout (s5r-angry)
    rng = [(4.85, 6.92, M), (6.92, 9.37, M), (9.37, 11.2, B)]
    return sub_re(h, r"const ST = \[[^\]]*\];", "const ST = " + json.dumps(comp("b-s7", tr, rng)) + ";", "b-s7")


def b_s2(h, tr, s2text):
    st = seg(tr, M, "b-s2", 119, 178)
    h = sub_re(h, r"const ST = \[[^\]]*\];", "const ST = " + json.dumps(st, separators=(",", ":")) + ";", "b-s2")
    return s2text(h) if s2text else h


SCENES = {"hook-c": hook, "s1": s1, "b-s2": b_s2, "s3": s3, "s4": s4, "b-s5": b_s5, "b-s7": b_s7, "s8": None}


def render_dir(scene):
    d = OUT / f"r-{scene}"
    (d / "compositions").mkdir(parents=True, exist_ok=True)
    shutil.copy(OUT / "compositions" / f"{scene}.html", d / "compositions" / f"{scene}.html")
    a = d / "assets"
    if not a.exists():
        a.symlink_to(OUT / "assets")
    dur = DURS[scene]
    (d / "hyperframes.json").write_text(json.dumps({"name": f"te-{scene}"}))
    (d / "index.html").write_text(
        '<!doctype html><html><head><meta charset="UTF-8"><script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>\n'
        '<style>*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#2A1810}#root{position:relative;width:1080px;height:1920px;overflow:hidden}</style></head>\n'
        f'<body><div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1080" data-height="1920">\n'
        f'<div id="sc-{scene}" data-composition-id="{scene}" data-composition-src="compositions/{scene}.html" data-start="0" data-duration="{dur}" data-track-index="1" data-width="1080" data-height="1920"></div>\n'
        '</div><script>window.__timelines=window.__timelines||{};window.__timelines["main"]=gsap.timeline({paused:true});</script></body></html>\n')


def main():
    dub = sys.argv[1]
    sys.path.insert(0, str(OUT))
    import text_te  # S2 and S8 text (depends on the Telugu lines and their timing)
    beats = load_beats(dub)
    tr, log = tracks(beats)
    (OUT / "compositions").mkdir(parents=True, exist_ok=True)
    for scene, fn in SCENES.items():
        h = (CIN / f"{scene}.html").read_text()
        if scene == "b-s2":
            h = fn(h, tr, lambda x: text_te.s2(x, CHANGES, dub))
        elif scene == "s8":
            h = text_te.s8(h, CHANGES, dub)
        else:
            h = fn(h, tr)
        (OUT / "compositions" / f"{scene}.html").write_text(h)
        render_dir(scene)
    (OUT / "mouths.json").write_text(json.dumps({"dub": dub, "beats": log, "MUMMY": tr[M], "BETA": tr[B]}))
    (OUT / "text-changes.json").write_text(json.dumps(CHANGES, indent=1, ensure_ascii=False))
    for c in CHANGES:
        print(" | ".join(c))
    for x in log:
        print(x)


if __name__ == "__main__":
    main()
