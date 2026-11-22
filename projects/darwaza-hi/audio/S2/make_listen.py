"""Builds listen.html (Scene 1 then Scene 2, joined, theme A) from both scenes' timing.json. Run after mix_s2.py:
python3 make_listen.py"""
import json, time
S1 = json.load(open("../S1/timing.json")); S2 = json.load(open("timing.json"))
OFF = S1["file_starts_at"]          # the joined file starts at reel 5.50 (Scene 1's first sample)
TOTAL = S2["file_ends_at"]; B = S2["beats"]
lines, words = [], []
for sc, T in (("S1", S1), ("S2", S2)):
    for L in T["lines"]:
        tag = "phone" if L.get("voice", "").startswith("phone") else ""
        lines.append([sc, L["speaker"], L["text"], L["start"], tag])
        words += [[w["w"], w["s"], w["e"], "M" if L["speaker"] == "MUMMY" else "B"] for w in L["words"]]
D = {
    "dissolve": "Scene 2 begins: the shut door melts into midday, weeks later. His voice on her phone",
    "her_laugh": "Her soft happy laugh while he tells her", "plate": "She draws his plate back to her side: a small steel clink",
    "bell3": "BELL 3: the bell box, first seen (the Hook's bell)", "chair": "Her chair slides back: she is half up before she knows it",
    "door_open": "The door, just opened (the same door as Scene 1)", "scooter": "A scooter far off in the lane",
    "box_take": "The courier's hands give her the box", "hug": "She hugs it to her chest: the box creaks. HOLD 1.0: one warm held chord",
    "dissolve2": "Years pass (dissolve). The fan is off now; a neighbour's pressure cooker, far",
    "ring": "Her phone rings on the table and buzzes on the wood", "cough": "Her small dry cough", "answer": "She answers",
    "therm": "The thermometer laid face down: a tiny tap. HOLD 1.0, near silence",
    "call_drop": "The line cuts: two soft pips, then nothing. HOLD 1.5, the phone still at her ear", "crow": "One far crow",
    "bell4": "BELL 4: her head turns at once", "door_open2": "The door opened: nobody, the lane empty", "dog": "A far dog",
    "box_lift": "She lifts the box off the mat", "box_set": "She sets it on the stack, unopened. HOLD 1.5: one high note that ends",
    "end": "End of Scene 2",
}
beats = [[S1["beats"]["door_shut"], "Scene 1: she shuts the door"]]
for k, txt in D.items():
    v = B[k]; beats.append([v[0] if isinstance(v, list) else v, txt])
beats.sort()
cuts = [[v[0], k] for k, v in S1["cuts_planned_from_audio"].items()] + [[v[0], k] for k, v in S2["cuts_planned_from_audio"].items()]
mus = S2["music"]["A"]
v = int(time.time())
LINE_HTML = "".join(
    f'<p class="{sc}"><span class="sc">{sc}</span><span class="who {"M" if s == "MUMMY" else "B"}">{s}</span>{t}'
    f'{"<span class=tag>on the phone</span>" if g else ""}</p>' for sc, s, t, a, g in lines)
