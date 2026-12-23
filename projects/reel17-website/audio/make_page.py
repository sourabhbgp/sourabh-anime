"""listen.html from timing.json: one player, the script beside it, the line being spoken lights up."""
import json,html
from pathlib import Path
A=Path(__file__).parent; T=json.load(open(A/"timing.json")); L={l["id"]:l for l in T["lines"]}; f=lambda s:f"{s:.1f}"
S={s["id"]:s for s in T["sounds"]}
rows=[("s","Darwaza: her steps, the trip, the fall, the thud",0,1.5),("s","The film shrinks to small desk speakers; rain and room come in",1.5,3.6),("s","He taps the space bar, the film stops dead. Rain only. The chair turns",3.6,4.7)]
rows+=[("l",L[i]["text"],L[i]["start"],L[i]["end"]) for i in("1","2","3a","3b","4")]
rows+=[("s","The chair turns back; he plays the film; it grows to full and joins the start",16.86,T["length_s"])]
r="".join(f'<li class="{k}" data-a="{a}" data-b="{b}"><time>{f(a)} to {f(b)} s</time><span>{html.escape(t)}</span></li>' for k,t,a,b in rows)
(A/"listen.html").write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Reel 17: complete audio</title>
<style>:root{{color-scheme:dark}}body{{margin:0;background:#141a26;color:#eef0f4;font:18px/1.5 system-ui,sans-serif}}main{{max-width:760px;margin:0 auto;padding:40px 16px}}h1{{font-size:26px;margin:0 0 4px}}p{{color:#aab3c2;margin:0 0 20px}}audio{{width:100%}}ol{{list-style:none;margin:24px 0 0;padding:0}}li{{display:flex;gap:16px;padding:10px 12px;border-radius:8px}}time{{flex:0 0 118px;color:#aab3c2;font-size:15px;padding-top:3px;font-variant-numeric:tabular-nums}}.l span{{font-size:21px}}.s span{{color:#aab3c2}}li.on{{background:#26324a}}li.on span{{color:#ffd27a}}@media(max-width:520px){{li{{flex-direction:column;gap:2px}}time{{flex:none}}}}</style></head>
<body><main><h1>Reel 17: complete audio</h1><p>{T["length_s"]:.1f} seconds. It repeats, like the reel does.</p><audio controls loop preload="auto" src="reel17-audio-r1.wav"></audio><ol>{r}</ol></main>
<script>const a=document.querySelector("audio"),li=[...document.querySelectorAll("li")];(function t(){{const c=a.currentTime;li.forEach(e=>e.classList.toggle("on",!a.paused&&c>=+e.dataset.a&&c<+e.dataset.b));requestAnimationFrame(t)}})()</script></body></html>''')
