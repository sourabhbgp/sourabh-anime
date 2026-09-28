#!/usr/bin/env python3
"""Build the HyperFrames host for a reel from its parts.

Everything that decides timing comes from media/voice/timing.json, never by
hand. Change a line of narration, re-run build_voice.py and this, and every
scene, caption and sound cue re-times itself.

Writes video/index.html: background, the scene clips (hand-built
sub-compositions in video/compositions/, one per beat or split), burned-in
word-by-word captions, and the one mixed audio track.

Canvas: "size": [w, h] in narration.json, default [1080, 1920] (9:16 reel).
Options in narration.json: "burnCaptions" (default true: reels are watched
muted), "captionTop" (px, default 1300), "chapters" labels (default off),
"progressBar" (default off).

Carried over from the Scrapemill tutorial pipeline (scrapeforge-videos), where
it also built Apify Console scenes; that engine was left behind.

Usage:
    python3 scripts/build_video.py projects/<reel>
"""
import html
import json
import sys
from pathlib import Path

GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"


def load(project):
    v = project / "video"
    timing = json.loads((project / "media/voice/timing.json").read_text())
    splits = json.loads((v / "specs/_splits.json").read_text()) if (v / "specs/_splits.json").exists() else {}
    return v, timing, splits


def scene_list(v, timing, splits):
    """One or two scenes per beat, in order: (scene_id, beat, start_in_beat, end_in_beat)."""
    out = []
    for b in timing["beats"]:
        if b["id"] in splits:
            cut = splits[b["id"]]
            out.append((b["id"], b, 0.0, cut))
            gid = next(p.stem for p in (v / "specs").glob(b["id"][:2] + "b-*.json"))
            out.append((gid, b, cut, b["duration"]))
        else:
            out.append((b["id"], b, 0.0, b["duration"]))
    return out


def words_for(b, s, e):
    return [{"w": w["w"], "t": round(w["s"] - s, 3)} for w in b["words"] if s - 0.01 <= w["s"] < e]


# -------------------------------------------------------------------- host
def caption_lines(words, max_words=4, max_chars=24):
    lines, cur = [], []
    for w in words:
        cur.append(w)
        text = " ".join(x["w"] for x in cur)
        if ((text.endswith((".", "?", "!", ":")) and len(cur) >= 2) or (text.endswith(",") and len(cur) >= 4)
                or len(cur) >= max_words or len(text) >= max_chars):
            lines.append(cur); cur = []
    if cur:
        lines.append(cur)
    return lines


HOST_CSS = """
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: {W}px; height: {H}px; overflow: hidden; background: #0A1020; }
#root { position: relative; width: {W}px; height: {H}px; overflow: hidden; font-family: Inter, sans-serif; }
#bg { position: absolute; inset: 0; background: radial-gradient(1100px 1300px at 50% -10%, #18244A 0%, #0A1020 62%); }
#grain { position: absolute; inset: 0; opacity: .5; background:
  radial-gradient(700px 700px at 10% 105%, rgba(242,179,61,.06), transparent 70%),
  radial-gradient(600px 800px at 100% 40%, rgba(80,120,255,.05), transparent 70%); }
.cap { position: absolute; left: 0; right: 0; top: {CAP}px; display: flex; justify-content: center; }
.cap span.l { display: inline-block; max-width: {CAPW}px; text-align: center; font: 800 68px/1.18 Montserrat, Inter, sans-serif;
  padding: 12px 26px; border-radius: 18px; background: rgba(10,16,32,.66); }
.cap .w { color: rgba(234,240,248,.45); }
.chap { position: absolute; left: 70px; top: 230px; display: flex; align-items: center; gap: 14px;
  font: 600 30px/1 Inter, sans-serif; color: #93A6C4; letter-spacing: .02em; }
.chap i { display: block; width: 11px; height: 11px; border-radius: 50%; background: #F2B33D; }
#prog { position: absolute; left: 0; bottom: 0; width: {W}px; height: 6px; background: #F2B33D; transform-origin: 0 50%; }
"""


def size(project):
    w, h = json.loads((project / "narration.json").read_text()).get("size", [1080, 1920])
    return int(w), int(h)



