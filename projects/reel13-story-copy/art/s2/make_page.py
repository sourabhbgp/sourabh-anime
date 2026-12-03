"""Builds projects/reel13-story-copy/scene2.html (reference vs ours, per shot). Run from anywhere."""
import html, os
D = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
shots = [
 ("1", "0:27.9-0:30.1", "Same close lid lift as Scene 1; today the whole tiffin is black.", "(no words) lid, rain", ["c28.0", "c29.5"], ["S2-01a", "S2-01b"]),
 ("2", "0:30.1-0:32.8", "Two-shot at the desks: the bully leans in again.", 'BULLY: "Abey, teri mummy ne phir koyla bhej diya?" (ref: "Did your mom pack you burnt food again?")', ["c30.3", "c32.0"], ["S2-02a"]),
 ("3", "0:32.8-0:35.1", "Over his shoulder: KID2 stands up laughing, points and shouts.", 'KID2: "Oye, sab dekho! Iska khaana phir jal gaya!" (ref: "Guys, look at his lunch! It\'s burnt!")', ["c33.0", "c34.5"], ["S2-03a", "S2-03b"]),
 ("4", "0:35.1-0:43.2", "High wide: the whole class turns and stares at him (8 s, no words).", "(no words) murmur, a laugh, then only rain", ["c35.3", "c39.0", "c42.9"], ["S2-04a", "S2-04b"]),
 ("5", "0:43.2-0:47.4", "Close: he eats the burnt bite anyway with heavy half-open eyes, then closes them and shuts the lid with both hands.", "(no words)", ["c45.0", "c47.2"], ["S2-05a", "S2-05b"]),
 ("6", "0:47.4-0:54.1", "Profile at the barred window, rain outside, holding back. White flash at 0:54.1.", "(no words) rain on the bars", ["c47.6", "c51.0"], ["S2-06a"]),
]
css = """body{background:#151515;color:#e8e4dc;font:16px/1.5 -apple-system,system-ui,sans-serif;margin:0;padding:28px 40px}
h1{font-size:24px;margin:0 0 6px} .sub{color:#a9a39a;margin:0 0 20px} section{border-top:1px solid #333;padding:18px 0}
h2{font-size:20px;margin:0 0 6px} h2 span{color:#c9a15a;font-weight:500;margin-left:8px} p{margin:0 0 4px} .line{color:#f3d9a4}
.row{display:flex;gap:14px;align-items:flex-end;margin-top:10px;flex-wrap:wrap} figure{margin:0} .ref{height:260px} .ours{height:520px} img{border-radius:6px;display:block}
figcaption{color:#8f8a82;font-size:13px} .wait{height:520px;width:292px;border:1px dashed #555;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#8f8a82;text-align:center;padding:10px;box-sizing:border-box}"""
out = [f'<!doctype html><html><head><meta charset="utf-8"><title>Reel 13, Scene 2: reference vs ours</title><style>{css}</style></head><body>',
       '<h1>Reel 13, Scene 2: the reference copied shot by shot</h1>',
       '<p class="sub">Day two, the public shaming. Left: reference frames. Right: ours (Studio id under each). Hindi lines approved 2026-12-02.</p>']
for n, t, what, line, refs, ours in shots:
    figs = "".join(f'<figure><img class="ref" src="ref/copy/{r}.png"><figcaption>reference</figcaption></figure>' for r in refs)
    for o in ours:
        p = f"board/frames/{o}.png"
        figs += (f'<figure><img class="ours" src="{p}"><figcaption>{o}</figcaption></figure>' if os.path.exists(os.path.join(D, p))
                 else f'<figure><div class="wait">{o}: not drawn yet (waits for your OK on the class-corner sheet)</div><figcaption>{o}</figcaption></figure>')
    out.append(f'<section><h2>Shot {n} <span>{t}</span></h2><p>{html.escape(what)}</p><p class="line">{html.escape(line)}</p><div class="row">{figs}</div></section>')
out.append("</body></html>")
open(os.path.join(D, "scene2.html"), "w").write("".join(out))
print("ok")