html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Darwaza Scene 2 audio</title>
<style>
  :root {{ --bg:#0f1418; --card:#182027; --ink:#e8edf1; --dim:#93a1ad; --her:#e7a3c0; --him:#8fc4ef; --beat:#f2c46b; --line:#2a3540; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--ink); font:16px/1.5 system-ui, -apple-system, Segoe UI, sans-serif; }}
  main {{ max-width:900px; margin:0 auto; padding:24px 16px 64px; }}
  h1 {{ font-size:22px; margin:0 0 4px; }}
  .sub {{ color:var(--dim); margin:0 0 16px; font-size:14px; }}
  .lines p {{ font-size:18px; margin:4px 0; }}
  .lines p.S1 {{ opacity:.55; font-size:15px; }}
  .sc {{ font-size:11px; color:var(--dim); margin-right:8px; }}
  .who {{ font-size:12px; font-weight:700; letter-spacing:.05em; margin-right:8px; }}
  .M {{ color:var(--her); }} .B {{ color:var(--him); }}
  .tag {{ font-size:11px; color:var(--him); border:1px solid var(--him); border-radius:4px; padding:0 4px; margin-left:6px; }}
  .btns {{ display:flex; gap:8px; flex-wrap:wrap; margin:16px 0 4px; }}
  .btns button {{ background:var(--card); color:var(--ink); border:2px solid var(--line); border-radius:8px; padding:8px 12px; font:inherit; cursor:pointer; }}
  audio {{ width:100%; margin:8px 0 6px; }}
  .bar {{ position:relative; height:64px; background:var(--card); border-radius:8px; cursor:pointer; overflow:hidden; }}
  .bar .seg {{ position:absolute; top:6px; height:16px; border-radius:3px; opacity:.85; }}
  .bar .seg.M {{ background:var(--her); }} .bar .seg.B {{ background:var(--him); }}
  .bar .mk {{ position:absolute; top:28px; width:2px; height:14px; background:var(--beat); }}
  .bar .cut {{ position:absolute; top:0; bottom:0; width:1px; background:#5d6b78; }}
  .bar .cl {{ position:absolute; bottom:2px; font-size:9px; color:var(--dim); padding-left:2px; }}
  .bar .ph {{ position:absolute; top:0; bottom:0; width:2px; background:#fff; }}
  .bar .s1 {{ position:absolute; top:0; bottom:0; background:rgba(120,160,255,.10); }}
  .clock {{ color:var(--dim); font-variant-numeric:tabular-nums; font-size:14px; margin-top:4px; }}
  h2 {{ font-size:16px; margin:26px 0 8px; color:var(--dim); font-weight:600; }}
  table {{ width:100%; border-collapse:collapse; font-size:15px; }}
  td {{ padding:6px; border-bottom:1px solid var(--line); vertical-align:top; }}
  td.t {{ width:76px; color:var(--dim); font-variant-numeric:tabular-nums; cursor:pointer; }}
  tr.on td {{ background:#22303b; }}
  .beat {{ color:var(--beat); }}
  .note {{ color:var(--dim); font-size:14px; }}
</style>
</head>
<body>
<main>
  <h1>Darwaza, Scene 1 then Scene 2: complete audio</h1>
  <p class="sub">Scene 1 (already heard) runs straight into Scene 2 at {S2['file_starts_at']:.1f} s, so you hear the join.
  Scene 2 is {S2['file_length']:.1f} s ({S2['file_starts_at']:.1f} to {TOTAL:.1f} s on the reel clock). The pictures will follow this timing.</p>
  <div class="lines">{LINE_HTML}</div>
  <div class="btns">
    <button id="j1">From the start of Scene 1</button>
    <button id="j2">From just before the join</button>
    <button id="j3">Scene 2's second call</button>
  </div>
  <audio id="a" controls preload="auto" src="listen/S1+S2.mp3?v={v}"></audio>
  <div class="bar" id="bar"><div class="ph" id="ph"></div></div>
  <div class="clock" id="clock">0.00 s</div>
  <p class="note">Times are the reel clock (the Hook starts at 0). Pink: Mummy. Blue: Beta (in Scene 2 always on the phone).
  Yellow ticks: sounds. Grey lines: where the picture cuts, planned from this audio. Shaded: Scene 1.</p>

  <h2>Timing (click a time to jump)</h2>
  <table id="rows"></table>
  <p class="note">Theme: "{mus['title']}" by {mus['artist']} (CC BY 4.0), Scene 1's candidate A, on its own stem so a switch to B
  changes only the music. It loses notes rung by rung: lighter in the first call, one held chord on the hug, a few slow notes
  after the years, one soft chord under her lie, then one high note that ends over the unopened box. Word times are
  approximate (about 0.2 s).</p>
</main>
<script>
const OFF = {OFF}, TOTAL = {TOTAL:.3f}, SPAN = TOTAL - OFF;
const WORDS = {json.dumps(words)};
const BEATS = {json.dumps(beats)};
const CUTS = {json.dumps(cuts)};
const LINES = {json.dumps([[a, s, t, sc] for sc, s, t, a, g in lines])};
const a = document.getElementById("a"), bar = document.getElementById("bar"), ph = document.getElementById("ph");
const pct = t => ((t - OFF) / SPAN * 100) + "%";
const s1 = document.createElement("div"); s1.className = "s1"; s1.style.left = 0; s1.style.width = pct({S2['file_starts_at']}); bar.appendChild(s1);
CUTS.forEach(([t, n]) => {{ const c = document.createElement("div"); c.className = "cut"; c.style.left = pct(t); bar.appendChild(c);
  const l = document.createElement("div"); l.className = "cl"; l.style.left = pct(t); l.textContent = n.slice(1).replace("-0", "."); bar.appendChild(l); }});
WORDS.forEach(([w, s, e, k]) => {{ const d = document.createElement("div"); d.className = "seg " + k; d.style.left = pct(s); d.style.width = ((Math.max(0.05, e - s)) / SPAN * 100) + "%"; d.title = w; bar.appendChild(d); }});
BEATS.forEach(([t, n]) => {{ const d = document.createElement("div"); d.className = "mk"; d.style.left = pct(Math.min(t, TOTAL - 0.05)); d.title = n; bar.appendChild(d); }});
const rows = document.getElementById("rows");
const items = LINES.map(([t, s, txt, sc]) => [t, `<span class="sc">${{sc}}</span><span class="who ${{s == "MUMMY" ? "M" : "B"}}">${{s}}</span>${{txt}}`])
  .concat(BEATS.map(([t, n]) => [t, `<span class="beat">${{n}}</span>`])).sort((x, y) => x[0] - y[0]);
const seek = t => {{ a.currentTime = Math.max(0, t - OFF); a.play(); }};
items.forEach(([t, h]) => {{ const tr = document.createElement("tr"); tr.dataset.t = t;
  tr.innerHTML = `<td class="t">${{t.toFixed(2)}} s</td><td>${{h}}</td>`; tr.querySelector(".t").onclick = () => seek(t); rows.appendChild(tr); }});
bar.onclick = e => {{ const r = bar.getBoundingClientRect(); seek(OFF + (e.clientX - r.left) / r.width * SPAN); }};
document.getElementById("j1").onclick = () => seek(OFF);
document.getElementById("j2").onclick = () => seek({S2['file_starts_at'] - 4.0:.2f});
document.getElementById("j3").onclick = () => seek({B['cut_s2_05'] - 1.0:.2f});
(function tick() {{ const t = a.currentTime + OFF; ph.style.left = pct(t); document.getElementById("clock").textContent = t.toFixed(2) + " s";
  let on = null; rows.querySelectorAll("tr").forEach(tr => {{ tr.classList.remove("on"); if (+tr.dataset.t <= t + 0.01) on = tr; }}); if (on) on.classList.add("on");
  requestAnimationFrame(tick); }})();
</script>
</body>
</html>
"""
open("listen.html", "w").write(html)
print("wrote listen.html")
