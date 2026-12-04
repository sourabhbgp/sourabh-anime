"""Build voice/listen.html: the whole reel's voices, one row per scene, plus the casting auditions side by side.

Usage: python3 page.py   (after join.py has written dialogue-full.json and dialogue-full-B.json)
Reads: dialogue-full.json, dialogue-full-B.json, auditions.json (casting options), ../script-roman.txt (glosses),
qa/verdicts.json (my pick and the reason per casting question).
"""
import html, json, re
from pathlib import Path

here = Path(__file__).resolve().parents[1]
A = json.loads((here / "dialogue-full.json").read_text())
B = json.loads((here / "dialogue-full-B.json").read_text()) if (here / "dialogue-full-B.json").exists() else None
aud = json.loads((here / "auditions.json").read_text())

gloss = {}
for raw in (here.parent / "script-roman.txt").read_text().splitlines():
    m = re.match(r"\[([A-Z]+), \w+, \w+\] (.+?)\s{2,}\((.+?)\)", raw.strip())
    if m:
        key = re.sub(r"\[[^\]]*\]\s*", "", m.group(2)).strip()[:18]
        gloss[(m.group(1), key)] = m.group(3)

TITLES = {"s01": "1. Hook: the bell and the fall", "s02": "2. The same bell, years earlier",
          "s03": "3. The day he left", "s04": "4. Far away", "s05": "5. Work, and the calls stop",
          "s06": "6. The lane boys, and why she runs", "s07": "7. The fall, her side", "s08": "8. Her mind goes home",
          "s09": "9. For once, he calls", "s10": "10. He comes home"}
AGE = {"s01": "Mummy 68", "s02": "Mummy 30, Beta 7", "s03": "Mummy 48, Beta 25", "s04": "Beta 25 (phone)",
       "s05": "Mummy about 55, Beta about 30", "s06": "Mummy about 65, small lane boy", "s07": "Mummy 68",
       "s08": "Mummy 68, lane boys", "s09": "Mummy 68 (phone), Beta 45", "s10": "Mummy 68, Beta 45"}
WHO = {"MUMMY": "Mummy", "BETA": "Beta", "CHHOTA": "Beta at 7", "LANEBOY": "Lane boy (ringleader)",
       "SMALLBOY": "Smallest lane boy"}


def t(x):
    return f"{int(x // 60)}:{x % 60:04.1f}"


def clean(s):
    return html.escape(re.sub(r"\s+", " ", s))


rows = []
for sc in A["scenes"]:
    beats = [b for b in A["beats"] if b["scene"] == sc["id"]]
    over = sc["length"] - sc["planned"]
    note = f"{sc['length']:.1f} s (planned {sc['planned']} s{', ' + f'{over:+.1f}' if abs(over) >= 0.5 else ''})"
    lines = []
    for b in beats:
        said = re.sub(r"\[[^\]]*\]\s*", "", b["text"]).strip()
        if not re.sub(r"[.\s]", "", said):  # nonverbal (giggle, sobs): the API needs "..." as text
            said, b["match"] = "", None
        cues = " ".join(re.findall(r"\[[^\]]*\]", b["text"]))
        g = gloss.get((b["speaker"], said[:18]), "")
        heard = "" if b["match"] is None else f"<span class='h'>Whisper heard: {clean(b['heard'])} ({b['match']:.2f})</span>"
        phone = " <span class='tag'>phone filter in the mix</span>" if b.get("phone") else ""
        lines.append(f"""<div class="line"><div class="who">{WHO.get(b['speaker'], b['speaker'])}</div>
<div class="txt"><b>{clean(said) if said else '<i>(no words)</i>'}</b> <span class='cue'>{clean(cues)}</span>{phone}<br>
<span class='g'>{clean(g)}</span><br>{heard}</div>
<div class="pl"><audio controls preload="none" src="../media/voice/{b['id']}.wav"></audio>
<span class="meta">at {t(b['start'])} · {b['duration']:.1f} s · take {b['take']}</span></div></div>""")
    rows.append(f"""<section><h2>{TITLES[sc['id']]} <span class="age">{AGE[sc['id']]}</span></h2>
<div class="sub">{t(sc['start'])} to {t(sc['end'])} · {note}</div>{''.join(lines)}</section>""")

