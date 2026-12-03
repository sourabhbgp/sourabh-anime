"""Builds projects/reel13-story-copy/scene3.html (reference vs ours, per shot) and the pair sheets art/s3/pairs/<cut>.jpg.
Run from anywhere (pair sheets need PIL)."""
import html, os
D = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
shots = [
 ("S3-01", "0:54.4-0:58.6", "Dark kitchen, one bulb: Maa at the stove, flame high, hand on the knob, eyes not on the pan; the door opens and the boy stands in the doorway.", "(no words) stove hiss, rain", ["c55.0", "c57.5"], ["S3-01a", "S3-01b"]),
 ("S3-02", "0:58.6-1:03.0", "Over his shoulder: she turns, smiles, holds out the tiffin tied in the red checked gamchha.", 'MAA: "Le beta, tera tiffin." (ref: "Here\'s your lunch, son.")', ["c59.0", "c62.0"], ["S3-02a"]),
 ("S3-03", "1:03.0-1:13.1", "Close on Maa: cloudy milky eyes, she talks; then eyes down, ashamed.", 'MAA: "Maaf karna beta... kal bhi jal gaya tha na? ... Meri aankhein... ab theek se dikhta nahi." (ref: "I\'m sorry. It burned again yesterday, didn\'t it? My eyes... I can\'t see properly anymore.")', ["c64.0", "c70.0"], ["S3-03a", "S3-03b"]),
 ("S3-04", "1:13.1-1:22.1", "Close on the boy looking up at her; he swallows, then smiles for her (she cannot see it).", 'BOY: "Koi baat nahi, Mummy. Achha tha. Sach mein." (ref: "It\'s okay, Mom. It was good. Really.")', ["c74.0", "c80.0"], ["S3-04a", "S3-04b"]),
 ("S3-05", "1:22.1-1:26.1", "He takes the tiffin with both hands.", 'BOY: "Thank you, Mummy." (ref: "Thank you, Mom.")', ["c83.0", "c84.0"], ["S3-05a"]),
 ("S3-06", "1:26.1-1:31.8", "She reaches out, finds his cheek by touch, holds it.", 'MAA: "Thank you, beta." (ref: "Thank you, son.")', ["c88.0", "c89.0"], ["S3-06a"]),
 ("S3-07", "1:31.8-1:36.0", "From the dark doorway: she stands alone at the stove, looking toward him.", "(no words) door, rain, stove hiss", ["c93.0", "c94.0"], ["S3-07a"]),
]

def pairs():
    from PIL import Image
    out = os.path.join(D, "art/s3/pairs"); os.makedirs(out, exist_ok=True)
    for n, _, _, _, refs, ours in shots:
        R = [Image.open(os.path.join(D, f"ref/copy/{r}.png")).convert("RGB") for r in refs]
        O = [Image.open(os.path.join(D, f"board/frames/{o}.png")).convert("RGB") for o in ours]
        H = 1000; rw = 720; rh = round(rw * R[0].height / R[0].width)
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
out = [f'<!doctype html><html><head><meta charset="utf-8"><title>Reel 13, Scene 3: reference vs ours</title><style>{css}</style></head><body>',
       '<h1>Reel 13, Scene 3: the reference copied shot by shot</h1>',
       '<p class="sub">Home, the cloudy eyes. 41.6 s. Left: reference frames. Right: ours (Studio id under each), waiting for your OK.</p>']
for n, t, what, line, refs, ours in shots:
    figs = "".join(f'<figure><img class="ref" src="ref/copy/{r}.png"><figcaption>reference</figcaption></figure>' for r in refs)
    for o in ours:
        p = f"board/frames/{o}.png"
        figs += (f'<figure><img class="ours" src="{p}"><figcaption>{o}</figcaption></figure>' if os.path.exists(os.path.join(D, p))
                 else f'<figure><div class="wait">{o}: not drawn yet</div><figcaption>{o}</figcaption></figure>')
    out.append(f'<section><h2>{n} <span>{t}</span></h2><p>{html.escape(what)}</p><p class="line">{html.escape(line)}</p><div class="row">{figs}</div></section>')
out.append("</body></html>")
open(os.path.join(D, "scene3.html"), "w").write("".join(out))
def contact():
    """art/s3/contact.jpg: every frame in order, 384 px tall, id above each."""
    from PIL import Image, ImageDraw
    ids = [o for *_, ours in shots for o in ours]
    h, gap, top = 384, 5, 24; w = round(h * 941 / 1672)
    sheet = Image.new("RGB", (len(ids) * (w + gap) - gap, h + top), (21, 21, 21)); d = ImageDraw.Draw(sheet)
    for i, o in enumerate(ids):
        sheet.paste(Image.open(os.path.join(D, f"board/frames/{o}.png")).convert("RGB").resize((w, h)), (i * (w + gap), top))
        d.text((i * (w + gap) + 4, 6), o, fill=(220, 215, 205))
    sheet.save(os.path.join(D, "art/s3/contact.jpg"), quality=88)

pairs()
contact()
print("ok")
