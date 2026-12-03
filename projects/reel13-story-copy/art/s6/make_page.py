"""Builds projects/reel13-story-copy/scene6.html (reference vs ours, per shot), the pair sheets art/s6/pairs/<cut>.jpg and
art/s6/contact.jpg. Run with a Python that has PIL (e.g. .venv-parler/bin/python), from anywhere."""
import html, os
D = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CARD = ("Nazar chali gayi.", "Par tum tak ka raasta nahi bhooli.")
shots = [
 ("S6-01", "2:06.5-2:18.6", "Close over the bully's shoulder, gold sun: he eats the golden parathas by hand, eyes down at the food. "
  "01a dry, chewing (to 2:09); 01b rims red, eyes filling as he speaks (2:09-2:13 and again 2:14-2:16.5); 01c eyes squeezed shut "
  "(2:13-2:14); 01d one tear runs from his brown eye down the cheek (2:16.5 on). The tear stages are in-place edits of 01a: only "
  "the eyes, brows and the flush under them change (mouth and lip sync come in the motion step).",
  'BOY: "Ab jala hua nahi lagta..." / "Thank you, Mummy." / "Aapko dikhta bhi nahi... phir bhi aap itni koshish karti ho." '
  '(ref: "It doesn\'t taste burnt anymore. Thank you, Mom. You\'re still doing your best, even though you can\'t see anymore.")',
  ["c127.5", "c130.0", "c133.0", "c137.5"], ["S6-01a", "S6-01b", "S6-01c", "S6-01d"]),
 ("S6-02", "2:18.6-2:24.5", "Two-shot in gold, the Scene 1 desk setup: the boy calm with a small smile, hands on his closed dabba, "
  "eyes still a little red and wet; the bully sulking, eyes down, his three tiers open. Then the camera pulls straight back to "
  "the deep wide (02b); the card text fades in over it at 2:19.9 and the picture fades to black at 2:23.3-2:24.5.",
  "(no words) music dips, returns with a soft hum", ["c139.5", "c142.5"], ["S6-02a", "S6-02b"]),
 ("S6-03", "2:24.5-end", "Black end card, typeset later (not drawn). Held about 3 s, not the reference's 6.7 s (your call).",
  "(card) " + " / ".join(CARD), ["c147.0"], []),
]

def pairs():
    from PIL import Image
    out = os.path.join(D, "art/s6/pairs"); os.makedirs(out, exist_ok=True)
    for n, _, _, _, refs, ours in shots:
        if not ours: continue
        R = [Image.open(os.path.join(D, f"ref/copy/{r}.png")).convert("RGB") for r in refs]
        O = [Image.open(os.path.join(D, f"board/frames/{o}.png")).convert("RGB") for o in ours]
        H = 1000; rw = 720; rh = round(rw * R[0].height / R[0].width)
        rows = max(1, (H + 10) // (rh + 10)); cols = -(-len(R) // rows)
        O = [o.resize((round(H * o.width / o.height), H)) for o in O]
        left = cols * (rw + 10) + 10
        sheet = Image.new("RGB", (left + sum(o.width + 10 for o in O), H), (21, 21, 21))
        for i, r in enumerate(R): sheet.paste(r.resize((rw, rh)), ((i // rows) * (rw + 10), (i % rows) * (rh + 10)))
        x = left
        for o in O: sheet.paste(o, (x, 0)); x += o.width + 10
        sheet.save(os.path.join(out, f"{n}.jpg"), quality=88)

def contact():
    """art/s6/contact.jpg: every frame in order, 384 px tall, id above each."""
    from PIL import Image, ImageDraw
    ids = [o for *_, ours in shots for o in ours]
    h, gap, top = 384, 5, 24; w = round(h * 941 / 1672)
    sheet = Image.new("RGB", (len(ids) * (w + gap) - gap, h + top), (21, 21, 21)); d = ImageDraw.Draw(sheet)
    for i, o in enumerate(ids):
        sheet.paste(Image.open(os.path.join(D, f"board/frames/{o}.png")).convert("RGB").resize((w, h)), (i * (w + gap), top))
        d.text((i * (w + gap) + 4, 6), o, fill=(220, 215, 205))
    sheet.save(os.path.join(D, "art/s6/contact.jpg"), quality=88)

css = """body{background:#151515;color:#e8e4dc;font:16px/1.5 -apple-system,system-ui,sans-serif;margin:0;padding:28px 40px}
h1{font-size:24px;margin:0 0 6px} .sub{color:#a9a39a;margin:0 0 20px} section{border-top:1px solid #333;padding:18px 0}
h2{font-size:20px;margin:0 0 6px} h2 span{color:#c9a15a;font-weight:500;margin-left:8px} p{margin:0 0 4px} .line{color:#f3d9a4}
.row{display:flex;gap:14px;align-items:flex-end;margin-top:10px;flex-wrap:wrap} figure{margin:0} .ref{height:260px} .ours{height:520px} img{border-radius:6px;display:block}
figcaption{color:#8f8a82;font-size:13px}
.card{height:520px;width:292px;background:#000;border-radius:6px;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding:150px 18px 0;box-sizing:border-box;color:#fff;font:italic 25px/1.35 Georgia,serif;text-align:center}"""
out = [f'<!doctype html><html><head><meta charset="utf-8"><title>Reel 13, Scene 6: reference vs ours</title><style>{css}</style></head><body>',
       '<h1>Reel 13, Scene 6: the reference copied shot by shot</h1>',
       '<p class="sub">Day three, gold sun: the perfect tiffin, the tears, the end card. Left: reference frames. Right: ours (Studio id under each), waiting for your OK.</p>']
for n, t, what, line, refs, ours in shots:
    figs = "".join(f'<figure><img class="ref" src="ref/copy/{r}.png"><figcaption>reference</figcaption></figure>' for r in refs)
    for o in ours:
        p = f"board/frames/{o}.png"
        figs += (f'<figure><img class="ours" src="{p}"><figcaption>{o}</figcaption></figure>' if os.path.exists(os.path.join(D, p))
                 else f'<figure><figcaption>{o}: not drawn yet</figcaption></figure>')
    if not ours:
        figs += ('<figure><div class="card">' + "<br>".join(html.escape(c) for c in CARD)
                 + '</div><figcaption>S6-03 card (layout sketch only; typeset in the motion step)</figcaption></figure>')
    out.append(f'<section><h2>{n} <span>{t}</span></h2><p>{html.escape(what)}</p><p class="line">{html.escape(line)}</p><div class="row">{figs}</div></section>')
out.append("</body></html>")
open(os.path.join(D, "scene6.html"), "w").write("".join(out))
pairs()
contact()
print("ok")
