#!/usr/bin/env python3
"""Live page of the final-video work: every image and render, newest first, as it lands (Sourabh 2026-10-27: see the
work live so a wrong direction is stopped early). Writes live.html next to this file; the page reloads itself.
STATUS.txt (one or two lines) is shown at the top: what is being made right now.
notes.json ({"art/local/S1-00-hd.png": "rejected: crying"}) adds a note under any file.

Usage: python3 live.py            # build once
       python3 live.py --watch    # rebuild when anything changes (light: a stat scan every 4 s)
"""
import html, json, subprocess, sys, time
from datetime import datetime
from pathlib import Path

F = Path(__file__).resolve().parent
SKIP_DIRS = ("frames", "uploads", "tmp", "fr")          # per-frame render folders and upload copies
SKIP_PARTS = ("-raw", "-pad", "-up", "-mid", "-x.png")
E = html.escape


def items():
    out = []
    for p in (list((F / "art").rglob("*.png")) + list((F / "render").rglob("*.mp4"))
              + list((F / "video/assets/img").rglob("*.png"))):
        rel = p.relative_to(F)
        if any(s in part for part in rel.parts[:-1] for s in SKIP_DIRS) or any(s in p.name for s in SKIP_PARTS):
            continue
        out.append((p.stat().st_mtime, rel))
    return sorted(out, reverse=True)


def activity(n=12):
    """The latest changed files of any kind (scripts, compositions, frames): proof that work is moving."""
    fs = [p for p in F.rglob("*") if p.is_file() and "node_modules" not in p.parts and ".thumbs" not in p.parts and p.name not in ("live.html",)]
    fs = sorted(fs, key=lambda p: p.stat().st_mtime, reverse=True)[:n]
    return "".join(f"<li>{datetime.fromtimestamp(p.stat().st_mtime).strftime('%H:%M:%S')} · {E(str(p.relative_to(F)))}</li>"
                   for p in fs)


def thumb(p):
    """A small JPEG preview (480 px wide) so Chrome never holds dozens of full-HD PNGs in memory."""
    t = F / ".thumbs" / (str(p.relative_to(F)).replace("/", "__") + ".jpg")
    if not t.exists() or t.stat().st_mtime < p.stat().st_mtime:
        t.parent.mkdir(exist_ok=True)
        subprocess.run(["sips", "-Z", "480", "-s", "format", "jpeg", str(p), "--out", str(t)], capture_output=True)
    return str(t.relative_to(F))


def build():
    notes = json.loads((F / "notes.json").read_text()) if (F / "notes.json").exists() else {}
    status = (F / "STATUS.txt").read_text().strip() if (F / "STATUS.txt").exists() else ""
    cards, older = [], []
    for n, (t, rel) in enumerate(items()):
        if n >= 24:
            older.append(f'<li><a href="{E(str(rel))}" target="_blank">{E(str(rel))}</a> · {datetime.fromtimestamp(t).strftime("%H:%M")}</li>')
            continue
        r = str(rel)
        when = datetime.fromtimestamp(t).strftime("%H:%M")
        media = (f'<video src="{E(r)}" controls preload="none"></video>' if r.endswith(".mp4")
                 else f'<a href="{E(r)}" target="_blank"><img src="{E(thumb(F / rel))}" loading="lazy" alt=""></a>')
        note = notes.get(r, "")
        bad = note.lower().startswith(("rejected", "fail"))
        cards.append(f'<figure class="{"bad" if bad else ""}">{media}<figcaption><b>{E(rel.name)}</b>'
                     f'<span>{E(str(rel.parent))} · {when}</span>{f"<em>{E(note)}</em>" if note else ""}</figcaption></figure>')
    page = f"""<!doctype html><meta charset="utf-8"><title>Reel 8 hook: live work</title>
<meta http-equiv="refresh" content="20">
<style>
:root{{--bg:#f2f3f5;--fg:#1c1f26;--mut:#5b6170;--card:#fff;--rule:#d6d9df;--acc:#b07800;--bad:#c0392b}}
@media (prefers-color-scheme:dark){{:root{{--bg:#14161b;--fg:#e7e9ee;--mut:#9aa1af;--card:#1d2027;--rule:#2d313a;--acc:#f0b429;--bad:#ff6b5b}}}}
body{{background:var(--bg);color:var(--fg);font:15px/1.45 system-ui,sans-serif;margin:0;padding:20px 16px}}
h1{{font-size:22px;margin:0 0 6px}}.status{{background:var(--card);border:1px solid var(--rule);border-left:4px solid var(--acc);
border-radius:6px;padding:10px 14px;margin:0 0 16px;white-space:pre-wrap;max-width:1200px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:12px}}
figure{{margin:0;background:var(--card);border:1px solid var(--rule);border-radius:6px;overflow:hidden}}
figure.bad{{border-color:var(--bad);opacity:.6}}
img,video{{width:100%;display:block;background:#000}}figcaption{{padding:8px 10px;display:flex;flex-direction:column;gap:2px}}
figcaption span{{color:var(--mut);font-size:13px}}figcaption em{{color:var(--acc);font-style:normal;font-size:13px}}
figure.bad figcaption em{{color:var(--bad)}}
</style>
<h1>Reel 8 hook: live work</h1>
<div class="status">{E(status) or "Idle."}</div>
<p style="color:var(--mut);margin:0 0 12px">Newest first · reloads every 20 s · click an image for full size · latest {len(cards)} shown · updated {datetime.now().strftime("%H:%M:%S")}</p>
<details open><summary style="cursor:pointer;color:var(--mut)">Latest file changes (any kind)</summary>
<ul style="color:var(--mut);font-size:13px;columns:2;max-width:1200px">{activity()}</ul></details>
<div class="grid">{"".join(cards)}</div>
<details><summary style="cursor:pointer;color:var(--mut);margin-top:16px">Older items ({len(older)}), links only</summary><ul style="font-size:13px">{"".join(older)}</ul></details>"""
    (F / "live.html").write_text(page)


if __name__ == "__main__":
    build()
    if "--watch" in sys.argv:
        last = None
        while True:
            state = [(t, str(r)) for t, r in items()] + [(activity(),)] + [
                (p.stat().st_mtime, p.name) for p in (F / "STATUS.txt", F / "notes.json") if p.exists()]
            if state != last:
                build()
                last = state
            time.sleep(4)
