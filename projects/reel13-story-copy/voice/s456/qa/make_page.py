"""Builds voice/s456-takes.html from the QA verdicts (s456/QA.md) and qa/measures.jsonl. Run from voice/s456."""
import json, html
M = {json.loads(l)["file"][:-4]: json.loads(l) for l in open("qa/measures.jsonl") if json.loads(l)["dir"] == "takes"}
def nums(f):
    m = M[f]; return f"{m['f0']} Hz, {m['lufs']:.1f} LUFS, {m['voiced']}% voiced"
def row(tag, src, note, cls=""):
    return f'<div class="row{(" " + cls) if cls else ""}"><span class="tag">{html.escape(tag)}</span><audio controls src="{src}"></audio><span class="note">{html.escape(note)}</span></div>'
LINES = [("s4bully", "Scene 4, shot S4-01: BULLY", "Chal, dekhte hain aaj ka...", "e",
          "Smug and lazy: a high \"Chal\", a drawn \"aaaj\", then \"ka...\" fades on breath. No question lift. Closest of the five to his Scene 2 voice. If it sounds polite, try a below."),
         ("s4boy", "Scene 4, shot S4-04: BOY", "Lagta hai aaj Mummy ne kuch alag tarah se banaya hai.", "e",
          "The only take on his Scene 3 voice (the others are 4 to 5 semitones brighter). Every word voiced, falls to a plain statement."),
         ("s6l1", "Scene 6, shot S6-01: BOY line 1", "Ab jala hua nahi lagta...", "a",
          "Same request as line 2. \"jala\" is the softest word: one Whisper model heard \"chala\" alone (both hear \"jala\" in the joined file). Check it by ear."),
         ("s6l2", "Scene 6, shot S6-01: BOY line 2", "Thank you, Mummy.", "a",
          "The only line 2 that says \"Thank\" with voice (the other four whisper it). \"Mummy\" cracks low: that is the break, not a whisper."),
         ("s6l3", "Scene 6, shot S6-01: BOY line 3", "Aapko dikhta bhi nahi... phir bhi aap itni koshish karti ho.", "c",
          "Same pitch as lines 1 and 2 (within 0.3 semitones), every word voiced, fits before the cut.")]
OTHER = {"s4bully": [("a", "Says \"Chal\" inside a 1.3 s breathy snicker; the classifier hears a sigh, so it may sound bored. Trim the lead-in if used."),
                     ("d", "The asked snicker before \"Chal\", same risk as a; the farthest from his Scene 2 voice colour.")],
         "s4boy": [], "s6l1": [("b", "The cleanest line 1, but lower (266 Hz) than the only usable line 2: they would not match.")],
         "s6l2": [], "s6l3": [("a", "Same request as lines 1 and 2, fully voiced, but it jumps up (336 Hz, +1.8 semitones). Use if c sounds like another voice.")]}
FAILS = {"s4bully": "b polite (every word at one level, a slight question lift); c whispered \"dekhte\".",
         "s4boy": "a, b, c, d bright (267 to 278 Hz, his cheerful range); b also too long for the cut.",
         "s6l1": "c and d whispered \"Ab\" (d also sobs past its slot); e heard as \"chala\" by both models.",
         "s6l2": "b, c, d, e whispered \"Thank\".",
         "s6l3": "b and d whispered \"Aapko\"; e whispered \"aap\"; d and e too long for the slot."}
o = ["""<!doctype html><html><head><meta charset="utf-8"><title>Reel 13 Scenes 4 and 6: voice takes</title><style>
body{background:#151515;color:#e8e4dc;font:17px/1.5 -apple-system,system-ui,sans-serif;padding:28px 40px;max-width:980px}
h1{font-size:24px;margin:0 0 6px}.sub{color:#a9a39a}section{border-top:1px solid #333;padding:16px 0}h2{font-size:19px;margin:0 0 4px}
.line{color:#f3d9a4}.row{display:flex;align-items:center;gap:14px;margin:8px 0}.tag{width:150px;color:#c9a15a;flex:none}.note{color:#8f8a82;font-size:14px}
.pick .tag{color:#7fd17f;font-weight:600}.dir{color:#d7cfc2}.fail{color:#b07a6a;font-size:14px}.warn{border-left:3px solid #d9a441;padding:6px 12px;color:#e8d3a8}</style></head><body>
<h1>Reel 13, Scenes 4 and 6: voice takes</h1>
<p class="sub">An independent QA checked every take against your rules: the bully never polite, the Scene 4 boy calm
and fully voiced, the Scene 6 boy crying through one steady tone, a breaking voice but no whisper, every word heard,
every line fitting its shot. It cannot listen: the verdicts are from measurement, your ear decides. Full report:
<code>s456/QA.md</code>. Pitch is the median. Scene 5 has no words.</p>
<p class="warn">Listen for this first: the Scene 6 boy is HIGH (about 305 Hz, 6 to 8 semitones above his calm voice).
The reference boy cries LOWER than his calm voice. The numbers prove one steady tone and no whisper, but they cannot
tell crying from a bright, strained voice. If it sounds bright or whiny, the report says what to re-record.</p>
<section><h2>QA set, Scene 4: the two lines in order</h2>"""]
for key, title, line, t, note in LINES[:2]:
    o.append(row(f"{key} {t}", f"s456/takes/{key}-{t}.mp3", f"\"{line}\" {nums(key + '-' + t)}. {note}", "pick"))
o.append(row("Scene 4 joined", "s456/qa/s4-set.mp3", "Each line on its reference start (bully 96.82 s, boy 113.70 s so he ends before the cut at 117.43). The long silence is the lid-lift and sulk shots. Raw levels.", "pick"))
o.append("</section><section><h2>QA set, Scene 6: the three lines in order</h2><p class=\"dir\">309 / 303 / 305 Hz: within 0.3 semitones of each other.</p>")
for key, title, line, t, note in LINES[2:]:
    o.append(row(f"{key} {t}", f"s456/takes/{key}-{t}.mp3", f"\"{line}\" {nums(key + '-' + t)}. {note}", "pick"))
o.append(row("Scene 6 joined", "s456/qa/s6-set.mp3", "Lines on the reference starts 128.42, 131.44 and 134.18 s; ends 138.30, before the cut at 138.57. Raw levels: line 3 is a little louder until the mix.", "pick"))
o.append("</section>")
for key, title, line, t, note in LINES:
    o.append(f'<section><h2>{title}: other passing takes</h2><p class="line">"{html.escape(line)}"</p>')
    if not OTHER[key]: o.append('<p class="note">None: the QA set take is the only one that passes.</p>')
    for x, n in OTHER[key]:
        o.append(row(f"{key} {x}", f"s456/takes/{key}-{x}.mp3", f"{nums(key + '-' + x)}. {n}"))
    o.append(f'<p class="fail">Failed: {html.escape(FAILS[key])}</p></section>')
o.append("<p class=\"note\">Numbers: <code>s456/qa/measures.jsonl</code> (pitch, loudness, voicing, AST), <code>wordclass.txt</code> (whisper vs creak per word), <code>heard.jsonl</code> (two Whisper models), <code>refcal.txt</code> (the reference).</p>\n</body></html>\n")
open("../s456-takes.html", "w").write("\n".join(o))
