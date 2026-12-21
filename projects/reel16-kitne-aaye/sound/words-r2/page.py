"""listen.html, picks.json, picks/ (dry). bash ../s6/run.sh page.py"""
import sys, json, html, shutil; from build_words import *
os.makedirs("clips", exist_ok=True); os.makedirs("picks", exist_ok=True); e = html.escape
L = [("w2", "Scene 2, Papa, just home", "Aur, taiyaari kaisi chal rahi hai?", "Aur, entrance ki taiyaari kaisi chal rahi hai?", "0.5 s longer", {"w2-2": "warm, a real question at the end", "w2-1": "\"entrance\" sounds a little like \"entrins\"", "w2-3": "brighter, falls at the end"}),
 ("w3", "Scene 3, Beta, at night", "Papa... agar nahi hua toh?", "Papa... agar entrance mein fail ho gaya toh?", "0.6 s longer", {"w3-1": "low and halting, stays open at the end", "w3-2": "a little higher, longer wait after \"Papa...\"", "w3-3": "slowest, a stop before the last \"toh\""}),
 ("w4a", "Scene 4, Mummy, knitting", "Result aaya, beta?", "Entrance ki taiyaari ho gayi, beta?", "0.5 s longer", {"w4a-4": "tender, and \"entrance\" is said as Papa and Beta say it", "w4a-1": "slower, a wait before \"beta\"", "w4a-2": "more casual, a wait before \"beta\"", "w4a-3": "close to the pick, \"entrins\"", "w4a-5": "lower and calmer, \"entrins\"", "w4a-6": "quickest and highest, \"entrins\""}),
 ("w4b", "Scene 4, Beta, his first answer", "Abhi nahi aaya.", "Ho rahi hai.", "0.6 s shorter", {"w4b-3": "said straight back to her, a little too quick", "w4b-1": "slower, lower", "w4b-2": "very quick, half a second"}),
 ("w4c", "Scene 4, Beta, covering", "Aa jayega. Aap tension mat lo.", "Ho jayegi. Aap tension mat lo.", "same length", {"w4c-1": "light and steady", "w4c-3": "lighter, but jumps up on \"Aap\"", "w4c-2": "quicker; \"tension\" can sound like \"pension\""}),
 ("w6", "Scene 6, Papa, at the little one's bed", "Exam hi toh hai. Subah baat karta hoon.", "Entrance hi toh hai. Subah baat karta hoon.", "same length", {"w6-j3": "new first half; \"Subah baat karta hoon\" is the one already in the film", "w6-j1": "same join, first half higher and lighter, goes up at the end", "w6-j4": "same join, high first half", "w6-3": "the pick's take, whole, with its own \"Subah\"", "w6-1": "whole take, lighter", "w6-4": "whole take, high", "w6-2": "whole take, slower and lower", "w6-5": "whole take, a stop after \"Subah\"", "w6-6": "whole take, lowest start"})]
def mp3(n):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"cuts/{n}.wav", "-b:a", "192k", f"clips/{n}.mp3"], check=True); return f"clips/{n}.mp3"
au = lambda n: f'<audio controls preload="none" src="{mp3(n)}"></audio>'
old = open("../s6/door.html").read().split("<style>")[1].split("</style>")[0]
css = old + "details{margin:0 0 6px}summary{cursor:pointer;color:#555;padding:4px 0}.w{font-weight:600}.n{color:#555}"
b = ""; P = {}
for k, where, was, now, ln, T in L:
    assert set(T) == {n for n in cutnames if key(n) == k} if (cutnames := [n for n in src if not n.startswith("old-")]) else 0, (k, T.keys())
    (n, note), *rest = T.items(); assert n == PICK[k]
    b += f'<h2>{e(where)}</h2><p class="n">{ln}</p><div class="t p"><b>New, my pick</b><span class="w">{e(now)}</span><br><span>{e(note)}</span>{au(n)}</div><div class="t"><b>In the film now</b><span>{e(was)}</span>{au("old-"+k)}</div><details><summary>{len(rest)} other takes</summary>' + "".join(f'<div class="t"><b>Take {"BCDEFGHIJ"[i]}</b><span>{e(t)}</span>{au(m)}</div>' for i, (m, t) in enumerate(rest)) + "</details>"
    sf.write(f"picks/{n}-dry.wav", src[n], SR, subtype="PCM_24"); c = J.get(n); P[k.upper()] = {"take": n, "line": now, "dry_file": f"picks/{n}-dry.wav", "from": [{"file": f"takes/{c[0]}.mp3", "s": c[1:]}, {"file": EX, "s": [5.25, 6.36], "at": 1.63}] if c else [{"file": f"takes/{n}.mp3", "s": CUT[n]}], "chain (gain, pan, wet, lowpass)": CH[k]}
json.dump(P, open("picks.json", "w"), indent=1)
open("listen.html", "w").write(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kitne aaye: the new words</title><style>{css}</style></head><body><main><h1>The new words</h1><p>Six lines. Each new line, then the line it replaces. Voices only, not in the film yet.</p>{b}<script>const A=[...document.querySelectorAll("audio")];A.forEach(x=>x.onplay=()=>A.forEach(y=>y!==x&&y.pause()));</script></main></body></html>')
