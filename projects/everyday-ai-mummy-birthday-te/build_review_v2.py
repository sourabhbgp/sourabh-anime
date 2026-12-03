#!/usr/bin/env python3
"""Puts the v2 section (job 3A) on top of review.html, between <!--v2--> markers (re-run safe), and writes the
alternate-take mp3s it plays (voice/v2/alts/). Reads audio/dub-te-v2.json, audio/check-v2.json, voice/v2/heard.txt.
Run: python3 projects/everyday-ai-mummy-birthday-te/build_review_v2.py"""
import html, json, os, re, subprocess

ME = os.path.dirname(os.path.abspath(__file__)) + "/"
R = json.load(open(ME + "audio/dub-te-v2.json"))
L = {x["id"]: x for x in json.load(open(ME + "lines.json"))}
EN = {k: L[k]["en"] for k in L}
EN.update({"05": "I want to go to Birla Mandir. Tell me a sweet shop on the way... how do I walk there?",
           "06": "Walking, about twenty-one minutes. On your way is Lakdikapul, there are sweet shops there.",
           "07": "Here, Nanna, prasadam from the temple. I brought your favourite kaju katli too.",
           "08": "Amma, later! Put it there.", "09": "Son! Payasam or carrot halwa? What should I make... for you?",
           "11": "I've kept your food, dear... when you have time... eat.", "e2": "I brought kaju katli too",
           "beta": "Son!", "aaj": "Payasam, or carrot halwa?", "shout": EN["H3"]})
heard = {}
for blk in open(ME + "voice/v2/heard.txt").read().split("\n\n"):
    m = re.match(r"(\S+)\s+script:.*\n\s+heard:\s+(.*)", blk.strip())
    if m: heard[m.group(1)] = m.group(2)
PICK = {"01": "narrator A of 2 (name spelled 'Saurabh')", "02": "S1 D of 5", "03": "S1 B of 5", "04": "S1 C of 5",
        "05": "S2 A of 2", "06": "Janaki (picked over Riya Rao, Madhavi)", "07": "S3 B of 3", "08": "S3 B of 3",
        "09": "S5 C of 4", "10": "S5 C of 4", "11": "S5 B of 4", "12": "v1 (unchanged)", "14": "v1 (unchanged)",
        "15": "narrator A of 2", "e1": "from 02 take", "e2": "from 07 take", "e3": "from 10 take",
        "beta": "S5 C", "aaj": "S5 C", "shout": "S5 C"}
e = html.escape


def mp3(path, out):
    if not os.path.exists(ME + out):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", ME + path, "-c:a", "libmp3lame", "-b:a", "160k", ME + out], check=True)
    return out


# alternates of the sad-part lines (dry, as cut for the pick), so a pick can be changed by ear
os.makedirs(ME + "voice/v2/alts", exist_ok=True)
ALTS = {"09": [("A", "s5-A", 0, 4.95), ("B", "s5-B", 0, 4.94), ("C (used)", "s5-C", 0, 5.23), ("D", "s5-D", 0, 5.72)],
        "10": [("A", "s5-A", 5.32, 10.43), ("B", "s5-B", 5.32, 10.64), ("C (used)", "s5-C", 5.56, 10.83), ("D", "s5-D", 5.99, 11.43)],
        "11": [("A", "s5-A", 11.05, 15.6), ("B (used)", "s5-B", 11.21, 15.66), ("C", "s5-C", 11.30, 15.68), ("D", "s5-D", 11.89, 16.07)],
        "02": [("A (with a laugh, 0.4 s too long)", "s1-A", 0, 3.6), ("C", "s1-C", 0, 2.75), ("D (used)", "s1-D", 0, 2.46)]}
alt_rows = ""
for lid, alts in ALTS.items():
    cells = ""
    for name, tk, a, b in alts:
        o = f"voice/v2/alts/{lid}-{tk}.mp3"
        if not os.path.exists(ME + o):
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", ME + f"voice/v2/takes/{tk}.mp3", "-af", f"atrim={a}:{b}",
                            "-c:a", "libmp3lame", "-b:a", "160k", ME + o], check=True)
        cells += f"<td><b>{e(name)}</b><br><audio controls preload='none' src='{o}'></audio></td>"
    alt_rows += f"<tr><td>{lid}</td>{cells}</tr>"

