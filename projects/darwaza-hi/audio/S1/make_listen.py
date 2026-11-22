"""Builds listen.html (the Hook then Scene 1, joined, with the two theme candidates) from timing.json and the Hook's
timing. Run after mix_s1.py: python3 make_listen.py"""
import json, time
S1 = json.load(open("timing.json")); H = json.load(open("../H/timing.json"))
B = S1["beats"]; TOTAL = S1["file_ends_at"]
words = [[w["w"], w["s"], w["e"], "M"] for w in H["lines"][0]["words"]]
lines = [["MUMMY", H["lines"][0]["text"], H["lines"][0]["start"], H["lines"][0]["end"], "Hook"]]
for L in S1["lines"]:
    lines.append([L["speaker"], L["text"], L["start"], L["end"], "NEW TAKE (fix)" if "fix" in L["file"] else ""])
    words += [[w["w"], w["s"], w["e"], "M" if L["speaker"] == "MUMMY" else "B"] for w in L["words"]]
D = {
    "dissolve": "The floor melts into the gold morning: the muffled room opens out, birds, the far pressure cooker",
    "cut_s1_02": "", "pat1": "Pat on his shoulder (on 'thand')", "pat2": "Second pat (on 'beta')",
    "fold": "She folds the sweater and presses it into the suitcase", "lift": "He lifts it straight back out (his laugh)",
    "chair": "The sweater lands on the back of his chair: a wooden creak",
    "horn": "Taxi horn in the lane, two short toots (through the window)", "zip": "He zips the suitcase shut",
    "door_open": "The front door opens: the lane comes in, the taxi idling", "clink1": "Bangles as she fixes his collar",
    "bend": "Cloth as he bends to touch her feet", "clink2": "Bangles: her hand comes down on his head",
    "koel": "One far koel through the open door", "car_door": "The taxi door thuds shut",
    "pull": "The taxi pulls away to the right and fades", "crow": "A far crow, the lane settling",
    "door_shut": "She shuts the front door: the first door sound of the reel. Outside goes thin, the theme thins",
    "end": "End of Scene 1 (the room and the theme carry on in S1-tail.wav for the S2 join)",
}
beats = [[H["beats"]["bell1"], "BELL 1 (Hook)"], [H["beats"]["cut_h04_muffle"], "Hook: everything goes muffled"],
         [H["beats"]["bell2"], "BELL 2, far and muffled (Hook)"]]
for k, txt in D.items():
    if not txt: continue
    v = B[k]; beats.append([v[0] if isinstance(v, list) else v, txt])