auds = []
for q in aud["questions"]:
    opts = []
    for o in q["options"]:
        clips = "".join(f"<div class='clip'><span>{html.escape(c['label'])}</span><audio controls preload='none' "
                        f"src='{c['src']}'></audio></div>" for c in o["clips"])
        pick = " pick" if o.get("pick") else ""
        opts.append(f"<div class='opt{pick}'><h4>{html.escape(o['name'])}{' · my pick' if o.get('pick') else ''}</h4>"
                    f"<p>{html.escape(o['note'])}</p>{clips}</div>")
    auds.append(f"<div class='q'><h3>{html.escape(q['title'])}</h3><p class='why'>{html.escape(q['why'])}</p>"
                f"<div class='opts'>{''.join(opts)}</div></div>")

full_b = ""
if B:
    full_b = f"""<div class="full"><b>Version B</b>: old Mummy (scenes 1, 6 to 10) in Dulari's voice, everything else the
same. {t(B['total'])}<br><audio controls preload="none" src="dialogue-full-B.wav"></audio></div>"""

page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Darwaza: the voices</title>
<style>
body{{font:16px/1.45 -apple-system,Segoe UI,sans-serif;max-width:1100px;margin:24px auto;padding:0 18px;color:#222;background:#faf8f5}}
h1{{margin:0 0 4px}} .lead{{color:#555;margin:0 0 18px}}
.full{{background:#fff;border:1px solid #ddd;border-radius:10px;padding:12px 16px;margin:10px 0}}
.full audio{{width:100%;margin-top:6px}}
.q{{background:#fff;border:1px solid #ddd;border-radius:10px;padding:12px 16px;margin:14px 0}}
.q h3{{margin:0 0 4px}} .why{{color:#555;margin:0 0 8px;font-size:14px}}
.opts{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px}}
.opt{{border:1px solid #e3e0da;border-radius:8px;padding:8px 10px}} .opt.pick{{border:2px solid #2a7d4f}}
.opt h4{{margin:0 0 4px}} .opt p{{margin:0 0 6px;font-size:13px;color:#555}}
.clip span{{font-size:12px;color:#666;display:block}} .clip audio{{width:100%;height:32px}}
section{{background:#fff;border:1px solid #ddd;border-radius:10px;padding:10px 16px;margin:14px 0}}
h2{{margin:4px 0 0;font-size:19px}} .age{{font-weight:normal;color:#777;font-size:14px}} .sub{{color:#888;font-size:13px;margin-bottom:6px}}
.line{{display:grid;grid-template-columns:150px 1fr 320px;gap:10px;padding:8px 0;border-top:1px solid #f0ede8;align-items:center}}
.who{{font-weight:600}} .g{{color:#666;font-size:14px}} .cue{{color:#a06a00;font-size:13px}} .h{{color:#999;font-size:12px}}
.tag{{background:#eef;border-radius:4px;padding:0 5px;font-size:12px;color:#448}}
.pl audio{{width:100%;height:34px}} .meta{{font-size:12px;color:#999}}
</style></head><body>
<h1>Darwaza: the voices</h1>
<p class="lead">Every line of the approved script, in order, at the planned scene times. Voices only (no music, no sound
effects); the silences are the planned holds and actions. Phone lines are recorded clean (the phone filter comes in the mix).</p>
<div class="full"><b>The whole reel, version A</b> (the cast as planned: Kahani at every age). {t(A['total'])}<br>
<audio controls preload="none" src="dialogue-full.wav"></audio></div>
{full_b}
<h2 style="margin-top:22px">Your picks: casting</h2>
{''.join(auds)}
<h2 style="margin-top:22px">Line by line (version A)</h2>
{''.join(rows)}
</body></html>"""
(here / "listen.html").write_text(page)
print("wrote", here / "listen.html")