rows = ""
for h in R["hook"]:
    hid = {"beta": "H1", "aaj": "H2", "shout": "H3"}[h["piece"]]
    rows += (f"<tr><td>{hid}</td><td>{h['speaker']}</td><td><audio controls preload='none' src='voice/v2/mp3/hook-{h['piece']}.mp3'></audio></td>"
             f"<td><b>{e(h['roman'])}</b></td><td>{e(EN[h['piece']])}</td><td>{h['at']:.2f} to {h['ends']:.2f}</td><td>{h['dur']:.2f}</td>"
             f"<td>{e(PICK[h['piece']])}</td><td class='te'><small>{e(heard.get('hook-' + h['piece'], ''))}</small></td></tr>")
for b in sorted(R["beats"] + R["echoes"], key=lambda x: x["posted_start"]):
    cls = " class='tight'" if b["dur"] > b["slot"] else ""
    rows += (f"<tr{cls}><td>{b['id']}</td><td>{b['speaker']}</td><td><audio controls preload='none' src='voice/v2/mp3/{b['id']}.mp3'></audio></td>"
             f"<td><b>{e(b['roman'])}</b></td><td>{e(EN[b['id']])}</td><td>{b['posted_start']:.2f} to {b['posted_end']:.2f}</td>"
             f"<td>{b['dur']:.2f} / {b['slot']:.2f}</td><td>{e(PICK[b['id']])}</td><td class='te'><small>{e(heard.get(b['id'], ''))}</small></td></tr>")
mx = R["mix"]
am = "".join(f"<td><b>{n}</b><br><audio controls preload='none' src='voice/v2/test/am-{k}.mp3'></audio></td>"
             for k, n in (("janaki", "Janaki (used)"), ("riya", "Riya Rao (v1 voice)"), ("madhavi", "Madhavi")))
sec = f"""<!--v2-->
<h2>Job 3A: Telugu dub audio v2 (your notes on PREVIEW-te-v1b)</h2>
<div class="v">The whole reel with the v2 voices. Length {mx['dur']} s (posted 140.765 s). Loudness {mx['I_LUFS']} LUFS, true peak
{mx['TP_dBTP']} dBTP (posted {mx['posted']['I_LUFS']} LUFS, {mx['posted']['TP_dBTP']} dBTP).<br>
Changed: her S5 line is longer ("Em cheyamantav... nee kosam?") and still ends where his shout cuts in; Ask Maps is in Telugu
(new voice Janaki); Mummy and Beta are re-recorded with emotion tags (S1 to S3 light, S5 hurt); the narrator says "Saurabh" and
"part two" clearly; the echoes are louder.</div>
<p><audio controls preload="auto" src="audio/dub-te-v2.mp3" style="max-width:100%"></audio></p>
<p><small>Per line: the dry voice (no music). Yellow rows run past the Hindi slot into silence (allowed: see the report).</small></p>
<table><tr><th>id</th><th>speaker</th><th>listen</th><th>Telugu (roman)</th><th>English</th><th>plays at</th><th>size s</th><th>take</th><th>heard (Whisper)</th></tr>{rows}</table>
<p><b>Other takes of the key lines</b> (dry), in case your ear picks differently:</p>
<table>{alt_rows}</table>
<p><b>Ask Maps voice</b> (same Telugu line):</p><table><tr>{am}</tr></table>
<!--/v2-->
"""
p = ME + "review.html"; s = open(p).read()
s = re.sub(r"<!--v2-->.*?<!--/v2-->\n", "", s, flags=re.S)
anchor = "<p>Same picture, music and room sound as the posted reel; only the voices change.</p>\n"
assert anchor in s
s = s.replace(anchor, anchor + sec)
open(p, "w").write(s)
print("review.html updated")