beats.append([S1["music"]["A"]["first_note_at"], "Her theme: first note, warm, on the dissolve"])
beats.append([B["hurt_hold"][0], "HOLD 1.0: her face takes it; near quiet, the theme falls away"])
beats.append([B["door_shut"] + 0.2, "HOLD 1.0 on the shut door: the quiet hall, the sweater on his chair"])
beats.sort()
cuts = [[0, "H-01"], [3.0, "H-02"], [3.58, "H-03"], [4.28, "H-04"]] + [[v[0], k] for k, v in S1["cuts_planned_from_audio"].items()]
mA, mB = S1["music"]["A"], S1["music"]["B"]
v = int(time.time())
html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Darwaza Scene 1 audio</title>
<style>
  :root {{ --bg:#0f1418; --card:#182027; --ink:#e8edf1; --dim:#93a1ad; --her:#e7a3c0; --him:#8fc4ef; --beat:#f2c46b; --line:#2a3540; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--ink); font:16px/1.5 system-ui, -apple-system, Segoe UI, sans-serif; }}
  main {{ max-width:900px; margin:0 auto; padding:24px 16px 64px; }}
  h1 {{ font-size:22px; margin:0 0 4px; }}
  .sub {{ color:var(--dim); margin:0 0 16px; font-size:14px; }}
  .lines p {{ font-size:19px; margin:4px 0; }}
  .who {{ font-size:12px; font-weight:700; letter-spacing:.05em; margin-right:8px; }}
  .M {{ color:var(--her); }} .B {{ color:var(--him); }}
  .tag {{ font-size:11px; color:var(--beat); border:1px solid var(--beat); border-radius:4px; padding:0 4px; margin-left:6px; }}
  .pick {{ display:flex; gap:8px; margin:18px 0 6px; flex-wrap:wrap; }}
  .pick button {{ flex:1 1 260px; text-align:left; background:var(--card); color:var(--ink); border:2px solid var(--line); border-radius:8px; padding:10px 12px; font:inherit; cursor:pointer; }}
  .pick button.on {{ border-color:var(--beat); }}
  .pick small {{ display:block; color:var(--dim); font-size:13px; }}
  audio {{ width:100%; margin:8px 0 6px; }}
  .bar {{ position:relative; height:64px; background:var(--card); border-radius:8px; cursor:pointer; overflow:hidden; }}
  .bar .seg {{ position:absolute; top:6px; height:16px; border-radius:3px; opacity:.85; }}
  .bar .seg.M {{ background:var(--her); }} .bar .seg.B {{ background:var(--him); }}
  .bar .mk {{ position:absolute; top:28px; width:2px; height:14px; background:var(--beat); }}
  .bar .cut {{ position:absolute; top:0; bottom:0; width:1px; background:#5d6b78; }}
  .bar .cl {{ position:absolute; bottom:2px; font-size:9px; color:var(--dim); padding-left:2px; }}
  .bar .ph {{ position:absolute; top:0; bottom:0; width:2px; background:#fff; }}
  .bar .hook {{ position:absolute; top:0; bottom:0; background:rgba(120,160,255,.10); }}
  .clock {{ color:var(--dim); font-variant-numeric:tabular-nums; font-size:14px; margin-top:4px; }}
  h2 {{ font-size:16px; margin:26px 0 8px; color:var(--dim); font-weight:600; }}
  table {{ width:100%; border-collapse:collapse; font-size:15px; }}
  td {{ padding:6px; border-bottom:1px solid var(--line); vertical-align:top; }}
  td.t {{ width:70px; color:var(--dim); font-variant-numeric:tabular-nums; cursor:pointer; }}
  tr.on td {{ background:#22303b; }}
  .beat {{ color:var(--beat); }}
  .note {{ color:var(--dim); font-size:14px; }}
</style>
</head>
<body>
<main>
  <h1>Darwaza, Hook then Scene 1: complete audio</h1>
  <p class="sub">The approved Hook (0:00 to 0:05.5) runs straight into Scene 1, so you hear the join: her young voice starts
  over the muffled floor, then the morning opens out. Scene 1 runs to {TOTAL:.1f} s ({S1['scene_picture_length']:.1f} s of picture);
  the pictures will follow this timing.</p>
  <div class="lines">
  {''.join(f'<p><span class="who {"M" if s == "MUMMY" else "B"}">{s}</span>{t}{f"<span class=tag>{g}</span>" if g else ""}</p>' for s, t, a, b, g in lines)}
  </div>
  <div class="pick">
    <button id="bA" class="on">A: "{mA['title']}" by {mA['artist']}<small>a slow, simple lullaby for piano with soft strings (the default)</small></button>
    <button id="bB">B: "{mB['title']}" by {mB['artist']}<small>soft, simple nostalgic piano, almost like a lullaby</small></button>
  </div>
  <audio id="a" controls preload="auto" src="listen/H+S1-A.mp3?v={v}"></audio>
  <div class="bar" id="bar"><div class="ph" id="ph"></div></div>
  <div class="clock" id="clock">0.00 s</div>
  <p class="note">Switching A and B keeps your place. Pink: Mummy. Blue: Beta. Yellow ticks: sounds. Grey lines: where the
  picture cuts (H-01 to H-04, then S1-01 to S1-08), planned from this audio. Shaded: the Hook.</p>

  <h2>Timing (click a time to jump)</h2>
  <table id="rows"></table>
  <p class="note">One line is a new take: in all three full takes the voice said Hindi "do teen" for "two-three"; it was
  re-recorded inside its scene with the English numbers. Music is CC BY 4.0 (credit line in CREDITS.md). Word times are
  approximate (about 0.2 s).</p>
</main>
<script>
const TOTAL = {TOTAL:.3f};
const WORDS = {json.dumps(words)};
const BEATS = {json.dumps(beats)};
const CUTS = {json.dumps(cuts)};
const a = document.getElementById("a"), bar = document.getElementById("bar"), ph = document.getElementById("ph");
const pct = t => (t / TOTAL * 100) + "%";
const hk = document.createElement("div"); hk.className = "hook"; hk.style.left = 0; hk.style.width = pct(6.0); bar.appendChild(hk);
CUTS.forEach(([t, n]) => {{ const c = document.createElement("div"); c.className = "cut"; c.style.left = pct(t); bar.appendChild(c);
  const l = document.createElement("div"); l.className = "cl"; l.style.left = pct(t); l.textContent = n.replace("S1-0", ""); bar.appendChild(l); }});
WORDS.forEach(([w, s, e, k]) => {{ const d = document.createElement("div"); d.className = "seg " + k; d.style.left = pct(s); d.style.width = pct(Math.max(0.05, e - s)); d.title = w; bar.appendChild(d); }});
BEATS.forEach(([t, n]) => {{ const d = document.createElement("div"); d.className = "mk"; d.style.left = pct(Math.min(t, TOTAL - 0.05)); d.title = n; bar.appendChild(d); }});
const rows = document.getElementById("rows");
const LINES = {json.dumps([[a, s, t] for s, t, a, b, g in lines])};
const items = LINES.map(([t, s, txt]) => [t, `<span class="who ${{s == "MUMMY" ? "M" : "B"}}">${{s}}</span>${{txt}}`])
  .concat(BEATS.map(([t, n]) => [t, `<span class="beat">${{n}}</span>`])).sort((x, y) => x[0] - y[0]);
items.forEach(([t, h]) => {{ const tr = document.createElement("tr"); tr.dataset.t = t;
  tr.innerHTML = `<td class="t">${{t.toFixed(2)}} s</td><td>${{h}}</td>`; tr.querySelector(".t").onclick = () => {{ a.currentTime = t; a.play(); }}; rows.appendChild(tr); }});
bar.onclick = e => {{ const r = bar.getBoundingClientRect(); a.currentTime = (e.clientX - r.left) / r.width * TOTAL; a.play(); }};
function pick(k) {{ const t = a.currentTime, playing = !a.paused; a.src = "listen/H+S1-" + k + ".mp3?v={v}";
  a.addEventListener("loadedmetadata", () => {{ a.currentTime = t; if (playing) a.play(); }}, {{ once: true }});
  document.getElementById("bA").classList.toggle("on", k == "A"); document.getElementById("bB").classList.toggle("on", k == "B"); }}
document.getElementById("bA").onclick = () => pick("A"); document.getElementById("bB").onclick = () => pick("B");
(function tick() {{ const t = a.currentTime; ph.style.left = pct(t); document.getElementById("clock").textContent = t.toFixed(2) + " s";
  let on = null; rows.querySelectorAll("tr").forEach(tr => {{ tr.classList.remove("on"); if (+tr.dataset.t <= t + 0.01) on = tr; }}); if (on) on.classList.add("on");
  requestAnimationFrame(tick); }})();
</script>
</body>
</html>
"""
open("listen.html", "w").write(html)
print("wrote listen.html")
