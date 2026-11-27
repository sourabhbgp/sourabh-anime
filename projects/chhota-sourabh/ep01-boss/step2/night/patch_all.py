"""Cut every night patch: python patch_all.py [shot ...]. Patches land in step2/shots/<id>/p/<name>.png.

Fix round 2 (2026-11-27) moved some patches to their own scripts; do not re-cut those here:
13 all (lean13.py), 16 arrival (arrive16.py), 17 mb / m-o2 / t-o2 / t-half (cut inline, tone17.py),
18 k-mid from raw/mid3 (fix18.body_patch), 19 all (reach19.py, hand19.py; alone via comp.patch edge=True)."""
import sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import comp  # noqa: E402

EP = HERE.parent.parent
SH = EP / "step2/shots"
FULL = {"full": True, "feather": 3, "grow": 2}
BIG = {"grow": 10, "feather": 5}
# shot: [(patch name, raw file, base plate (None = board frame), zone, kwargs)]
JOBS = {
    "14": [(n, n, None, [[90, 330, 860, 1672]], BIG) for n in ("a-flat", "b-heel", "d-hover", "e-curl")],
    "15": [("closed", "closed", None, [[340, 770, 410, 830]], FULL),
           ("leanopen", "leanopen", None, [[20, 440, 480, 1110]], BIG),
           ("leanclosed", "leanclosed", None, [[20, 440, 480, 1110]], BIG),
           ("lc-mouth", "leanclosed", "15/raw/leanopen.png", [[395, 775, 455, 830]], FULL)],
    "16": [("boypeek2", "boypeek2", None, [[180, 600, 565, 1000], [180, 1000, 495, 1480]], BIG),
           ]
          + [(n, n, None, [[625, 595, 750, 670]], FULL) for n in ("m-open", "m-wide", "m-o")],
    "16b": [(n, n, None, [[590, 745, 800, 925]], FULL) for n in ("m-closed", "m-slight", "m-aa", "m-o", "m-ee")]
           + [(n, n, None, [[350, 480, 800, 744], [350, 744, 580, 795]], FULL) for n in ("e-blink", "e-pleadbrows")],
    "17": [(n, n, None, [[430, 690, 525, 765]], FULL) for n in ("m-open", "m-wide")]
          + [("tilt-closed", "tilt-closed", None, [[355, 440, 700, 810]], BIG)]
          + [(n, n, "17/raw/tilt-closed.png", [[400, 640, 600, 800]], {"grow": 4, "feather": 3}) for n in ("t-open",)]
          + [(n, n, None, [[160, 700, 310, 830]], FULL) for n in ("k-down2", "k-blink2")],
    "18": [(n, n, None, [[235, 735, 330, 805]], FULL) for n in ("k-open", "k-o", "k-slight")]
          + [("m-smile", "m-smile", None, [[560, 630, 760, 880]], FULL),
             ("m-blink", "m-blink", None, [[570, 640, 720, 760]], FULL)],
}

if __name__ == "__main__":
    shots = sys.argv[1:] or list(JOBS)
    for s in shots:
        (SH / s / "p").mkdir(parents=True, exist_ok=True)
        for name, raw, base, zone, kw in JOBS[s]:
            src = SH / s / "raw" / f"{raw}.png"
            if not src.exists():
                print("missing", src)
                continue
            plate = SH / base if base else EP / f"board/frames/S1-{s}.png"
            comp.patch(plate, src, zone, SH / s / "p" / f"{name}.png", **kw)
