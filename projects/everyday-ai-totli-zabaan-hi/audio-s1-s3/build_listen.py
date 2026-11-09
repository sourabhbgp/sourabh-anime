"""Write audio-s1-s3/listen.html: Mix A and Mix B at the top, the music alternates, the scene-by-scene script with mix times
(click a time to jump both players), every voice take and cut (picks marked), every stem. Reads cues-A.json, cues-B.json,
qa-A.json, qa-B.json and media/voice/s3/measures.json. Run: python3 build_listen.py"""
import html, json, os, glob
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
CA = json.load(open(os.path.join(HERE, "cues-A.json"))); QA = {k: json.load(open(os.path.join(HERE, f"qa-{k}.json"))) for k in "AB"}
MEAS = json.load(open(os.path.join(PROJ, "media/voice/s3/measures.json")))
e = html.escape
def rel(p): return os.path.relpath(os.path.join(PROJ, p), HERE)
def player(src, label, note="", cls="row", pick=False, id_=None):
    i = f' id="{id_}"' if id_ else ""
    pk = '<span class="pick">PICK</span> ' if pick else ""
    return (f'<div class="{cls}{" picked" if pick else ""}"><div class="lab">{pk}{e(label)}</div>'
            f'<audio{i} controls preload="metadata" src="{e(src)}"></audio>' + (f'<div class="note">{e(note)}</div>' if note else "") + "</div>")
def m(k, n): q = QA[k]; return q.get(f"I {n}", "?")
out = []
out.append('''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reel 8 Scenes 1-3 audio</title><style>
:root{--bg:#fbfaf7;--fg:#1d1d1b;--mut:#6b6a66;--line:#e3e0d8;--acc:#b5532a;--pk:#fbe9df}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#1a1918;--fg:#ecebe7;--mut:#a3a19b;--line:#34322f;--acc:#e98a5c;--pk:#3a2a22}}
:root[data-theme="dark"]{--bg:#1a1918;--fg:#ecebe7;--mut:#a3a19b;--line:#34322f;--acc:#e98a5c;--pk:#3a2a22}
body{background:var(--bg);color:var(--fg);font:16px/1.5 -apple-system,system-ui,Segoe UI,Roboto,sans-serif;margin:0;padding:16px;max-width:880px;margin:auto}
h1{font-size:24px;margin:8px 0}h2{font-size:19px;margin:32px 0 8px;border-bottom:1px solid var(--line);padding-bottom:4px}h3{font-size:16px;margin:20px 0 6px}
.status{background:var(--pk);padding:8px 12px;border-radius:6px;font-weight:600}
.hero audio{width:100%;margin:6px 0}.row{padding:8px 0;border-bottom:1px solid var(--line)}.row audio{width:100%;max-width:520px;height:36px;margin-top:4px}
.lab{font-weight:600}.note,.mut{color:var(--mut);font-size:14px}.pick{background:var(--acc);color:#fff;border-radius:4px;padding:1px 6px;font-size:12px}
.picked{background:var(--pk);padding-left:8px;border-radius:6px}table{border-collapse:collapse;width:100%;font-size:14px}td,th{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
th{color:var(--mut);font-weight:600}.tw{overflow-x:auto}
.scr p{margin:5px 0}.t{font-variant-numeric:tabular-nums;color:var(--acc);font-weight:600;margin-right:8px;cursor:pointer;text-decoration:underline dotted}
.say{font-weight:600}.act{color:var(--mut)}.mus{color:var(--acc);font-style:italic}.scene{margin-top:18px;font-weight:700}
.jump{font-size:14px;color:var(--mut)}</style></head><body>''')
out.append("<h1>Reel 8, Scenes 1 to 3: the complete audio</h1>")
out.append(f'<p class="status">STATUS: ready to listen (nobody has heard it yet; every pick is by Whisper plus measures). Scene 1 is your locked v3f, '
           f'sample for sample in Mix A (Mix B only adds the soft piano). NEW (your notes): her broken call "Be.. ba.. bai.. bai.." and Beta cutting her off with "Haan haan, bye!"; the spill made audible, and Beta says "Ohho, Mummy! Phir gira diya?" as he rushes in (38.3 to 41.7). B rises about 12 dB at Scene 2 so Scenes 2 and 3 are identical in both mixes. Two music tests below: A (no music in the hook) and B (very soft from 3.1 s). Phone speaker first, then headphones.</p>')
