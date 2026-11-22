"""Builds listen.html for v3b (main player, scene markers) with v3 kept as a second player, and adds word times to
timing-v3b.json: v3b moves whole lines and never changes inside one, so v3's Whisper words are shifted by each line's move.
Run after mix_v3b.py (and after make_listen.py has put words_heard in timing.json):
    ../../../../.venv-voice/bin/python make_listen_v3b.py
Serve with: python3 ../../../../scripts/serve_listen.py . 8770   then open http://127.0.0.1:8770/listen.html"""
import json, re, time, html
T = json.load(open("timing-v3b.json")); B = T["beats"]
T3 = json.load(open("timing.json")); old = {L["id"]: L for L in T3["lines"]}
for L in T["lines"]:
    o = old[L["id"]]; d = L["start"] - o["start"]
    L["words_heard"] = [{"w": w["w"], "s": round(w["s"] + d, 2), "e": round(w["e"] + d, 2)} for w in o.get("words_heard", [])]
T["words_note"] = "words_heard: what Whisper heard on the v3 voice stem, moved with each line (v3b moves whole lines only), on the reel clock, in its own Latin spelling (a check that every line reads, not lip-sync data)"
json.dump(T, open("timing-v3b.json", "w"), indent=1)
J3 = json.load(open("timing-joins.json")); J3b = json.load(open("timing-v3b-joins.json"))

NEW = {"S3a", "S3b", "F1", "E1try", "E1", "E2", "E3laugh", "E3"}
TRIM = {"H": "the last 'aayi!' cut to 'aay...' by the box", "S1c": "'wahan heater hai, jacket hai' cut out"}
LBL = {"bell1": "BELL 1, frame 0", "box_trip": "her toes hit his parcel; 'aay...' breaks", "knock": "forehead on the wall", "breath_slow": "one slow breath; still on the floor",
       "glasses": "glasses on the tiles", "body": "she settles; the world goes muffled; HOLD 3.3 s", "bell2": "BELL 2, far, muffled", "dissolve1": "the dissolve to the past (1.6 s)",
       "horn": "taxi horn", "car_door": "taxi door", "M_in": "the bansuri enters", "door_shut": "she shuts the door; HOLD on her palm",
       "dissolve2": "dissolve out of the palm (1.3 s)", "bell3": "BELL 3", "hug": "she hugs the box; HOLD", "ring1": "her phone rings (years later)", "therm": "thermometer face down; HOLD",
       "call_drop": "the line dies; HOLD (the bansuri breathes)", "bell4": "BELL 4", "box_set": "the box on the stack, unopened",
       "clock_on": "Scene 3a: the clock starts", "bell5": "BELL 5: she lets it ring (SLOW 2)", "scrape": "her foot drags the box in",
       "chime": "Scene 3b: the voice note", "comb": "the comb, her bangles again", "light_dies": "the bansuri's last note dies with the light",
       "bell6": "BELL 1 again", "thud2": "the floor: hard in on the thud, no music", "rings": "the call: the Scene 2 ringtone",
       "ring_cut": "the ring stops mid-ring; nobody", "M2": "the bansuri returns (the days)", "clock_stop": "the clock stops",
       "M_widest": "the naap: the bansuri opens, a tanpura under it", "laugh2": "the zoom out begins; her small laugh",
       "bell7": "BELL 6: she does not turn", "black": "BELL 7: black; the last note"}
marks = []
for k, t in LBL.items():
    v = B.get(k)
    if k == "M2": v = [c for c in T["music"]["cues"] if c["id"] == "M2"][0]["reel"][0]
    if v is None: continue
    marks.append((v[0] if isinstance(v, list) else v, t))
marks.sort()
over = [s for s in T["scenes"] if s["over_cap"] > 0.02]
SC = "".join(f'<button data-t="{s["start"]}"><b>{s["id"]}</b> {html.escape(s["title"])}<span>{s["start"]:.1f} s, {s["length"]:.1f} s'
             f'{" (cap " + str(s["cap"]) + ", over " + format(s["over_cap"], ".2f") + ")" if s["over_cap"] > 0.02 else ""}</span></button>' for s in T["scenes"])
