"""Builds projects/reel13-story-copy/scene4.html (reference vs ours, per shot) and the pair sheets art/s4/pairs/<cut>.jpg.
Run from anywhere (pair sheets need PIL)."""
import html, os
D = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
shots = [
 ("S4-01", "1:36.0-1:44.2", "Soft white dissolve into the same classroom, day three, warm gold sun. Two-shot: his hands rest on the closed tiffin, the bully leans in smirking and talks; the boy hesitates, fingers on the lid edge, eyes down; then he starts to lift it.", 'BULLY: "Chal, dekhte hain aaj ka..." (trails off, smirk) (ref: "Let\'s see today\'s...")', ["c97.5", "c101.0", "c103.5"], ["S4-01a", "S4-01b", "S4-01c"]),
 ("S4-02", "1:44.2-1:46.3", "The same close lid lift a third time, gold sun bars on the desk: lid up, golden parathas and aloo, not burnt.", "(no words) lid scrape in the quiet, music returns", ["c104.6", "c105.8"], ["S4-02a", "S4-02b"]),
 ("S4-03", "1:46.3-1:51.4", "Two-shot, tiffin open: the boy picks a piece, head down; the bully leans in, his smirk drops; he sits back and looks away, sulking.", "(no words)", ["c107.0", "c110.0"], ["S4-03a", "S4-03b"]),
 ("S4-04", "1:51.4-1:57.4", "Close over the bully's blurred shoulder: he eats a bite of paratha and aloo by hand, eyes down; tastes it, puzzled, a very small smile.", 'BOY: "Lagta hai aaj Mummy ne kuch alag tarah se banaya hai." (ref: "I think Mom cooked it differently this time.")', ["c112.0", "c115.0"], ["S4-04a", "S4-04b"]),
]

def pairs():
    from PIL import Image
    out = os.path.join(D, "art/s4/pairs"); os.makedirs(out, exist_ok=True)
    for n, _, _, _, refs, ours in shots:
        R = [Image.open(os.path.join(D, f"ref/copy/{r}.png")).convert("RGB") for r in refs]
        O = [Image.open(os.path.join(D, f"board/frames/{o}.png")).convert("RGB") for o in ours]
        rw = 720; rh = round(rw * R[0].height / R[0].width); H = max(1000, len(R) * (rh + 10) - 10)
        O = [o.resize((round(H * o.width / o.height), H)) for o in O]
        sheet = Image.new("RGB", (rw + 20 + sum(o.width + 10 for o in O), H), (21, 21, 21))
        for i, r in enumerate(R): sheet.paste(r.resize((rw, rh)), (0, i * (rh + 10)))
        x = rw + 20
        for o in O: sheet.paste(o, (x, 0)); x += o.width + 10
        sheet.save(os.path.join(out, f"{n}.jpg"), quality=88)

css = """body{background:#151515;color:#e8e4dc;font:16px/1.5 -apple-system,system-ui,sans-serif;margin:0;padding:28px 40px}
h1{font-size:24px;margin:0 0 6px} .sub{color:#a9a39a;margin:0 0 20px} section{border-top:1px solid #333;padding:18px 0}
h2{font-size:20px;margin:0 0 6px} h2 span{color:#c9a15a;font-weight:500;margin-left:8px} p{margin:0 0 4px} .line{color:#f3d9a4}
.row{display:flex;gap:14px;align-items:flex-end;margin-top:10px;flex-wrap:wrap} figure{margin:0} .ref{height:260px} .ours{height:520px} img{border-radius:6px;display:block}
figcaption{color:#8f8a82;font-size:13px} .wait{height:520px;width:292px;border:1px dashed #555;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#8f8a82;text-align:center;padding:10px;box-sizing:border-box}"""
out = [f'<!doctype html><html><head><meta charset="utf-8"><title>Reel 13, Scene 4: reference vs ours</title><style>{css}</style></head><body>',
       '<h1>Reel 13, Scene 4: the reference copied shot by shot</h1>',
       '<p class="sub">Day three, the perfect tiffin. 21.4 s (ref 1:36.0 to 1:57.4). Left: reference frames. Right: ours (Studio id under each), waiting for your OK.</p>']
for n, t, what, line, refs, ours in shots:
    figs = "".join(f'<figure><img class="ref" src="ref/copy/{r}.png"><figcaption>reference</figcaption></figure>' for r in refs)
    for o in ours:
        p = f"board/frames/{o}.png"
        figs += (f'<figure><img class="ours" src="{p}"><figcaption>{o}</figcaption></figure>' if os.path.exists(os.path.join(D, p))
                 else f'<figure><div class="wait">{o}: not drawn yet</div><figcaption>{o}</figcaption></figure>')
    out.append(f'<section><h2>{n} <span>{t}</span></h2><p>{html.escape(what)}</p><p class="line">{html.escape(line)}</p><div class="row">{figs}</div></section>')
out.append("</body></html>")
open(os.path.join(D, "scene4.html"), "w").write("".join(out))
def contact():
    """art/s4/contact.jpg: every frame in order, 384 px tall, id above each."""
    from PIL import Image, ImageDraw
    ids = [o for *_, ours in shots for o in ours]
    h, gap, top = 384, 5, 24; w = round(h * 941 / 1672)
    sheet = Image.new("RGB", (len(ids) * (w + gap) - gap, h + top), (21, 21, 21)); d = ImageDraw.Draw(sheet)
    for i, o in enumerate(ids):
        sheet.paste(Image.open(os.path.join(D, f"board/frames/{o}.png")).convert("RGB").resize((w, h)), (i * (w + gap), top))
        d.text((i * (w + gap) + 4, 6), o, fill=(220, 215, 205))
    sheet.save(os.path.join(D, "art/s4/contact.jpg"), quality=88)

pairs()
contact()
print("ok")