out.append('<p class="jump">Click any time in the script to jump the player you used last (Mix A by default).</p>')
for k, lab, note in (("A", "Mix A: no music in the hook; the piano fades in at 24.6 s as her hand comes over the edge",
                      f"Scene loudness: S1 {m('A','S1')}, S2 {m('A','S2')}, S3 {m('A','S3')} LUFS; whole {QA['A']['I']:.1f} LUFS, true peak {QA['A']['tp']:.1f} dBTP"),
                     ("B", "Mix B: the same piano from 3.1 s under Scene 1 (about 24 dB under Beta), out for the pill box hit and the stunned hold, rising at Scene 2",
                      f"Scene loudness: S1 {m('B','S1')}, S2 {m('B','S2')}, S3 {m('B','S3')} LUFS; whole {QA['B']['I']:.1f} LUFS, true peak {QA['B']['tp']:.1f} dBTP")):
    out.append(player(f"mix-{k}.wav", lab, note, cls="hero", id_=f"mix{k}"))
out.append("<h3>Music: other unused tracks in Mix A (same envelope), for your ear</h3>")
out.append(player("mix-A.wav", "In This Moment, Scott Buckley (in Mix A and B, my pick)", "solo piano, soft start, warm low register", pick=True))
for k, t in (("A-alt-adrift", "Adrift Among Infinite Stars, Scott Buckley"), ("A-alt-memorylane", "Memory Lane, Kevin MacLeod")):
    if os.path.exists(os.path.join(HERE, f"mix-{k}.wav")): out.append(player(f"mix-{k}.wav", t, "same mix, only the track changed"))

# ---------------- script with times
out.append("<h2>The script, scene by scene (mix seconds)</h2><div class='scr'>")
rows = []
for v in CA["voices"]: rows.append((v["onset"], "say", v["what"], v.get("emotion", "")))
for h in CA["foley"]["hits"]: rows.append((h["t"], "act", h["what"], ""))
for x in CA["music"].get("marks", []): rows.append((x[0], "mus", x[1], ""))
rows.append((3.10, "mus", "Mix B only: piano in, very soft", ""))
rows.append((45.30, "act", "TIME CUT (light-only dissolve, S3-07): the window wash drops 6 dB as evening traffic falls away; night insects come in behind the glass", ""))
s3e = CA["scene_times"]["S3"][1]
rows.append((s3e, "act", f"Scene 3 ends (S4-01 starts). {s3e:.2f} to {CA['dur']:.2f}: dark room and the bike pulling away, the head of Scene 4, to be replaced", ""))
T = CA["new_times"]
rows.append((T["bai2"], "act", f"her second bai starts; Beta cuts in at {T['b7']:.2f}; she stops at {T['her_stop']:.2f} (0.20 s overlap)", ""))
rows.sort(key=lambda r: r[0])
scenes = [(0.0, "Scene 1: her room, evening (LOCKED, v3f)"), (23.84, "Scene 2: alone (no words; her breath)"), (37.04, "Scene 3: he is going out")]
si = 0
for t, kind, what, emo in rows:
    while si < len(scenes) and t >= scenes[si][0]:
        out.append(f'<p class="scene">{e(scenes[si][1])} <span class="t" data-t="{scenes[si][0]}">{scenes[si][0]:.2f}</span></p>'); si += 1
    em = f' <span class="mut">({e(emo)})</span>' if emo else ""
    out.append(f'<p class="{kind}"><span class="t" data-t="{t}">{t:5.2f}</span>{e(what)}{em}</p>')
out.append("</div>")

# ---------------- grades
out.append("<h2>Each new line: my honest grade</h2><div class='tw'><table><tr><th>line</th><th>what the measures say</th><th>grade</th></tr>")
for g in json.load(open(os.path.join(HERE, "grades.json"))):
    out.append(f"<tr><td>{e(g[0])}</td><td>{e(g[1])}</td><td>{e(g[2])}</td></tr>")
out.append("</table></div>")