SEG = "".join(f'<div class="seg s{i % 2}" style="left:{s["start"] / T["length"] * 100:.3f}%;width:{s["length"] / T["length"] * 100:.3f}%" data-t="{s["start"]}">{s["id"]}</div>' for i, s in enumerate(T["scenes"]))
MUS = "".join(f'<div class="mus" style="left:{c["reel"][0] / T["length"] * 100:.3f}%;width:{(c["reel"][1] - c["reel"][0]) / T["length"] * 100:.3f}%" title="{html.escape(c["what"])}"></div>' for c in T["music"]["cues"] if c["id"] in ("M1", "M2", "M3", "M4"))
LINES = "".join(
    f'<p data-t="{L["start"]}" data-e="{L["end"]}"><span class="tm">{L["start"]:6.2f}</span><span class="sc">{L["scene"]}</span>'
    f'<span class="who {L["speaker"][0]}">{L["speaker"]}</span>{html.escape(L["text"])}'
    f'{"<span class=tag>NEW</span>" if L["id"] in NEW else ""}{("<span class=tag2>" + TRIM[L["id"]] + "</span>") if L["id"] in TRIM else ""}</p>'
    for L in T["lines"])
MARKS = "".join(f'<li data-t="{t}"><span class="tm">{t:6.2f}</span>{html.escape(x)}</li>' for t, x in marks)
v = int(time.time())
SC3 = "".join(f'<button data-t3="{s["start"]}"><b>{s["id"]}</b><span>{s["start"]:.1f} s</span></button>' for s in T3["scenes"])
def jrow(a, b):
    f = lambda r: (f'{r["first_voice"] - r["at"]:+.2f} s' if r["first_voice"] is not None else "no voice")
    return (f'<tr><td>{html.escape(a["join"])}</td><td>{a["quiet_len"]:.2f} s / {f(a)}</td><td>{b["quiet_len"]:.2f} s / {f(b)}</td>'
            f'<td><button data-t="{max(0, b["at"] - 3)}">play v3b</button> <button data-t3="{max(0, a["at"] - 3)}">play v3</button></td></tr>')
