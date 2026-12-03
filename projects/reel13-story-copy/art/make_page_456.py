"""Builds projects/reel13-story-copy/scenes456.html: Scenes 4, 5 and 6 on one page, reference frames left and our drawn frames
right per cut, the approved lines (S456-DECISIONS.md). No end card (Sourabh 2026-12-02: the ending is planned
separately). Run from anywhere (no PIL needed)."""
import html, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

scenes = [
 ("Scene 4", "Day three, the perfect tiffin. 21.4 s (ref 1:36.0 to 1:57.4). Gold sun, dry.", [
  ("S4-01", "1:36.0-1:44.2", "Soft white dissolve into the same classroom, warm gold sun. Wide two-shot at the desks: his hands rest on the "
   "closed tiffin, the bully leans in smirking and talks; the boy hesitates, fingers on the lid edge, eyes down; then he starts to lift it.",
   'BULLY: "Chal, dekhte hain aaj ka..." (trails off, smirk)', ["c97.5", "c101.0", "c103.5"], ["S4-01a", "S4-01b", "S4-01c"]),
  ("S4-02", "1:44.2-1:46.3", "The same close lid lift a third time, gold sun bars on the desk: lid up, two folded golden parathas and aloo, "
   "not burnt, no butter.", "(no words) lid scrape in the quiet, music returns", ["c104.6", "c105.8"], ["S4-02a", "S4-02b"]),
  ("S4-03", "1:46.3-1:51.4", "Two-shot, tiffin open: the boy picks a piece, head down; the bully leans in, his smirk drops; he sits back "
   "and looks down, sulking.", "(no words)", ["c107.0", "c110.0"], ["S4-03a", "S4-03b"]),
  ("S4-04", "1:51.4-1:57.4", "Close over the bully's blurred shoulder: he eats a bite of paratha and aloo by hand, eyes down; tastes it, "
   "puzzled, a very small smile.", 'BOY: "Lagta hai aaj Mummy ne kuch alag tarah se banaya hai."', ["c112.0", "c115.0"], ["S4-04a", "S4-04b"]),
 ]),
 ("Scene 5", "The flashback: before dawn, the same kitchen, near dark, one blue flame. No words.", [
  ("S5-01", "1:57.4-1:59.8", "Near black: her left hand on the twin-bell clock, her burnt right forearm turns the red-banded knob; then "
   "both hands slide back and the clock stays alone.", "(no words) clock tick, knob click, gas whoosh, under the score",
   ["c118.3", "c119.5"], ["S5-01a", "S5-01b"]),
  ("S5-02", "1:59.8-2:02.5", "Close, low: her face bent to the tawa, eyes closed, listening; one blue flame behind the tawa rim.",
   "(no words) gas hiss, soft sizzle, tick", ["c120.3", "c122.2"], ["S5-02a"]),
  ("S5-03", "2:02.5-2:06.5", "The tawa on the flame, the clock beside it: one paratha pale side up; her chimta lifts and turns it; it lands "
   "golden with brown spots, not burnt, no butter.", "(no words) sizzle, flip slap", ["c122.8", "c125.6", "c126.1"],
   ["S5-03a", "S5-03b", "S5-03c"]),
 ]),
 ("Scene 6", "Back in class, gold sun: the tears. No end card: the ending is planned separately.", [
  ("S6-01", "2:06.5-2:18.6", "Close over the bully's shoulder: he eats the golden parathas by hand, eyes down. 01a dry, chewing; 01b eyes "
   "filling as he speaks (tears only, no red); 01c eyes squeezed shut; 01d one tear runs down his cheek. The wet stages are in-place edits of 01a "
   "(eyes and cheeks only).",
   'BOY: "Ab jala hua nahi lagta..." / "Thank you, Mummy." / "Aapko dikhta bhi nahi... phir bhi aap itni koshish karti ho."',
   ["c127.5", "c130.0", "c133.0", "c137.5"], ["S6-01a", "S6-01b", "S6-01c", "S6-01d"]),
  ("S6-02", "2:18.6-2:24.5", "Two-shot in gold, the desk set-up: the boy calm with a small smile, hands on his closed dabba, eyes still a "
   "little wet, not red; the bully sulking, eyes down. The camera pulls straight back to the deep wide (02b).", "(no words) music dips, returns with a soft hum", ["c139.5", "c142.5"], ["S6-02a", "S6-02b"]),
 ]),
]

css = """body{background:#151515;color:#e8e4dc;font:16px/1.5 -apple-system,system-ui,sans-serif;margin:0;padding:28px 40px}
h1{font-size:24px;margin:0 0 6px} .sub{color:#a9a39a;margin:0 0 20px} h2.scene{font-size:22px;color:#f2c46b;margin:34px 0 4px}
section{border-top:1px solid #333;padding:18px 0} h3{font-size:19px;margin:0 0 6px} h3 span{color:#c9a15a;font-weight:500;margin-left:8px}
p{margin:0 0 4px} .line{color:#f3d9a4} .note{color:#a9a39a}
.row{display:flex;gap:14px;align-items:flex-end;margin-top:10px;flex-wrap:wrap} figure{margin:0} .ref{height:240px} .ours{height:500px}
img{border-radius:6px;display:block} figcaption{color:#8f8a82;font-size:13px}
.wait{height:500px;width:281px;border:1px dashed #555;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#8f8a82;text-align:center;padding:10px;box-sizing:border-box}"""

out = [f'<!doctype html><html><head><meta charset="utf-8"><title>Reel 13, Scenes 4 to 6: reference vs ours</title><style>{css}</style></head><body>',
       '<h1>Reel 13 Poora: Scenes 4, 5, 6, the reference copied shot by shot</h1>',
       '<p class="sub">Left: reference frames. Right: our drawn frames (Studio id under each). Lines as you approved them '
       '(S456-DECISIONS.md). Perfect parathas: golden with brown spots, no butter.</p>']
for title, sub, shots in scenes:
    out.append(f'<h2 class="scene">{title}</h2><p class="sub">{html.escape(sub)}</p>')
    for n, t, what, line, refs, ours in shots:
        figs = "".join(f'<figure><img class="ref" src="ref/copy/{r}.png"><figcaption>reference {r[1:]} s</figcaption></figure>'
                       for r in refs if os.path.exists(os.path.join(D, f"ref/copy/{r}.png")))
        for o in ours:
            p = f"board/frames/{o}.png"
            figs += (f'<figure><img class="ours" src="{p}"><figcaption>{o}</figcaption></figure>' if os.path.exists(os.path.join(D, p))
                     else f'<figure><div class="wait">{o}: not drawn yet</div><figcaption>{o}</figcaption></figure>')
        out.append(f'<section><h3>{n} <span>{t}</span></h3><p>{html.escape(what)}</p><p class="line">{html.escape(line)}</p>'
                   f'<div class="row">{figs}</div></section>')
out.append("</body></html>")
open(os.path.join(D, "scenes456.html"), "w").write("".join(out))
print("ok")