# ---------------- voice takes
out.append("<h2>Voice takes (ElevenLabs eleven_v4, stability 0.0; Beta = Chinku, Mummy = Kahani)</h2>")
V = "media/voice/s3/"
out.append("<h3>Raw takes (each ends with the thrown-away narrator guard line)</h3>")
for tk, d in (("G1", "Beta take 1: annoyed reflex / warm hurried"), ("G2", "Beta take 2: mildly irritated / warm but in a hurry"),
              ("G3", "Beta take 3: mildly irritated, eyes on his phone / in a hurry, warm (old lines, replaced)"),
              ("N1", "Beta 'Ohho, Mummy! Phir gira diya?' take 1: annoyed [distracted, eyes on his phone, quickly] (PICKED)"),
              ("N2", "Beta 'Ohho, Mummy! Phir gira diya?' take 2: plain [mildly irritated, careless, quickly]"),
              ("N3", "Beta 'Ohho, Mummy! Phir gira diya?' take 3: casual [a bit fed up, careless, not looking up from his phone, quickly]"),
              ("L1", "Beta 'Haan haan, bye!' take 1: impatient [dismissive, cutting her off, quickly]"),
              ("L2", "Beta 'Haan haan, bye!' take 2: annoyed [impatient, not letting her finish, already walking out, quickly]"),
              ("L3", "Beta 'Haan haan, bye!' take 3: plain [dismissive, a bit rude, cutting her off, quickly] (PICKED)"),
              ("J1", "Mummy 'be.. ba.. bai.. bai..?' take 1: the v7/P2 recipe (PICKED: be, ba and the cut-off second bai)"),
              ("J2", "Mummy 'be.. be.. bai.. bai..?' take 2 (PICKED: the first bai)"),
              ("J3", "Mummy take 3: + 'pleading' (too high: 273 to 324 Hz, rises to 529 Hz)"),
              ("H1", "Mummy old take 1: 'be.. bai.. bai..' (old single bai, replaced)"), ("H2", "Mummy old take 2: + 'weak, hopeful'"),
              ("H3", "Mummy old take 3: one 'bai..'"), ("K1-breath", "Mummy breath take: straining through the nose, held breath, soft exhale (PICKED: Scene 2 breaths)")):
    out.append(player(rel(V + f"takes/{tk}.wav"), d, pick="PICKED" in d))
out.append("<h3>Cuts, with Whisper (Hindi | English) and pitch</h3>")
picks = {"phir-N1", "haanbye-L3", "m4-J1a-be", "m4-J1b-ba", "m4-J2c-bai", "m4-J1d-bai"}
for k in sorted(MEAS, key=lambda s: (s.split("-")[0], s)):
    d = MEAS[k]
    note = f"Whisper: {d.get('hi','?')} | {d.get('en','?')}; f0 median {d.get('f0','?')} Hz (p90 {d.get('p90','?')}), tilt {d['tilt']} dB, {d['dur']} s"
    out.append(player(rel(V + f"cuts/{k}.wav"), k, note, pick=k in picks))
out.append("<h3>Picks as placed (incl. the four Scene 2 breath pieces)</h3>")
for p in sorted(glob.glob(os.path.join(HERE, "picks", "*.wav"))):
    out.append(player(os.path.relpath(p, HERE), os.path.basename(p)))

# ---------------- stems
for k in "AB":
    out.append(f"<h2>Stems, Mix {k} (pre-limiter; voices + outside + inside + foley + music = pre-limiter)</h2>")
    d = os.path.join(HERE, f"stems-{k}")
    for b in ["voices", "outside", "inside", "foley", "music", "nomusic", "pre-limiter"]:
        out.append(player(f"stems-{k}/{b}.wav", f"bus: {b}"))
    out.append(player(f"check-phone-{k}.wav", "check: phone speaker sim (mono, 500 Hz to 8 kHz)"))
    out.append(player(f"check-mono-{k}.wav", "check: mono fold"))
    if k == "A":
        out.append("<h3>Every layer alone (as it sits in Mix A)</h3>")
        for p in sorted(glob.glob(os.path.join(d, "layer-*.wav"))):
            out.append(player(os.path.relpath(p, HERE), os.path.basename(p)[6:-4]))
out.append('''<script>
let last=document.getElementById("mixA");
document.querySelectorAll("audio").forEach(a=>a.addEventListener("play",()=>{last=a;document.querySelectorAll("audio").forEach(b=>{if(b!==a)b.pause()})}));
document.querySelectorAll(".t").forEach(s=>s.addEventListener("click",()=>{const a=(last&&last.id&&last.id.startsWith("mix"))?last:document.getElementById("mixA");a.currentTime=Math.max(0,parseFloat(s.dataset.t)-0.3);a.play()}));
</script></body></html>''')
open(os.path.join(HERE, "listen.html"), "w").write("\n".join(out)); print("wrote listen.html")
