#!/usr/bin/env python3
"""Build script.html (a reading page for Sourabh) from script-roman.txt + glosses.json.

Usage: python3 projects/darwaza-hi/make_script_page.py
"""
import html, json, re
from pathlib import Path

here = Path(__file__).parent
src = (here / "script-roman.txt").read_text().splitlines()
gloss = json.loads((here / "glosses.json").read_text()) if (here / "glosses.json").exists() else {}
intro = json.loads((here / "page-intro.json").read_text()) if (here / "page-intro.json").exists() else {}

LINE = re.compile(r"^\[([A-Z_]+),\s*([^,\]]+),\s*([^\]]+)\]\s*(.*)$")
TAG = re.compile(r"\s*\[(F|O|C|F, O|F, C|O, C)\]")
WHO = {"MUMMY": "Mummy", "BETA": "Beta (son)", "COURIER": "Courier"}

out, cont = [], None


def flush():
    global cont
    if cont:
        kind, text = cont
        out.append(f'<p class="{kind}">{html.escape(text)}</p>')
    cont = None


header_done = False
for raw in src:
    s = raw.rstrip()
    if s.startswith("# =====") :
        flush(); header_done = True
        t = s.strip("# =").strip()
        out.append(f"<h2>{html.escape(t)}</h2>")
        continue
    if not header_done:
        continue  # the file header is replaced by page-intro.json
    if not s:
        flush(); continue
    m = LINE.match(s)
    if m:
        flush()
        who, mood, pace, text = m.groups()
        text = TAG.sub("", text).strip()
        g = gloss.get(text, "")
        cls = who.lower()
        out.append(
            f'<div class="line {cls}"><div class="who">{WHO.get(who, who)}'
            f'<span class="mood">{html.escape(mood)}, {html.escape(pace)}</span></div>'
            f'<div class="hi">{html.escape(text)}</div>'
            + (f'<div class="tr">{html.escape(g)}</div>' if g else "")
            + "</div>"
        )
        continue
    if s.startswith("#"):
        body = TAG.sub("", s.lstrip("#").rstrip())
        if body.startswith("   ") and cont:  # continuation of the previous note
            cont = (cont[0], cont[1] + " " + body.strip())
            continue
        flush()
        body = body.strip()
        if body.startswith("SEE:"):
            cont = ("see", body[4:].strip())
        elif body.startswith("VOICE:"):
            cont = ("voice", "Sound of the voice: " + body[6:].strip())
        elif body.startswith("BELL"):
            out.append(f'<p class="bell">&#128276; {html.escape(body)}</p>')
        elif body.startswith("HOLD"):
            out.append(f'<p class="hold">silence {html.escape(body[4:].strip())} s</p>')
        else:
            cont = ("see", body)
flush()

intro_html = "".join(f"<p>{html.escape(p)}</p>" for p in intro.get("paras", []))
notes_html = "".join(f"<li>{html.escape(p)}</li>" for p in intro.get("notes", []))
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Darwaza script</title>
<style>
:root{{--bg:#f7f4ee;--card:#fff;--ink:#1f1d1a;--soft:#6b655c;--m:#b0532c;--b:#2f5fb3;--c:#6a6a6a;--bell:#8a5a00}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Georgia,serif}}
main{{max-width:760px;margin:0 auto;padding:28px 16px 80px}}
h1{{font:700 28px system-ui;margin:0 0 4px}} .sub{{color:var(--soft);font:15px system-ui;margin:0 0 18px}}
.intro{{background:#fff8e6;border-radius:10px;padding:14px 16px;font:15px/1.55 system-ui}} .intro p{{margin:6px 0}}
.intro ul{{margin:8px 0 0 18px;padding:0}}
h2{{font:700 18px system-ui;margin:38px 0 10px;padding-top:14px;border-top:2px solid #ddd6c8}}
.see{{color:var(--soft);font:15px/1.5 system-ui;margin:8px 0}}
.voice{{color:#2a7a3a;font:italic 14px system-ui;margin:6px 0}}
.bell{{color:var(--bell);font:600 14px system-ui;margin:10px 0}}
.hold{{color:#a39c90;font:13px system-ui;margin:4px 0 4px 14px}}
.line{{background:var(--card);border-left:4px solid var(--c);border-radius:8px;padding:9px 13px;margin:10px 0;box-shadow:0 1px 2px #0001}}
.line.mummy{{border-color:var(--m)}} .line.beta{{border-color:var(--b)}}
.who{{font:700 12px system-ui;letter-spacing:.04em;text-transform:uppercase;color:var(--c)}}
.mummy .who{{color:var(--m)}} .beta .who{{color:var(--b)}}
.mood{{font-weight:400;text-transform:none;letter-spacing:0;color:#9a9388;margin-left:8px}}
.hi{{font-size:19px;margin-top:2px}} .tr{{color:var(--soft);font-style:italic;font-size:15px}}
</style></head><body><main>
<h1>Darwaza</h1><p class="sub">{html.escape(intro.get("sub", ""))}</p>
<div class="intro">{intro_html}<ul>{notes_html}</ul></div>
{''.join(out)}
</main></body></html>"""
(here / "script.html").write_text(page)
print(here / "script.html")
