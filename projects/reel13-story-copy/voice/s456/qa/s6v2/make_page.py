"""Builds voice/s456-takes.html after the Scene 6 v2 QA (s456/QA-s6v2.md). Order: Scene 4 QA set (approved), the NEW
Scene 6 QA set (v2a) with the three lines joined, other passing v2 takes, round-1 Scene 6 at the bottom as
'before (too sad)'. Run from voice/s456."""
import json, html
M = {json.loads(l)["file"][:-4]: json.loads(l) for l in open("qa/measures.jsonl") if json.loads(l)["dir"] == "takes"}
M.update({json.loads(l)["file"][:-4]: json.loads(l) for l in open("qa/s6v2/measures.jsonl")})
def nums(f):
    m = M[f]; return f"{m['f0']} Hz, {m['lufs']:.1f} LUFS, {m['voiced']}% voiced"
def row(tag, src, note, cls=""):
    return f'<div class="row{(" " + cls) if cls else ""}"><span class="tag">{html.escape(tag)}</span><audio controls src="{src}"></audio><span class="note">{html.escape(note)}</span></div>'
o = ["""<!doctype html><html><head><meta charset="utf-8"><title>Reel 13 Scenes 4 and 6: voice takes</title><style>
body{background:#151515;color:#e8e4dc;font:17px/1.5 -apple-system,system-ui,sans-serif;padding:28px 40px;max-width:980px}
h1{font-size:24px;margin:0 0 6px}.sub{color:#a9a39a}section{border-top:1px solid #333;padding:16px 0}h2{font-size:19px;margin:0 0 4px}
.line{color:#f3d9a4}.row{display:flex;align-items:center;gap:14px;margin:8px 0}.tag{width:150px;color:#c9a15a;flex:none}.note{color:#8f8a82;font-size:14px}
.pick .tag{color:#7fd17f;font-weight:600}.ok .tag{color:#8fb8e0;font-weight:600}.old .tag{color:#9a8f86}.dir{color:#d7cfc2}.fail{color:#b07a6a;font-size:14px}
.badge{font-size:13px;padding:2px 8px;border-radius:10px;margin-left:8px;vertical-align:middle}.b-ok{background:#24405a;color:#bcd8f2}.b-new{background:#2d4a2d;color:#bfe6bf}.b-old{background:#3a2f2a;color:#c9b3a3}
.warn{border-left:3px solid #d9a441;padding:6px 12px;color:#e8d3a8}</style></head><body>
<h1>Reel 13, Scenes 4 and 6: voice takes</h1>
<p class="sub">Scene 4 is the set you approved. Scene 6 is new: you said round 1 was too sad, so the boy was re-recorded
moved, not crying: quiet, warm, grateful, a small catch at most, near his calm voice. An independent QA checked every
new take (pitch, voice vs whisper per word, two Whisper models, loudness, length). It cannot listen: the verdicts are
from measurement, your ear decides. Full report: <code>s456/QA-s6v2.md</code>. Pitch is the median. Scene 5 has no words.</p>
<section><h2>Scene 4: the two lines in order <span class="badge b-ok">approved</span></h2>"""]
for key, line, note in [("s4bully-e", "Chal, dekhte hain aaj ka...", "Smug and lazy, \"ka...\" fades on breath."),
                        ("s4boy-e", "Lagta hai aaj Mummy ne kuch alag tarah se banaya hai.", "His calm Scene 3 voice, puzzled.")]:
    o.append(row(key, f"s456/takes/{key}.mp3", f"\"{line}\" {nums(key)}. {note}", "ok"))
o.append(row("Scene 4 joined", "s456/qa/s4-set.mp3", "Each line on its reference start (bully 96.82 s, boy 113.70 s). The long silence is the lid-lift and sulk shots.", "ok"))
o.append("""</section><section><h2>Scene 6: the three lines in order <span class="badge b-new">new QA set</span></h2>
<p class="dir">One request, tag [calmly] on every line, "Thank you... Mummy." for the catch. 222 Hz / "Thank" 210 Hz / 223 Hz:
within 1 semitone, about 5 semitones lower than round 1 (303 to 309 Hz) and on his calm voice (Scene 3 and 4 picks 196 to 210 Hz).</p>""")
for key, line, note in [("s6l1-v2a", "Ab jala hua nahi lagta...", "Every word voiced; \"-ta...\" goes low and rough and ends on a soft out-breath: the trail, not a whisper."),
                        ("s6l2-v2a", "Thank you, Mummy.", "The catch: a soft breath and a short pause after \"you\", then a low, voiced \"Mummy\". \"Thank\" voiced."),
                        ("s6l3-v2a", "Aapko dikhta bhi nahi... phir bhi aap itni koshish karti ho.", "Voiced throughout, small lift on \"Aapko\", settles low on \"karti ho\". Fits before the cut.")]:
    o.append(row(key, f"s456/s6v2/takes/{key}.mp3", f"\"{line}\" {nums(key)}. {note}", "pick"))
o.append(row("Scene 6 joined", "s456/qa/s6v2-set.mp3", "Lines on the reference starts 128.42, 131.44 and 134.18 s; ends 137.93, before the cut at 138.57. Raw levels: line 2 is about 3 dB quieter until the mix.", "pick"))
o.append('<p class="warn">Listen for: is "lagta..." too breathy at its end, and does the pause in "Thank you... Mummy" feel like a catch or like a stop? If the pause is too long, line 2 alternate v2d below has none.</p></section>')
o.append('<section><h2>Scene 6: other passing new takes</h2>')
for key, line, note in [("s6l2-v2d", "Thank you, Mummy.", "No pause, the most voiced line 2, but \"Thank\" starts brighter (about 270 to 290 Hz) and it is a different request: listen for a voice change."),
                        ("s6l3-v2b", "Aapko dikhta bhi nahi... phir bhi aap itni koshish karti ho.", "On target (217 Hz) and quietest, but \"Aapko\" is weak (29% voiced, rough) and \"phir\" is breathy. Different request.")]:
    o.append(row(key, f"s456/s6v2/takes/{key}.mp3", f"\"{line}\" {nums(key)}. {note}"))
o.append('<p class="note">Line 1: none other passes.</p>')
o.append('<p class="fail">Failed: line 1 v2b (both models hear "chala" and "rakhta/ragta"; "Ab" whispered), v2c ("Ab" whispered 0.27 s, "jala" mostly breath), v2d (bright, 283 Hz). Line 2 v2b (whispered "Thank"), v2c (squeaky high "Thank"). Line 3 v2c (244 Hz and over its slot with the sniff), v2d (bright, 288 Hz).</p></section>')
o.append('<section><h2>Scene 6 round 1 <span class="badge b-old">before (too sad)</span></h2><p class="note">Kept only to compare. 303 to 309 Hz: you said it was too sad.</p>')
for key, line in [("s6l1-a", "Ab jala hua nahi lagta..."), ("s6l2-a", "Thank you, Mummy."), ("s6l3-c", "Aapko dikhta bhi nahi... phir bhi aap itni koshish karti ho.")]:
    o.append(row(key, f"s456/takes/{key}.mp3", f"\"{line}\" {nums(key)}.", "old"))
o.append(row("Round 1 joined", "s456/qa/s6-set.mp3", "Same reference starts.", "old"))
o.append("</section><p class=\"note\">Numbers: <code>s456/qa/s6v2/</code> (measures, breath, wordclass, perword, detail, heard) and <code>s456/qa/measures.jsonl</code> for Scene 4 and round 1.</p>\n</body></html>\n")
open("../s456-takes.html", "w").write("\n".join(o))
