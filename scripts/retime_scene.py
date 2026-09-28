#!/usr/bin/env python3
"""Fit a finished motion-graphic scene to a new voice take, without rebuilding it.

A graphic scene's GSAP timeline is keyed to the word times in the spec it was built
against. When the narration is re-voiced (new voice, new pace), the words land at new
times. This wraps the scene's timeline in an outer one that plays it through a
piecewise-linear time map: at each spoken word, the outer (new) time maps to the time
that word had when the scene was built. Every animation still lands on its word; the
motion between words stretches or squeezes. Sound cues (<id>.sfx.json) are remapped
the same way.

Before the first retime, keep the built scene, its sound cues and the spec it was built
against in video/originals/ as <id>.html, <id>.sfx.json, <id>.spec.json (outside
compositions/, so they never count as scenes). Every run starts from those.

Usage:
    python3 scripts/retime_scene.py projects/<reel>/video <id> [<id> ...]
(run after the new specs/<id>.json exists)
"""
import json
import re
import sys
from pathlib import Path


def bare(t):
    return "".join(c for c in t.lower() if c.isalnum())


def anchors(old, new):
    """[(new_t, old_t)] from the same words in both specs, monotonic in both."""
    a = [(0.0, 0.0)]
    ow, nw = old["words"], new["words"]
    if [bare(w["w"]) for w in ow] != [bare(w["w"]) for w in nw]:
        sys.exit(f"{new['id']}: the words changed, rebuild this scene instead of retiming it")
    for o, n in zip(ow, nw):
        if n["t"] - a[-1][0] > 0.05 and o["t"] - a[-1][1] > 0.02:
            a.append((round(n["t"], 3), round(o["t"], 3)))
    if new["duration"] - a[-1][0] > 0.05:
        a.append((round(new["duration"], 3), round(old["duration"], 3)))
    return a


def old_time(a, t):
    for (n0, o0), (n1, o1) in zip(a, a[1:]):
        if t <= n1:
            return o0 + (t - n0) * (o1 - o0) / (n1 - n0)
    return a[-1][1]


def new_time(a, t):
    for (n0, o0), (n1, o1) in zip(a, a[1:]):
        if t <= o1:
            return n0 + (t - o0) * (n1 - n0) / (o1 - o0) if o1 > o0 else n0
    return a[-1][0]


def main():
    v = Path(sys.argv[1])
    for sid in sys.argv[2:]:
        comp, spec = v / "compositions" / f"{sid}.html", v / "specs" / f"{sid}.json"
        o = v / "originals"
        orig, ospec, osfx = o / f"{sid}.html", o / f"{sid}.spec.json", o / f"{sid}.sfx.json"
        sfx = v / "compositions" / f"{sid}.sfx.json"
        if not orig.exists() or not ospec.exists():
            sys.exit(f"{sid}: keep the built scene and its build-time spec in {o} first")
        old, new = json.loads(ospec.read_text()), json.loads(spec.read_text())
        a = anchors(old, new)
        src = orig.read_text()
        reg = re.search(r'window\.__timelines\["' + re.escape(sid) + r'"\]\s*=\s*(\w+);', src)
        var = reg.group(1)
        wrap = (f'{var}.paused(true);\n'
                f'  const __map = {json.dumps(a)};\n'
                f'  const __outer = gsap.timeline({{ paused: true }});\n'
                f'  for (let i = 0; i < __map.length - 1; i++) {{\n'
                f'    __outer.fromTo({var}, {{ time: __map[i][1] }}, {{ time: __map[i + 1][1], duration: __map[i + 1][0] - __map[i][0],'
                f' ease: "none", immediateRender: false }}, __map[i][0]);\n'
                f'  }}\n'
                f'  window.__timelines["{sid}"] = __outer;')
        comp.write_text(src[:reg.start()] + wrap + src[reg.end():])
        if osfx.exists():
            cues = json.loads(osfx.read_text())
            items = cues if isinstance(cues, list) else cues.get("cues", [])
            for c in items:
                c["t"] = round(new_time(a, c["t"]), 3)
            sfx.write_text(json.dumps(cues, indent=1))
        print(f"  {sid:12} {old['duration']:6.2f}s -> {new['duration']:6.2f}s, {len(a)} anchors")


if __name__ == "__main__":
    main()
