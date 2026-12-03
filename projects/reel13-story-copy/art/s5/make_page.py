"""Builds projects/reel13-story-copy/scene5.html (reference vs ours, per shot) and the pair sheets art/s5/pairs/<cut>.jpg.
Run from anywhere (pair sheets need PIL)."""
import html, os
D = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
shots = [
 ("S5-01", "1:57.4-1:59.8", "Flashback before dawn, near black: her left hand on the twin-bell clock, her burnt right forearm turns the red-banded knob; then both hands slide back and the clock stays alone.", "(no words) clock tick, knob click, gas whoosh, under the score", ["c118.3", "c119.5"], ["S5-01a", "S5-01b"]),
 ("S5-02", "1:59.8-2:02.5", "Close, low: her face bent to the tawa, eyes closed, listening; one blue flame behind the tawa rim.", "(no words) gas hiss, soft sizzle, tick", ["c120.3", "c122.2"], ["S5-02a"]),
 ("S5-03", "2:02.5-2:06.5", "The tawa on the flame, the clock beside it: one aloo paratha pale side up; her chimta lifts and turns it; it lands golden with brown spots, not burnt (no butter).", "(no words) sizzle, flip slap", ["c122.8", "c125.6", "c126.1"], ["S5-03a", "S5-03b", "S5-03c"]),
]

def pairs():
    from PIL import Image
    out = os.path.join(D, "art/s5/pairs"); os.makedirs(out, exist_ok=True)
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
out = [f'<!doctype html><html><head><meta charset="utf-8"><title>Reel 13, Scene 5: reference vs ours</title><style>{css}</style></head><body>',
       '<h1>Reel 13, Scene 5: the reference copied shot by shot</h1>',
       '<p class="sub">Flashback: the dark kitchen before dawn, how she cooks blind. 9.1 s, no words. Left: reference frames. Right: ours (Studio id under each), waiting for your OK.</p>']
for n, t, what, line, refs, ours in shots:
    figs = "".join(f'<figure><img class="ref" src="ref/copy/{r}.png"><figcaption>reference</figcaption></figure>' for r in refs)
    for o in ours:
        p = f"board/frames/{o}.png"
        figs += (f'<figure><img class="ours" src="{p}"><figcaption>{o}</figcaption></figure>' if os.path.exists(os.path.join(D, p))
                 else f'<figure><div class="wait">{o}: not drawn yet</div><figcaption>{o}</figcaption></figure>')
    out.append(f'<section><h2>{n} <span>{t}</span></h2><p>{html.escape(what)}</p><p class="line">{html.escape(line)}</p><div class="row">{figs}</div></section>')
out.append("</body></html>")
open(os.path.join(D, "scene5.html"), "w").write("".join(out))
def contact():
    """art/s5/contact.jpg: every frame in order, 384 px tall, id above each."""
    from PIL import Image, ImageDraw
    ids = [o for *_, ours in shots for o in ours]
    h, gap, top = 384, 5, 24; w = round(h * 941 / 1672)
    sheet = Image.new("RGB", (len(ids) * (w + gap) - gap, h + top), (21, 21, 21)); d = ImageDraw.Draw(sheet)
    for i, o in enumerate(ids):
        sheet.paste(Image.open(os.path.join(D, f"board/frames/{o}.png")).convert("RGB").resize((w, h)), (i * (w + gap), top))
        d.text((i * (w + gap) + 4, 6), o, fill=(220, 215, 205))
    sheet.save(os.path.join(D, "art/s5/contact.jpg"), quality=88)

pairs()
contact()
print("ok")
