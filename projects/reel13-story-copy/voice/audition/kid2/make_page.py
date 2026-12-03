"""Writes voice/audition-kid2.html from the measures, Whisper results and timbre distances."""
import json, html
from pathlib import Path
import numpy as np, librosa
V = Path("projects/reel13-story-copy/voice"); D = V / "audition/kid2"
M = {Path(json.loads(l)["file"]).name if "s1/" not in json.loads(l)["file"] else "s1/" + Path(json.loads(l)["file"]).name: json.loads(l) for l in open(D / "measures.jsonl")}
H = {}
for f in ["heard-a.jsonl", "heard-b.jsonl", "heard-s1.jsonl"]:
    for l in open(D / f):
        d = json.loads(l); k = d["file"]; k = ("s1/" + Path(k).name) if "s1/" in k else Path(k).name; H[k] = d["heard"]
def emb(p):
    y, sr = librosa.load(p, sr=16000, mono=True)
    m = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13, hop_length=160); rms = librosa.feature.rms(y=y, hop_length=160)[0][: m.shape[1]]
    return m[1:, rms > 0.25 * np.median(rms[rms > 0])].mean(axis=1)
E = {n: emb(D / f"{n}-a.mp3") for n in ["bhola", "pintu", "riya", "kavya", "adik", "bittu", "nishant", "yatin", "prayan", "amit"]}
E["boy"] = emb(D / "ref-boy-a.mp3"); E["chhota"] = emb(D / "ref-chhota-a.mp3")
def dist(n):
    if n not in E: return ""
    parts = [f"{k} {np.linalg.norm(E[n]-E[k]):.0f}" for k in ["adik", "bittu", "boy", "chhota"] if k != n]
    return "<div class='m'>timbre distance: " + ", ".join(parts) + "</div>"
def cell(key, src):
    if key not in M: return "<td></td>"
    m = M[key]; h = H.get(key, "")
    return (f"<td><audio controls preload='none' src='{src}'></audio><div class='m'>{m['f0']} Hz, spread {m['spread']} st<br>"
            f"F1 {m['F1']} F2 {m['F2']} F3 {m['F3']}" + (f"<br>heard: <span lang='hi'>{html.escape(h)}</span>" if h else "") + "</div></td>")
rows = [
 ("pick", "PICK", "Riya, Children Storytelling (adult-made, gender neutral)", "4RloeZf2FRvGiu4uoKOf", "riya",
  "Closest to the reference kid's shouted pitch (463 Hz vs 509) and the most distinct timbre from every cast voice on this line (nearest is Bittu at 47, wider than Adik to Bittu at 39). Risk: an adult doing a kid with soft clarity; she may read girlish or sweet rather than mean. Listen for that first."),
 ("short", "shortlist", "Pintu, Playful Comedic Character", "oT6YGCPblY04TqTskA2d", "pintu",
  "A boyish, bouncy comic voice, 420 Hz on the shout. Timbre sits close to Bittu (33, nearer than Adik is to Bittu) and almost identical to Amit (16); Scene 1 measured near-adult formants. His laughing take dropped to 275 Hz and laughs less. Best fallback if Riya sounds like a girl."),
 ("short", "shortlist", "Bhola, Soft, Innocent and Cheerful", "d7G4zsIoYxHBAwkKbqs5", "bhola",
  "Clearly a child and loud enough (474 Hz), but the nearest timbre to CHHOTA (26): he could sound like the lead's own younger self, and soft-innocent is the wrong persona for a mean kid."),
 ("short", "shortlist", "Kavya, Cute and Engaging (tagged male, described as a girl)", "bA58y3FqVI6b6gTNh0oT", "kavya",
  "High and childlike (477 Hz), but in the same timbre cluster as BOY, CHHOTA and Bhola (30 to 36): likely reads 7 to 8. Whisper missed 'sab' in the laughing take."),
 ("tried", "screened", "Nishant M, Playful, Relatable and Funny", "libO4zik1vSTqRw18D3i", "nishant", "Naughty persona, but only 309 Hz shouting: a young man, not an 11 year old."),
 ("tried", "screened", "Yatin, Fun and Playful Character", "7M0JpWdLkoBBL8M1moPi", "yatin", "315 Hz shouting: a young man's voice. Out."),
 ("tried", "screened", "Prayan, Playful Comedy Character", "p7nMaiIUHqy2txuz7pTB", "prayan", "300 Hz, timbre near Adik (27), and Whisper missed 'jala'. Out."),
 ("tried", "screened", "Amit, Children Cartoon Character", "NbvR1eY6Q8ivACdEO8PV", "amit", "Nearly the same timbre as Pintu (16) with a wild 28 st pitch swing; reel five measured him as an adult cartoon voice. Out."),
]
out = ["""<!doctype html><html><head><meta charset="utf-8"><title>Reel 13 Scene 2: KID2 voice audition</title>
<style>body{font:15px/1.45 system-ui,sans-serif;margin:24px;max-width:1350px;color:#222}table{border-collapse:collapse;width:100%;margin-bottom:28px}
td,th{border:1px solid #ddd;padding:8px;vertical-align:top;text-align:left}th{background:#f4f4f4}audio{width:230px}.m{font-size:12px;color:#555;margin-top:4px}
tr.pick{background:#e9f8e9}tr.short{background:#fafae6}tr.ref{background:#eef2fb;color:#445}tr.tried{color:#777}.tag{font-size:11px;text-transform:uppercase;letter-spacing:.05em}
tr.pick .tag{color:#187a18;font-weight:700}code{font-size:11px;color:#888}</style></head><body>
<h1>Reel 13 Scene 2: KID2 voice audition</h1>
<p><b>KID2</b>, about 11: loud, show-off, mean-gleeful; stands up, points and announces to the class while laughing. Line (proposal): <i>Oye, sab dekho! Iska khaana jala hua hai!</i></p>
<p>Eleven v4, Text to Dialogue, stability 0.0 (as <code>cast.json</code>), one request per take. Mood A: <code>[excited] [shouting]</code>. Mood B: <code>[mischievously] [laughing]</code> with a laugh mid-line and at the end. Pitch = median F0 (pYIN), spread = p10 to p90 in semitones; F1 to F3 = LPC (unreliable on shouted lines above 400 Hz: compare within one column only). Timbre distance = mean MFCC difference on the mood A line (bigger = more different; Adik to Bittu, which Sourabh accepted as two kids, is 39). "heard" = Whisper large-v3-turbo, Hindi. Nothing here was judged by ear: pick by ear.</p>
<p><b>Reference kid</b> (the video, 0:32.8 to 0:35.1, "Guys, look at his lunch! It's burnt!"): 509 Hz, flat 5.3 st spread. On this line Adik shouts at 402 Hz and Bittu at 370 Hz, so KID2 should sit above both.</p>
<p><b>Pick:</b> Riya (most distinct from the cast, nearest the reference pitch). If she sounds like a girl: Pintu.</p>
<table><tr><th>Voice</th><th>A: loud gleeful announce</th><th>B: laughing through it</th><th>How it sounds (by measure and library description)</th></tr>"""]
for cls, tag, name, vid, key, note in rows:
    out.append(f"<tr class='{cls}'><td><b>{html.escape(name)}</b><br><span class='tag'>{tag}</span><br><code>{vid}</code>{dist(key)}</td>"
               + cell(f"{key}-a.mp3", f"audition/kid2/{key}-a.mp3") + cell(f"{key}-b.mp3", f"audition/kid2/{key}-b.mp3") + f"<td>{note}</td></tr>")
