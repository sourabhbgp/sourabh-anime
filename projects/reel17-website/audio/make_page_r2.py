"""listen-r2.html from timing-r2.json: one player, the script beside it, the line being spoken lights up."""
import json,html
from pathlib import Path
A=Path(__file__).parent; T=json.load(open(A/"timing-r2.json")); L={l["id"]:l for l in T["lines"]}; f=lambda s:f"{s:.1f}"
S={s["id"]:s for s in T["sounds"]}
rows=[("s","The doorbell rings. Mummy's foot, the trip, the fall, the thud",0,1.5),("s","The film shrinks to small desk speakers; rain and room come in",1.5,3.4),("s","He taps the space bar, the film stops dead. Rain. The chair turns",3.4,5.15),
("l",L["1"]["text"],L["1"]["start"],L["1"]["end"]),("s","A small breath out. The guitar begins",L["1"]["end"],L["2"]["start"]),("l",L["2"]["text"],L["2"]["start"],L["2"]["end"]),
("s","He thinks, taps a key, our website opens",L["2"]["end"],L["3a"]["start"]),("l",L["3a"]["text"],L["3a"]["start"],L["3a"]["end"]),("s","The music lifts",L["3a"]["end"],L["3b"]["start"]),("l",L["3b"]["text"],L["3b"]["start"],L["3b"]["end"]),
("s","The music thins, he turns it to us",L["3b"]["end"],L["4a"]["start"]),("l",L["4a"]["text"],L["4a"]["start"],L["4a"]["end"]),("l",L["4b"]["text"],L["4b"]["start"],L["4b"]["end"]),("s","The music answers",L["4b"]["end"],L["5"]["start"]),("l",L["5"]["text"],L["5"]["start"],L["5"]["end"]),
("s","Last chord. The chair turns back, he taps the key, and it starts again",L["5"]["end"],T["length_s"])]
r="".join(f'<li class="{k}" data-a="{a}" data-b="{b}"><time>{f(a)} to {f(b)} s</time><span>{html.escape(t)}</span></li>' for k,t,a,b in rows)
(A/"listen-r2.html").write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Reel 17: complete audio</title>
<style>:root{{color-scheme:dark}}body{{margin:0;background:#141a26;color:#eef0f4;font:18px/1.5 system-ui,sans-serif}}main{{max-width:760px;margin:0 auto;padding:40px 16px}}h1{{font-size:26px;margin:0 0 4px}}p{{color:#aab3c2;margin:0 0 20px}}audio{{width:100%}}ol{{list-style:none;margin:24px 0 0;padding:0}}li{{display:flex;gap:16px;padding:10px 12px;border-radius:8px}}time{{flex:0 0 118px;color:#aab3c2;font-size:15px;padding-top:3px;font-variant-numeric:tabular-nums}}.l span{{font-size:21px}}.s span{{color:#aab3c2}}li.on{{background:#26324a}}li.on span{{color:#ffd27a}}@media(max-width:520px){{li{{flex-direction:column;gap:2px}}time{{flex:none}}}}</style></head>
<body><main><h1>Reel 17: complete audio</h1><p>{T["length_s"]:.1f} seconds. It repeats, like the reel does.</p><audio controls loop preload="auto" src="reel17-audio-r2.wav"></audio><ol>{r}</ol></main>
<script>const a=document.querySelector("audio"),li=[...document.querySelectorAll("li")];(function t(){{const c=a.currentTime;li.forEach(e=>e.classList.toggle("on",!a.paused&&c>=+e.dataset.a&&c<+e.dataset.b));requestAnimationFrame(t)}})()</script></body></html>''')
