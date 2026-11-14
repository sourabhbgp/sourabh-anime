#!/usr/bin/env python3
"""Per-scene TODO of every value that must be re-measured on the new 16:9 art.
Reads todo/<sid>.json (to_wide.py) + todo/<sid>.runtime.json (wide_dump.mjs), writes todo/<sid>.md and puts the
old values in the md tables. Reads the merged map (panel-map.json + panel-map.d/*.json); never writes it.

Usage (from copy/): python3 tools/to_wide.py --all && node tools/wide_dump.mjs <sids> && python3 tools/wide_todo.py <sids>
"""
import json, sys
from pathlib import Path

COPY = Path(__file__).resolve().parent.parent
MAP = COPY / "panel-map.json"

# things the mechanical conversion cannot decide (from reading every composition)
HAND = {
    "hook-c": [
        "Shot g holds `b-frame0-comp.png` (first frame of the old b-s5, colour pre-corrected for the old encode). It must become "
        "the first frame of the NEW 16:9 b-s5 render, or the hook-to-scene match breaks.",
        "Rewind overlays: `scanbox` is placed with a stretch [1.7778, 0.5625, 0, 0] (scan lines cover the whole 16:9 frame); "
        "`mark` (the rewind icon, old top-left corner at 70,262) sits on the centre column by default: move it to the 16:9 top-left.",
        "Spoon sprite rigs (`dsp/dg1/dg2`, `esp/eg1/eg2`) are posed in old px (`L`, `D0`, `D1`, `E0` tables): one placement per rig "
        "moves the whole fall; the landing spot must match the spoon drawn in the new `hk-floor`.",
        "Steam (`csteam`, `dsteam`): wisps are created by JS at old-px points over the pot: one placement per box.",
        "Cut-out layers `hk-open-hand.png`, `hk-spill.png`, `hk-floor.png` must be redrawn from the new art (same 16:9 frame); "
        "`spill` scales about its own origin (mapped by its panel placement).",
    ],
    "s1": [],
    "s3": [],
    "s4": [
        "Shot fs (full-frame phone): no panel. The phone (`fskb.o0`) and her painted hand (`fskb.o1`) default to the centre column "
        "(phone 967 px tall). Backdrop = the new s4i-ots art blurred (`.fs-bg`), automatic.",
        "Shot ots: the lock screen `.scr` (otskb.o1) is pinned to the phone in the art by its own inline transform inside the "
        "wrapper: re-measure the phone screen corners on the new s4i-ots and set the wrapper placement (or rebuild the .scr transform).",
        "Cut-out layers `s4i-look-box.png`, `s4i-ots-front.png`, `s4i-ots-box.png` must be cut again from the new art.",
        "`#dusk` 205deg multiply gradient now spans 16:9: check the evening look on the pillow shot.",
    ],
    "b-s5": [
        "Game screens (`*.hdsp`): each is a phone/TV screen quad (matrix3d) + mask `*-scr.png`, in hd panel px. On new art the "
        "screen is in a new place and perspective: rebuild the quad and mask from the new panel (the wrapper placement alone only "
        "works if the screen keeps its shape).",
        "Screen glows (`*gl`): radial glow centred at the screen in old px, mapped by placement: re-aim at the new screen.",
    ],
    "s6": [
        "Shot fs (full-frame lock screen with the class-2 photo): no panel; phone and hand default to the centre column; "
        "`fsoff` (screen-off overlay) must stay on the phone screen: give it the same placement as `fskb.o0`.",
        "Shot th: the lock screen `.scr` (thkb.o1) is pinned to the phone under her thumb: re-measure on the new s6a-thumb; "
        "cut-out `s6a-thumb-front.png` (thumb over the screen) must be cut again.",
        "Switch shot: `swblue` (200deg) and `swmoon` (242deg) light gradients now span 16:9: check the moonlight; `swlamp` "
        "(lamp-off dark spot) must sit on the lamp in the new art.",
        "`beddark` (panel copy with a radial mask at her phone hand) and `bglow` must sit on her hand/face in the new art.",
    ],
    "b-s7": [
        "Game/phone screens (`*.hdsp`, incl. the voice-note phone in shot b): rebuild quads + masks on the new art, as b-s5.",
        "Flash shots d, e, f reuse s1a-twirl, s3h-give, s5r-angry-b: their panel placements come from those panels' map entries "
        "(shared with s1, s3, b-s5): measure once.",
        "`.mem` vignette and `.vig` are frame-relative (rescaled automatically).",
    ],
    "s8": [
        "Clock (`ckkb.o1`): our hands + numerals drawn over the dial at hd px (801,840): one placement onto the new dial "
        "(scale it so the numerals sit on the new dial ring).",
        "End card (`q`, `cm`, `sh`, `p2`, `fw`): stage-level text, default centre column at 0.5625 scale (80 px title becomes "
        "45 px). Needs a 16:9 layout decision (bigger, maybe left third) and `.grad` band follows y only.",
        "Guilt shot `gukb.o1`: the TV/phone screen quad over s7b-guilt2, rebuild as b-s7.",
    ],
}


def P(p):
    return "[" + ", ".join(f"{v:g}" for v in p) + "]"


