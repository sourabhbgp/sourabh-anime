#!/usr/bin/env python3
"""Build stories.html: every Chhota Sourabh script with its scores, for Sourabh to read."""
import html
import subprocess
from pathlib import Path

HERE = Path(__file__).parent

# (id, title, file, status, R1 [dir, codex, panel], R2 [dir, codex, panel] or None, verdict)
STORIES = [
    ("S7", "Nani ki chappal", "v2/S7.md", "pass", [7.8, 7.2, 8.3], [7.5, 8.0, 7.7],
     "Only script above 7.5 with every reviewer. Reel six's engine (the elder who wants to stay) as comedy. "
     "Best share. Costly: three people, a younger Nani needs new art; the chappal foot switch may not read on a phone."),
    ("S4", "Bhagwan ji, katti", "v2/S4.md", "pass", [7.2, 7.4, 8.3], [7.5, 7.4, 8.3],
     "Best kid bargaining and the best felt Mummy beat (she checks his hands, never mentions the bangle). "
     "Weak: Mummy is only a voice for 22 s, and she goes back to the mixer after glass breaks."),
    ("S2", "Mummy ka naam", "v2/S2.md", "pass", [7.6, 6.2, 7.0], [8.0, 7.1, 7.7],
     "Cheapest to make, a strong triple at the end. Weak: the opening explains too much (Codex); "
     "'Seema' is a placeholder name you pick."),
    ("S3", "Pyaaz ko jail", "v2/S3.md", "split", [8.0, 7.8, 7.0], [7.0, 7.8, 6.3],
     "Best ending (his own law jails him) and the best picture joke. Weak: 'onion made Mummy cry' is the oldest gag; "
     "the 25 year old viewer scrolled at 8 s."),
    ("S1", "Guthli", "v2/S1.md", "dropped", [7.3, 6.6, 7.7], [6.5, 6.7, 6.3],
     "Dropped: mild laughs, one Mummy line pure explanation, and it needs mango season."),
    ("S6", "Translator", "v1/S6.md", "dropped", [7.0, 5.8, 6.7], None,
     "Dropped after round 1 (from reel eight, Totli zabaan): works only by making Papa look useless."),
    ("S5", "Mujhe kyun nahi le gaye?", "v1/S5.md", "dropped", [6.6, 6.9, 5.7], None,
     "Dropped after round 1: the wedding-photo question is an old meme; the 25 year old viewer scrolled at 8 s."),
]

LABEL = {"pass": "Above 7.5", "split": "Split", "dropped": "Dropped"}


def avg(xs):
    return sum(xs) / len(xs)


def cls(x):
    return "hi" if x >= 7.5 else ("mid" if x >= 7.0 else "lo")


def score_cells(r):
    if not r:
        return '<td class="na" colspan="4">not re-scored</td>'
    cells = "".join(f'<td class="{cls(x)}">{x:.1f}</td>' for x in r)
    a = avg(r)
    return cells + f'<td class="{cls(a)} avg">{a:.1f}</td>'


def md_to_html(path):
    text = (HERE / path).read_text()
    lines = text.splitlines()
    if lines and lines[0].startswith("# "):
        lines = lines[1:]  # we print our own title
    return subprocess.run(["pandoc", "-f", "gfm", "-t", "html"], input="\n".join(lines),
                          capture_output=True, text=True, check=True).stdout


rows, sections, nav = [], [], []
for sid, title, f, status, r1, r2, verdict in STORIES:
    rows.append(f'<tr class="{status}"><td><a href="#{sid}">{sid}</a></td><td class="t">{html.escape(title)}</td>'
                f'{score_cells(r1)}{score_cells(r2)}<td><span class="tag {status}">{LABEL[status]}</span></td></tr>')
    nav.append(f'<a class="{status}" href="#{sid}">{sid} {html.escape(title)}</a>')
    latest = r2 or r1
    sections.append(f"""
<section id="{sid}" class="story {status}">
  <header>
    <div class="kicker">{sid} · <span class="tag {status}">{LABEL[status]}</span> · from {f.split('/')[0]}</div>
    <h2>{html.escape(title)}</h2>
    <div class="scores">
      <div><b class="{cls(latest[0])}">{latest[0]:.1f}</b><span>Director</span></div>
      <div><b class="{cls(latest[1])}">{latest[1]:.1f}</b><span>Codex viewer</span></div>
      <div><b class="{cls(latest[2])}">{latest[2]:.1f}</b><span>3-viewer panel</span></div>
      <div class="big"><b class="{cls(avg(latest))}">{avg(latest):.1f}</b><span>Average</span></div>
    </div>
    <p class="verdict">{html.escape(verdict)}</p>
  </header>
  <div class="body">{md_to_html(f)}</div>
</section>""")

