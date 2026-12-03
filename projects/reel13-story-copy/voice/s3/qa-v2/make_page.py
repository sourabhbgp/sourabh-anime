"""Builds voice/s3-takes.html from the QA verdicts (QA-v2.md) and measures.jsonl. Run from voice/s3."""
import json, html
M = {(json.loads(l)["dir"], json.loads(l)["file"][:-4]): json.loads(l) for l in open("qa-v2/measures.jsonl")}
LINES = [("maa1", "Line 1, shot S3-02: MAA", "Le beta, tera tiffin."),
         ("maa2", "Line 2, shot S3-03: MAA (close on her eyes)", "Maaf karna beta... kal bhi jal gaya tha na? Meri aankhein... ab theek se dikhta nahi."),
         ("boy3", "Line 3, shot S3-04: BOY", "Koi baat nahi, Mummy. Achha tha. Sach mein."),
         ("boy4", "Line 4, shot S3-05: BOY", "Thank you, Mummy."),
         ("maa5", "Line 5, shot S3-06: MAA", "Thank you, beta.")]
SET = {"maa1": ("maa-c", "Same request as line 2, so one voice. 186 Hz, even, not bright. One Whisper model heard \"beta\" as \"beka\": check it by ear."),
       "maa2": ("maa-c", "196 Hz (round 1 was 234), \"Meri\" stays low, fully voiced, no crying cue. Its pauses are short: the joined player opens them to the reference."),
       "boy3": ("single-f", "The most voiced line 3 of all takes, \"Sach mein\" included. Only a short low creak at the end of \"tha\"."),
       "boy4": ("single-e", "Same pitch as his line 3, unhurried. Quiet breath before and after the words (cut at 1.26 s if the end sounds like a sigh)."),
       "maa5": ("maa-a", "187 Hz, \"beta\" fully voiced, same level as lines 1 and 2. If it sounds lighter than them, use scene-a below.")}
OTHER = {"maa1": [("scene-a", "Flattest line 1, clean words; from another request than line 2."), ("maa-d", "181 Hz; one model ran \"Le beta\" together."), ("scene-b", "Passes alone but loudest line 1: no matching set.")],
         "maa2": [("scene-b", "199 Hz, no lift on \"Meri\", clean words; a short creak on \"tha na\"."), ("maa-d", "200 Hz; one model heard \"bikhta\", a little creaky on \"gaya tha\".")],
         "boy3": [("single-a", "At his Scene 1 pitch, but \"tha\" and \"mein\" end in creak: may read a bit tired.")],
         "boy4": [("scene-a", "Closest pitch to line 3, fully voiced, but quick (0.8 s)."), ("scene-b", "Fully voiced, quick (0.8 s); one model heard \"tak-yu\"."),
                  ("single-c", "Voiced; an out-breath after \"Mummy\": cut at 1.07 s."), ("single-b", "Voiced, but brighter (\"Thank\" +2 st) and loudest.")],
         "maa5": [("scene-a", "Flattest, a little slower and softer: the swap if maa-a sounds light."), ("maa-f", "181 Hz; short creak on \"beta\"."),
                  ("maa-e", "Clean words, but the farthest voice colour from lines 1 and 2; creaky \"beta\".")]}
FAILS = {"maa1": "maa-a, maa-e, maa-f bright (lifted \"Le\", the round 1 happy shape); maa-b words garbled.",
         "maa2": "scene-a \"jal\" heard as \"chal\" by both models; maa-a, maa-b, maa-e, maa-f jump 2 st or more above line 1 (the round 1 jump).",
         "boy3": "scene-a, single-b, single-g bright; scene-b, single-c, single-d, single-e breathy or unvoiced on \"achha tha / sach mein\"; single-c, single-d also low.",
         "boy4": "single-a whispered \"Thank\"; single-d bright (+4 st).",
         "maa5": "scene-b drops low (153 Hz); maa-c creaky; maa-b and maa-d \"beta\" misheard by both models."}