def build_host(project, v, timing, splits):
    total = timing["total"]
    spec = json.loads((project / "narration.json").read_text())
    W, H = size(project)
    css = (HOST_CSS.replace("{W}", str(W)).replace("{H}", str(H))
           .replace("{CAP}", str(spec.get("captionTop", 1300))).replace("{CAPW}", str(W - 180)))
    # non-Latin captions (Hindi): the render machine has no system fonts, so ship the woff2s.
    # "fonts": [{"family", "src" (relative to video/), "weight"}], "captionFont": "'Baloo 2'"
    for f in spec.get("fonts", []):
        css = (f"@font-face {{ font-family: '{f['family']}'; src: url('{f['src']}') format('woff2');"
               f" font-weight: {f.get('weight', 400)}; }}\n") + css
    if spec.get("captionFont"):
        css = css.replace("font: 800 68px/1.18 Montserrat,", f"font: 800 68px/1.25 {spec['captionFont']}, Montserrat,")
    body, tl = [], []
    body.append(f'<div id="bg" class="clip" data-start="0" data-duration="{total}" data-track-index="0"></div>')
    body.append(f'<div id="grain" class="clip" data-start="0" data-duration="{total}" data-track-index="1"></div>')

    for sid, b, s, e in scene_list(v, timing, splits):
        start = round(b["start"] + s, 3)
        dur = round(e - s, 3)
        if not (v / "compositions" / f"{sid}.html").exists():
            print(f"  MISSING scene {sid}, leaving a gap"); continue
        body.append(f'<div id="sc-{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html"'
                    f' data-start="{start}" data-duration="{dur}" data-track-index="2"'
                    f' data-width="{W}" data-height="{H}"></div>')

    # chapter label: off by default (a reel is one idea); "chapters": true in narration.json shows it
    chs = timing.get("chapters", []) if spec.get("chapters") is True else []
    for i, c in enumerate(chs):
        cs = c["at"]; ce = chs[i + 1]["at"] if i + 1 < len(chs) else total
        body.append(f'<div id="chap{i}" class="clip chap" data-start="{cs}" data-duration="{round(ce - cs, 3)}"'
                    f' data-track-index="5"><i></i>{html.escape(c["title"])}</div>')
        tl.append(f'tl.fromTo("#chap{i}", {{opacity: 0, x: -16}}, {{opacity: 1, x: 0, duration: 0.5, ease: "power3.out"}}, {cs});')

    # captions: grey words turn white as they are spoken. On by default: reels are watched muted.
    # "burnCaptions": false turns them off (e.g. a YouTube cut that ships an SRT instead).
    burn = spec.get("burnCaptions", True)
    rows = []
    for b in (timing["beats"] if burn else []):
        for line in caption_lines(b["words"]):
            rows.append({"s": b["start"] + line[0]["s"] - 0.05, "e": b["start"] + line[-1]["e"] + 0.35,
                         "words": [(w["w"], b["start"] + w["s"]) for w in line]})
    wid = 0
    for i, r in enumerate(rows):
        e = min(r["e"], rows[i + 1]["s"] - 0.02) if i + 1 < len(rows) else min(r["e"], total)
        d = round(e - r["s"], 3)
        if d < 0.25:
            continue
        spans = []
        for w, t in r["words"]:
            wid += 1
            spans.append(f'<span class="w" id="cw{wid}">{html.escape(w)}</span>')
            tl.append(f'tl.to("#cw{wid}", {{color: "#FFFFFF", duration: 0.12, ease: "none"}}, {round(t, 3)});')
        body.append(f'<div id="cap{i}" class="clip cap" data-start="{round(r["s"], 3)}" data-duration="{d}"'
                    f' data-track-index="4"><span class="l">{" ".join(spans)}</span></div>')

    if spec.get("progressBar", False):
        body.append(f'<div id="progwrap" class="clip" data-start="0" data-duration="{total}" data-track-index="7"><div id="prog"></div></div>')
        tl.append(f'tl.fromTo("#prog", {{scaleX: 0}}, {{scaleX: 1, duration: {total}, ease: "none"}}, 0);')

    mix = v / "assets/audio/mix.wav"
    if mix.exists():
        body.append(f'<audio id="mix" src="assets/audio/mix.wav" data-start="0" data-duration="{total}" data-track-index="20" data-volume="1"></audio>')
    else:
        print("  no assets/audio/mix.wav yet: host has no audio")

    title = html.escape(spec.get("title", project.name))
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<title>{title}</title>
<script src="{GSAP}"></script>
<style>{css}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
{chr(10).join(body)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(tl)}
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
    (v / "index.html").write_text(doc)
    print(f"  host: {total:.1f}s, {len(rows)} caption lines, {wid} words")


def main():
    project = Path(sys.argv[1])
    v, timing, splits = load(project)
    build_host(project, v, timing, splits)


if __name__ == "__main__":
    main()
