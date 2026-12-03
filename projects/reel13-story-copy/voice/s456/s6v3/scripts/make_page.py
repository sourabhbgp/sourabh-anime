"""Rebuild voice/s456-takes.html for Scene 6 v3 (run from voice/s456): Scene 4 approved, v3 pick set + son.mp3,
other v3 takes, v2 ("too normal"), v1 ("too sad")."""
import json, html
M = {json.loads(l)["file"].split("/")[-1][:-4]: json.loads(l) for l in open("s6v3/measures.jsonl")}
T = {json.loads(l)["file"][:-4]: json.loads(l)["thirds"] for l in open("s6v3/thirds.jsonl")}
LINE = {"s6l1": "Ab jala hua nahi lagta...", "s6l2": "Thank you, Mummy.", "s6l3": "Aapko dikhta bhi nahi... phir bhi aap itni koshish karti ho."}
def nums(k):
    m = M[k]; p = f"{m['f0_modal']} Hz" if m["f0_modal"] else "all creak"
    return f"{p}, {m['voiced']}% voiced, {m['lufs']:.1f} LUFS"
def row(tag, src, note, cls=""):
    return f'<div class="row{(" " + cls) if cls else ""}"><span class="tag">{html.escape(tag)}</span><audio controls src="{src}"></audio><span class="note">{html.escape(note)}</span></div>'
TAGS = {"v3a": "take c's pattern, all three lines in one request", "v3b": "[sad] [low voice]", "v3c": "[holding back tears]",
        "v3d": "[sad] [low voice] [holding back tears]", "v3e": "[sad] [low voice], \"jalaa\"", "v3f": "[sad] [low voice] [holding back tears], \"jalaa\"",
        "v3g": "[sad] [low voice], \"Ab... jala\"", "v3h": "[sad] [low voice], Devanagari", "v3i": "[sad] [low voice] [holding back tears], Devanagari"}
OTHER = {"s6l1-v3g": "Closest line 1 on the numbers (14% creak like take c), but both Whisper models hear \"chala\".",
         "s6l1-v3d": "On son's pitch, more voice (56%); both models hear \"chala\".",
         "s6l1-v3f": "On son's pitch; both models hear \"chala\".",
         "s6l1-v3i": "Closest voice colour; both models hear \"chala\".",
         "s6l1-v3b": "Low with creak like take c line 1, but only 26% voiced; both models hear \"chala\".",
         "s6l1-v3c": "The only line 1 both models hear as \"jala\", but high (281 Hz, round 1's crying pitch).",
         "s6l1-v3a": "Fell fully into creak (a low rattle), \"chala\". Out.", "s6l1-v3e": "Fell fully into creak, \"chara\". Out.",
         "s6l2-v3d": "\"Thank\" 249 Hz, no low fall on \"Mummy\".", "s6l2-v3a": "Same request as line 3 v3a but high (\"Thank\" 304 Hz).",
         "s6l2-v3c": "High (284 Hz).", "s6l3-v3b": "219 Hz, 40% voiced, 0.1 s over its slot.",
         "s6l3-v3d": "260 Hz, 0.6 s over its slot.", "s6l3-v3c": "High (287 Hz)."}
PICK = [("s6l1-v3h", "Large-v3 hears \"jala\" (turbo hears \"chala\"): check this word first. The breathiest line (23% voiced)."),
        ("s6l2-v3b", "\"Thank\" 190 Hz, falls low on \"Mummy\", 40% voiced (take c 41%). A different request: listen for a voice change."),
        ("s6l3-v3a", "205 Hz: on son.mp3's pitch (204). 35% voiced, every word heard, fits the slot with 0.4 s spare.")]