def main(names):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from to_wide import load_map
    M = load_map()
    for sid in names:
        T = json.loads((COPY / "todo" / f"{sid}.json").read_text())
        R = json.loads((COPY / "todo" / f"{sid}.runtime.json").read_text())
        pre = sid + "-"
        kbrt = {}
        for e in R["log"]:
            k = e["id"][len(pre):]
            d = kbrt.setdefault(k, {"origin": [], "x": [], "y": []})
            if e["k"] == "origin":
                if e["old"] not in [o[0] for o in d["origin"]]:
                    d["origin"].append((e["old"], e["now"], e["set"]))
            elif e["k"] in ("x", "y"):
                if e["old"] not in [o[0] for o in d[e["k"]]]:
                    d[e["k"]].append((e["old"], e["now"], e["set"]))
        L = [f"# {sid}: values to re-measure on the 16:9 art", "",
             f"Duration {T['duration']} s. Generated by tools/wide_todo.py; edit `panel-map.json`, then rerun "
             f"`python3 tools/to_wide.py {sid}` (all coordinates: NEW frame px, 1920x1080, unless marked old).", ""]
        L += ["## 1. Panels (`panels[<old src>]`: `src`, `place` [sx, sy, dx, dy] = new px of old-panel px, `measured`)", "",
              "| old panel | new src | place | measured |", "|---|---|---|---|"]
        for p in T["panels"]:
            L.append(f"| `{p['old'].split('/')[-1]}` | {('`' + p['src'] + '`') if p['src'] else '**missing**'} | {P(p['place'])} | {'yes' if p['measured'] else '**no**'} |")
        L += ["", "## 2. Ken Burns (`scenes." + sid + ".kb[<key>]`: `origin` [x, y] new px; `xy` [kx, ky] factors on the old x/y drift)", "",
              "Scale amounts, times and eases are unchanged. Default origin = panel place applied to the old origin; default xy = place scale.", "",
              "| key | panel | old origin | origin now | old drifts (x / y, old px) | drift now | set in map |", "|---|---|---|---|---|---|---|"]
        for kb in T["kb"]:
            d = kbrt.get(kb["key"], {"origin": [], "x": [], "y": []})
            oo = "; ".join(f"{o[0]}" for o in d["origin"]) or "(none / %)"
            on = "; ".join(f"[{o[1][0]:g}, {o[1][1]:g}]" for o in d["origin"]) or "-"
            dr = " / ".join(", ".join(f"{o[0]:g}" for o in d[a]) or "-" for a in ("x", "y"))
            dn = " / ".join(", ".join(f"{o[1]:g}" for o in d[a]) or "-" for a in ("x", "y"))
            st = "yes" if (kb["origin"] or kb["xy"]) else "**no**"
            pn = kb["panel"].split("/")[-1] if kb["panel"] else "(none)"
            L.append(f"| `{kb['key']}` | {pn} | {oo} | {on} | {dr} | {dn} | {st} |")
        known = {kb["key"] for kb in T["kb"]}
        for k, d in kbrt.items():
            if k not in known and d["origin"]:
                L.append(f"| `{k}` (panel layer, not a kb: set its panel place) | | {d['origin'][0][0]} | "
                         f"[{d['origin'][0][1][0]:g}, {d['origin'][0][1][1]:g}] | | | |")
        L += ["", "## 3. Overlays (`scenes." + sid + ".overlays[<key>].place`: old px of the overlay -> new px)", "",
              "Each overlay keeps its old-px content and GSAP moves inside a wrapper; place it on the subject in the new art.", "",
              "| key | what | place now | measured |", "|---|---|---|---|"]
        for o in T["overlays"]:
            L.append(f"| `{o['key']}` | {o['what']} | {P(o['place'])} | {'yes' if o['measured'] else '**no**'} |")
        if T["fills"]:
            L += ["", "## 4. Glows and tints placed in px (`scenes." + sid + ".fills[<key>].place`)", "",
                  "| key | what | place now | measured |", "|---|---|---|---|"]
            for f in T["fills"]:
                L.append(f"| `{f['key']}` | {f['what']} | {P(f['place'])} | {'yes' if f.get('measured') else '**no**'} |")
        L += ["", "## 5. Assets to remake from the new art (`src[<old path>]` = new path)", ""]
        mouths = sorted({a["old"].rsplit("/", 1)[0] for a in T["assets"] if a["kind"] == "mouth"})
        if mouths:
            L.append("- Mouth sprites (crops of the OLD faces; recut from the new panel, then set the overlay placement or new box): "
                     + ", ".join(f"`{m.split('/')[-1]}`" for m in mouths))
        for a in T["assets"]:
            if a["kind"] != "mouth":
                L.append(f"- {a['kind']}: `{a['old']}`" + (f" -> `{a['new']}`" if a["new"] else " (**not mapped**)"))
        if not T["assets"]:
            L.append("- none")
        L += ["", "## 6. Hand fixes and look checks", ""]
        L += [f"- {h}" for h in HAND.get(sid, [])] + [f"- {n}" for n in T["notes"]]
        if not HAND.get(sid) and not T["notes"]:
            L.append("- none beyond the tables above")
        if R["errors"]:
            L += ["", "## JS errors in the converted scene", ""] + [f"- {e}" for e in R["errors"]]
        (COPY / "todo" / f"{sid}.md").write_text("\n".join(L) + "\n")
        print("todo/" + sid + ".md")


if __name__ == "__main__":
    main(sys.argv[1:] or ["hook-c", "s1", "s3", "s4", "b-s5", "s6", "b-s7", "s8"])