JT = "".join(jrow(a, b) for a, b in zip(J3, J3b))
page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Darwaza v3b audio</title>
<style>
:root {{ --bg:#0f1418; --card:#182027; --ink:#e8edf1; --dim:#93a1ad; --her:#e7a3c0; --him:#8fc4ef; --cou:#c9b48a; --beat:#f2c46b; --line:#2a3540; --mus:#7fd1a8; }}
* {{ box-sizing:border-box; }} body {{ margin:0; background:var(--bg); color:var(--ink); font:16px/1.5 system-ui,-apple-system,Segoe UI,sans-serif; }}
main {{ max-width:960px; margin:0 auto; padding:24px 16px 80px; }}
h1 {{ font-size:22px; margin:0 0 4px; }} .sub {{ color:var(--dim); margin:0 0 14px; font-size:14px; }}
audio {{ width:100%; margin:8px 0; }}
.bar {{ position:relative; height:58px; background:var(--card); border-radius:8px; cursor:pointer; overflow:hidden; }}
.seg {{ position:absolute; top:0; height:34px; font-size:11px; color:var(--dim); padding:4px; border-right:1px solid var(--line); }}
.seg.s0 {{ background:#1d2730; }} .seg.s1 {{ background:#212d37; }}
.mus {{ position:absolute; top:40px; height:8px; background:var(--mus); opacity:.7; border-radius:3px; }}
#head {{ position:absolute; top:0; bottom:0; width:2px; background:var(--beat); left:0; }}
.legend {{ font-size:12px; color:var(--dim); margin:4px 0 14px; }} .legend i {{ display:inline-block; width:18px; height:6px; background:var(--mus); margin-right:6px; vertical-align:middle; }}
.scenes {{ display:flex; flex-wrap:wrap; gap:6px; margin:8px 0 18px; }}
.scenes button {{ background:var(--card); color:var(--ink); border:1px solid var(--line); border-radius:8px; padding:6px 10px; font:inherit; font-size:14px; cursor:pointer; text-align:left; }}
.scenes button span {{ display:block; font-size:11px; color:var(--dim); }}
h2 {{ font-size:16px; margin:22px 0 8px; color:var(--dim); font-weight:600; }}
.lines p {{ margin:3px 0; padding:4px 8px; border-radius:6px; cursor:pointer; font-size:17px; }}
.lines p.on {{ background:#26333e; }}
.tm {{ font:12px ui-monospace,monospace; color:var(--dim); margin-right:8px; }} .sc {{ font-size:11px; color:var(--dim); margin-right:8px; display:inline-block; width:30px; }}
.who {{ font-size:12px; font-weight:700; letter-spacing:.04em; margin-right:8px; }} .who.M {{ color:var(--her); }} .who.B {{ color:var(--him); }} .who.C {{ color:var(--cou); }}
.tag {{ font-size:11px; color:var(--beat); border:1px solid var(--beat); border-radius:4px; padding:0 4px; margin-left:8px; }}
.tag2 {{ font-size:11px; color:var(--dim); border:1px solid var(--line); border-radius:4px; padding:0 4px; margin-left:8px; }}
ul.marks {{ list-style:none; padding:0; margin:0; columns:2; column-gap:24px; font-size:14px; }} ul.marks li {{ cursor:pointer; padding:2px 0; break-inside:avoid; }}
ul.marks li.on {{ color:var(--beat); }}
.note {{ background:var(--card); border-radius:8px; padding:10px 12px; font-size:14px; color:var(--dim); }}
table {{ width:100%; border-collapse:collapse; font-size:14px; }} td,th {{ border-bottom:1px solid var(--line); padding:6px 4px; text-align:left; vertical-align:top; }}
th {{ color:var(--dim); font-weight:600; }} td button, .scenes3 button {{ background:var(--card); color:var(--ink); border:1px solid var(--line); border-radius:6px; padding:3px 8px; font:inherit; font-size:12px; cursor:pointer; margin:2px 0; }}
.scenes3 {{ display:flex; flex-wrap:wrap; gap:4px; margin:6px 0; }} .scenes3 button span {{ color:var(--dim); margin-left:4px; }}
.tablewrap {{ overflow-x:auto; }}
@media (max-width:640px) {{ ul.marks {{ columns:1; }} .lines p {{ font-size:15px; }} }}
</style></head><body><main>
<h1>Darwaza v3b: the complete audio, pace fixed</h1>
<p class="sub">The whole reel, {T["length"]:.1f} s ({int(T["length"] // 60)}:{T["length"] % 60:04.1f}; v3 was {T3["length"]:.1f} s). The fall now lies still 3.3 s before a slow 1.6 s dissolve into the past, and every rushed join got a breath. No line, take or voice speed changed. Click a scene, a line or a mark to jump.</p>
<audio id="a" controls preload="auto" src="darwaza-v3b-mix.mp3?v={v}"></audio>
<div class="bar" id="bar">{SEG}{MUS}<div id="head"></div></div>
<div class="legend"><i></i>the bansuri (silent in the hook, on the floor and in the call)</div>
<div class="scenes">{SC}</div>
<h2>The joins: quiet hold before the next scene / first voice after the cut</h2>
<div class="tablewrap"><table><tr><th>Join</th><th>v3</th><th>v3b</th><th></th></tr>{JT}</table></div>
<p class="sub">Measured from the stems (PACE-NOTES.md). "Quiet" = no voice or story sound within 35 dB of her speech level. Hook: v3 has the ear ring sounding through the cut, so its quiet reads 0; her young voice came 0.5 s BEFORE the cut there.</p>
<h2>Lines (NEW = recorded for v3)</h2><div class="lines" id="lines">{LINES}</div>
<h2>What you hear when</h2><ul class="marks" id="marks">{MARKS}</ul>
<h2>v3 (before), for comparison</h2>
<audio id="a3" controls preload="none" src="darwaza-v3-mix.mp3?v={v}"></audio>
<div class="scenes3">{SC3}</div>
<h2>Notes</h2><div class="note">Length {T["length"]:.2f} s (the wall is 126). Over the cap: {", ".join(f'{s["id"]} by {s["over_cap"]:.2f} s' for s in over) or "none"}.
Loudness {"-14 LUFS"}, phone and mono checked. The bell is retuned to E and G# so it sits inside the bansuri's raga.</div>
</main>
<script>
const a=document.getElementById('a'), bar=document.getElementById('bar'), head=document.getElementById('head'), L={T["length"]};
function go(t){{ a.currentTime=t; a.play(); }}
const a3=document.getElementById('a3');
document.querySelectorAll('[data-t3]').forEach(el=>el.addEventListener('click',e=>{{ e.stopPropagation(); a.pause(); a3.currentTime=parseFloat(el.dataset.t3); a3.play(); }}));
a3.addEventListener('play',()=>a.pause()); a.addEventListener('play',()=>a3.pause());
document.querySelectorAll('[data-t]').forEach(el=>{{ if(el.classList.contains('seg')) return; el.addEventListener('click',e=>{{ e.stopPropagation(); go(parseFloat(el.dataset.t)); }}); }});
bar.addEventListener('click',e=>{{ const r=bar.getBoundingClientRect(); go((e.clientX-r.left)/r.width*L); }});
const ps=[...document.querySelectorAll('#lines p')], ms=[...document.querySelectorAll('#marks li')];
a.addEventListener('timeupdate',()=>{{ const t=a.currentTime; head.style.left=(t/L*100)+'%';
  ps.forEach(p=>p.classList.toggle('on', t>=+p.dataset.t-0.05 && t<=+p.dataset.e+0.2));
  let k=-1; ms.forEach((m,i)=>{{ if(t>=+m.dataset.t) k=i; }}); ms.forEach((m,i)=>m.classList.toggle('on',i===k)); }});
</script></body></html>"""
open("listen.html", "w").write(page)
print("wrote listen.html and words_heard in timing-v3b.json")