page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Chhota Sourabh: all scripts and scores</title>
<style>
:root{{--bg:#faf7f2;--ink:#2a2420;--soft:#6f6259;--line:#e6ddd2;--card:#fff;--hi:#1f7a4d;--mid:#b7791f;--lo:#b4443a;--accent:#d9822b}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}}
nav{{position:sticky;top:0;z-index:5;background:rgba(250,247,242,.95);backdrop-filter:blur(6px);border-bottom:1px solid var(--line);
  padding:10px 24px;display:flex;gap:8px;flex-wrap:wrap}}
nav a{{text-decoration:none;font-size:13px;padding:4px 10px;border-radius:99px;border:1px solid var(--line);color:var(--ink);background:#fff}}
nav a.pass{{border-color:var(--hi);color:var(--hi)}} nav a.dropped{{opacity:.55}}
main{{max-width:1080px;margin:0 auto;padding:32px 24px 80px}}
h1{{font-size:32px;margin:0 0 4px}} .sub{{color:var(--soft);margin:0 0 24px}}
table{{border-collapse:collapse;width:100%;font-size:14px}}
.summary{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;overflow-x:auto}}
.summary th,.summary td{{padding:7px 9px;border-bottom:1px solid var(--line);text-align:center;white-space:nowrap}}
.summary td.t{{text-align:left;font-weight:600}} .summary tr.dropped{{opacity:.6}}
.summary .avg{{font-weight:700}} .summary .na{{color:var(--soft);font-style:italic}}
.hi{{color:var(--hi)}} .mid{{color:var(--mid)}} .lo{{color:var(--lo)}}
.tag{{font-size:12px;font-weight:600;padding:2px 8px;border-radius:99px;background:#eee;color:var(--soft)}}
.tag.pass{{background:#e3f3ea;color:var(--hi)}} .tag.split{{background:#fbefd9;color:var(--mid)}} .tag.dropped{{background:#f6e3e1;color:var(--lo)}}
.notes{{color:var(--soft);font-size:14px;margin-top:14px}}
.story{{background:var(--card);border:1px solid var(--line);border-radius:16px;margin-top:36px;overflow:hidden}}
.story.pass{{border-top:5px solid var(--hi)}} .story.split{{border-top:5px solid var(--mid)}} .story.dropped{{border-top:5px solid var(--lo)}}
.story header{{padding:22px 26px 6px}}
.kicker{{font-size:13px;color:var(--soft)}} .story h2{{font-size:28px;margin:4px 0 12px}}
.scores{{display:flex;gap:12px;flex-wrap:wrap}}
.scores div{{background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:8px 14px;min-width:110px}}
.scores b{{display:block;font-size:24px;line-height:1.1}} .scores span{{font-size:12px;color:var(--soft)}}
.scores .big{{border-color:var(--accent)}}
.verdict{{background:#fff8ee;border-left:4px solid var(--accent);padding:10px 14px;border-radius:6px;margin:16px 0 8px}}
.body{{padding:0 26px 24px;overflow-x:auto}}
.body h2{{font-size:19px;margin:26px 0 8px;border-bottom:1px solid var(--line);padding-bottom:4px}}
.body table{{margin:10px 0;font-size:14px}}
.body th{{background:var(--bg);text-align:left}}
.body th,.body td{{border:1px solid var(--line);padding:7px 9px;vertical-align:top}}
.body td:nth-child(1){{white-space:nowrap;color:var(--soft);font-size:13px}}
.body td:nth-child(3){{font-weight:600;min-width:240px}}
.body td:nth-child(4){{color:var(--soft);font-style:italic}}
.body code{{background:none;font-family:inherit;font-size:inherit}}
</style></head><body>
<nav>{''.join(nav)}</nav>
<main>
<h1>Chhota Sourabh: all 7 scripts</h1>
<p class="sub">Family comedy, 46 to 56 s. Writer: Fable. Each round was scored blind by three reviewers: an Opus director,
Codex as a fast-scrolling viewer, and a panel of three viewers (a mother about 30, a son about 25, a mother about 45).
The bar was 7.5. 26 Nov 2026.</p>
<div class="summary"><table>
<tr><th></th><th></th><th colspan="4">Round 1</th><th colspan="4">Round 2 (after fixes, fresh reviewers)</th><th></th></tr>
<tr><th>#</th><th style="text-align:left">Story</th><th>Director</th><th>Codex</th><th>Panel</th><th>Avg</th>
<th>Director</th><th>Codex</th><th>Panel</th><th>Avg</th><th>Status</th></tr>
{''.join(rows)}
</table>
<p class="notes">Green is 7.5 or more, amber 7.0 to 7.4, red under 7.0. Scores move about 0.5 between rounds on noise alone,
so treat them as a guide; your read decides. S1 to S4 and S7 are shown in their fixed round 2 version; S5 and S6 in round 1.</p>
</div>
{''.join(sections)}
</main></body></html>"""

(HERE / "stories.html").write_text(page)
print(HERE / "stories.html")