out.append("</table><h2>Reference rows</h2><table><tr><th>Voice</th><th>On KID2's line (mood A)</th><th>Scene 1 take</th><th>Note</th></tr>")
refs = [
 ("LEADKID, Adik M (the lead at 11)", "Y921BUrS17GL37pctIb8", "adik", "adik-a.mp3", "audition/kid2/adik-a.mp3", "s1/son.mp3", "s1/son.mp3", "KID2 must not sound like him: he is the boy being laughed at."),
 ("BULLY, Bittu", "4iqKdEXMW8NRF8USiS3Q", "bittu", "bittu-a.mp3", "audition/kid2/bittu-a.mp3", "s1/bully-1.mp3", "s1/bully-1.mp3", "The other mean kid: heavy and gruff. KID2 should be lighter, sharper and higher."),
 ("BOY, Mini (about 7)", "nUX4UWK0Tf1qh5zvFZWR", "boy", "ref-boy-a.mp3", "audition/kid2/ref-boy-a.mp3", None, None, "The little-kid voice: KID2 should sound older than this."),
 ("CHHOTA, Bholu (the lead at 4)", "5krdMTA5HonvWAlY2vSx", "chhota", "ref-chhota-a.mp3", "audition/kid2/ref-chhota-a.mp3", None, None, "The lead as a toddler: KID2 must not sound like him."),
]
for name, vid, key, ka, sa, kb, sb, note in refs:
    out.append(f"<tr class='ref'><td><b>{html.escape(name)}</b><br><span class='tag'>reference</span><br><code>{vid}</code>{dist(key)}</td>" + cell(ka, sa) + (cell(kb, sb) if kb else "<td></td>") + f"<td>{note}</td></tr>")
out.append("<tr class='ref'><td><b>Reference video kid</b><br><span class='tag'>reference</span></td>" + cell("ref-video-kid2.wav", "audition/kid2/ref-video-kid2.wav")
           + "<td></td><td>The feeling to match (English, from the vocal stem).</td></tr></table>")
out.append("<p>Bittu's second Scene 1 line (with the laugh): <audio controls preload='none' src='s1/bully-2.mp3'></audio></p></body></html>")
(V / "audition-kid2.html").write_text("\n".join(out))
print("wrote", V / "audition-kid2.html")