o = ["""<!doctype html><html><head><meta charset="utf-8"><title>Reel 13 Scenes 4 and 6: voice takes</title><style>
body{background:#151515;color:#e8e4dc;font:17px/1.5 -apple-system,system-ui,sans-serif;padding:28px 40px;max-width:980px}
h1{font-size:24px;margin:0 0 6px}.sub{color:#a9a39a}section{border-top:1px solid #333;padding:16px 0}h2{font-size:19px;margin:0 0 4px}
.line{color:#f3d9a4}.row{display:flex;align-items:center;gap:14px;margin:8px 0}.tag{width:150px;color:#c9a15a;flex:none}.note{color:#8f8a82;font-size:14px}
.pick .tag{color:#7fd17f;font-weight:600}.ok .tag{color:#8fb8e0;font-weight:600}.old .tag{color:#9a8f86}.ref .tag{color:#e0b0e8;font-weight:600}.dir{color:#d7cfc2}.fail{color:#b07a6a;font-size:14px}
.badge{font-size:13px;padding:2px 8px;border-radius:10px;margin-left:8px;vertical-align:middle}.b-ok{background:#24405a;color:#bcd8f2}.b-new{background:#2d4a2d;color:#bfe6bf}.b-old{background:#3a2f2a;color:#c9b3a3}
.warn{border-left:3px solid #d9a441;padding:6px 12px;color:#e8d3a8}</style></head><body>
<h1>Reel 13, Scenes 4 and 6: voice takes</h1>
<p class="sub">Scene 4 is the set you approved. Scene 6 is new (v3): you asked for the same tone as Scene 1, so the boy
was recorded with exactly the tags and settings of your Scene 1 pick (take c: [sad] [low voice], then [holding back
tears]) and every take was measured against that take. I cannot listen: the pick is the closest by the numbers, your
ear decides. Full report: <code>s456/TONE-s6v3.md</code>. Pitch is the median. Scene 5 has no words.</p>
<section><h2>Scene 4: the two lines in order <span class="badge b-ok">approved</span></h2>
<div class="row ok"><span class="tag">s4bully-e</span><audio controls src="s456/takes/s4bully-e.mp3"></audio><span class="note">&quot;Chal, dekhte hain aaj ka...&quot; 215 Hz, -18.6 LUFS, 60% voiced. Smug and lazy, &quot;ka...&quot; fades on breath.</span></div>
<div class="row ok"><span class="tag">s4boy-e</span><audio controls src="s456/takes/s4boy-e.mp3"></audio><span class="note">&quot;Lagta hai aaj Mummy ne kuch alag tarah se banaya hai.&quot; 205 Hz, -23.6 LUFS, 81% voiced. His calm Scene 3 voice, puzzled.</span></div>
<div class="row ok"><span class="tag">Scene 4 joined</span><audio controls src="s456/qa/s4-set.mp3"></audio><span class="note">Each line on its reference start (bully 96.82 s, boy 113.70 s). The long silence is the lid-lift and sulk shots.</span></div>
</section><section><h2>Scene 6 v3: the set closest to Scene 1 <span class="badge b-new">new pick</span></h2>
<p class="dir">Scene 1 take c is 204 Hz and only 41% voiced (half breath: the held-back sound). v2 was on that pitch but
65 to 81% voiced (a clear, normal voice); round 1 was as breathy but 6.5 to 7 semitones higher (crying). This set:
181 / 190 ("Thank") / 205 Hz, 23 / 40 / 35% voiced, levels within 1.2 LU.</p>"""]
o.append(row("Scene 1 (son.mp3)", "s1/son.mp3", "Your Scene 1 pick, the target: \"Mummy ne banaya hai. Sach mein achha hai.\" 204 Hz, 41% voiced, -23.9 LUFS.", "ref"))
o.append(row("Scene 6 joined", "s456/qa/s6v3-set.mp3", "The three lines below on the reference starts 128.42, 131.44 and 134.18 s; speech ends about 138.1, before the cut at 138.57. Raw levels.", "pick"))
for k, n in PICK:
    o.append(row(k, f"s456/s6v3/takes/{k}.mp3", f"\"{LINE[k[:4]]}\" {nums(k)}. {n}", "pick"))
o.append('<p class="warn">Listen for: does line 1 say "jala" or "chala"? In this low, breathy read the "j" goes soft on almost every take. If you hear "chala", the alternate sets below swap line 1, or I re-record that one word. Also listen for a voice change at "Thank you" (three separate requests).</p></section>')
o.append('<section><h2>Scene 6 v3: alternate sets</h2>')
o.append(row("alt: line 1 v3g", "s456/s6v3/set-alt-g.mp3", "v3g + v3b + v3a: 189 / 190 / 205 Hz, the closest pitch match, but Whisper hears \"chala\"."))
o.append(row("alt: line 1 v3d", "s456/s6v3/set-alt-d.mp3", "v3d + v3b + v3a: 218 / 190 / 205 Hz, more voice on line 1, levels within 0.3 LU, Whisper hears \"chala\"."))
o.append("</section>")
for l in ("s6l1", "s6l2", "s6l3"):
    ks = sorted([k for k in M if k.startswith(l + "-v3") and k not in dict(PICK)], key=lambda k: M[k].get("score", 99))
    o.append(f'<section><h2>Scene 6 v3, line {l[-1]}: other takes</h2><p class="line">"{html.escape(LINE[l])}"</p>')
    for k in ks:
        o.append(row(k, f"s456/s6v3/takes/{k}.mp3", f"{TAGS[k.split('-')[1]]}. {nums(k)}. {OTHER.get(k, '')}"))
    o.append("</section>")
o.append("""<section><h2>Scene 6 v2 <span class="badge b-old">before (too normal)</span></h2><p class="note">Kept only to compare. [calmly]: on his pitch but 65 to 81% voiced.</p>""")
for k in ("s6l1-v2a", "s6l2-v2a", "s6l3-v2a"):
    o.append(row(k, f"s456/s6v2/takes/{k}.mp3", f"\"{LINE[k[:4]]}\" {nums(k)}.", "old"))
o.append(row("v2 joined", "s456/qa/s6v2-set.mp3", "Same reference starts.", "old"))
o.append("""</section><section><h2>Scene 6 round 1 <span class="badge b-old">before (too sad)</span></h2><p class="note">Kept only to compare. 297 to 307 Hz: you said it was too sad.</p>""")
for k, f in (("s6l1-a", "s6l1-a"), ("s6l2-a", "s6l2-a"), ("s6l3-c", "s6l3-c")):
    o.append(row(k, f"s456/takes/{f}.mp3", f"\"{LINE[k[:4]]}\" {nums(k)}.", "old"))
o.append(row("Round 1 joined", "s456/qa/s6-set.mp3", "Same reference starts.", "old"))
o.append('</section><p class="note">Numbers: <code>s456/s6v3/</code> (measures.jsonl against son.mp3, thirds, words, sets) and <code>s456/TONE-s6v3.md</code>.</p>\n</body></html>\n')
open("../s456-takes.html", "w").write("\n".join(o))