R1 = {"maa1": ["t1", "t2", "t3"], "maa2": ["t1", "t2", "t3"], "boy3": [f"t{i}" for i in range(1, 9)], "boy4": ["t1", "t2", "t3"], "maa5": ["t1", "t2", "t3"]}
R1PICK = {"maa1-t1", "maa2-t2", "boy3-t5", "boy4-t1", "maa5-t2"}
def nums(d, f):
    m = M[(d, f)]
    return f"{m['f0']} Hz, {m['lufs']:.1f} LUFS, {m['voiced']}% voiced"
def row(tag, src, note, cls=""):
    return f'<div class="row{(" " + cls) if cls else ""}"><span class="tag">{tag}</span><audio controls src="{src}"></audio><span class="note">{html.escape(note)}</span></div>'
o = ["""<!doctype html><html><head><meta charset="utf-8"><title>Reel 13 Scene 3: voice takes</title><style>
body{background:#151515;color:#e8e4dc;font:17px/1.5 -apple-system,system-ui,sans-serif;padding:28px 40px;max-width:980px}
h1{font-size:24px;margin:0 0 6px}.sub{color:#a9a39a}section{border-top:1px solid #333;padding:16px 0}h2{font-size:19px;margin:0 0 4px}
.line{color:#f3d9a4}.row{display:flex;align-items:center;gap:14px;margin:8px 0}.tag{width:130px;color:#c9a15a;flex:none}.note{color:#8f8a82;font-size:14px}
.pick .tag{color:#7fd17f;font-weight:600}.dir{color:#d7cfc2}.before{opacity:.75}.fail{color:#b07a6a;font-size:14px}</style></head><body>
<h1>Reel 13, Scene 3: voice takes v2 (one steady tone)</h1>
<p class="sub">Your note on round 1: Maa very happy, then very sad, and the son very sad. New direction in <code>s3/TONE-v2.md</code>.
An independent QA checked every v2 take against your rule (Maa one gentle tired tone in all three lines, the boy calm and
fully voiced, every word heard). It cannot listen: the verdicts are from measurement, your ear decides. Full report:
<code>s3/QA-v2.md</code>. Pitch is the median.</p>
<section><h2>QA set: the five lines in order</h2>
<p class="dir">Maa's three lines sit within 0.9 semitones and 0.2 LU of each other (round 1: 3.3 st and 3.6 LU).</p>
""" ]
for key, title, line in LINES:
    t, note = SET[key]
    o.append(row(f"{key[:-1].upper()} {key[-1]}", f"s3/v2/{key}-{t}.mp3", f"\"{line}\" ({key}-{t}) {nums('v2', key + '-' + t)}. {note}", "pick"))
o.append(row("All five joined", "s3/qa-v2/qa-set.mp3", "Each line on its reference start (61.3, 63.2, 78.3, 84.5, 88.4 s); line 2's four phrases on the reference phrase starts (63.2, 64.6, 68.6, 70.5), cut in its own pauses. Raw levels: the boy is about 4 LU louder than Maa until the mix. The long silence before the boy is the reference's reaction shot.", "pick"))
o.append("</section>")
for key, title, line in LINES:
    o.append(f'<section><h2>{title}: other passing takes</h2><p class="line">"{html.escape(line)}"</p>')
    for t, note in OTHER[key]:
        o.append(row(t, f"s3/v2/{key}-{t}.mp3", f"{nums('v2', key + '-' + t)}. {note}"))
    o.append(f'<p class="fail">Failed: {html.escape(FAILS[key])}</p></section>')
o.append('<section class="before"><h2>Before: round 1 (rejected by your ear)</h2>')
for key, title, line in LINES:
    for t in R1[key]:
        f = f"{key}-{t}"
        o.append(row(f + (" (was picked)" if f in R1PICK else ""), f"s3/{f}.mp3", nums("s3", f)))
o.append("</section>\n<p class=\"note\">Numbers: <code>s3/qa-v2/measures.jsonl</code> (pitch, loudness, voicing, AST), <code>breath.jsonl</code> (whisper vs creak), <code>heard.jsonl</code> (two Whisper models), <code>perword.txt</code>.</p>\n</body></html>\n")
open("../s3-takes.html", "w").write("\n".join(o))
