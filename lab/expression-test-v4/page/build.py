# Live page for "Ten minute" v4: every step's images, newest step first. Usage: python3 build.py
import base64, io, json, os, time, html
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); V4 = os.path.dirname(H)
def uri(p, w=520):
    im = Image.open(p).convert("RGB"); im.thumbnail((w, w * 2)); b = io.BytesIO(); im.save(b, "JPEG", quality=80)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
steps = json.load(open(os.path.join(H, "steps.json")))
secs = []
for s in reversed(steps):
    figs = []
    for f in s["images"]:
        p = os.path.join(V4, f["path"])
        body = f'<img src="{uri(p)}" alt="">' if os.path.exists(p) else '<div class="wait">drawing</div>'
        figs.append(f'<figure>{body}<figcaption>{html.escape(f["cap"])}</figcaption></figure>')
    vid = ""
    if s.get("video") and os.path.exists(os.path.join(V4, s["video"])):
        vid = f'<p class="note">Video: <code>{html.escape("lab/expression-test-v4/" + s["video"])}</code> (opened on your Mac)</p>'
    secs.append(f'<section><h2>{html.escape(s["title"])}</h2><p>{html.escape(s["note"])}</p>{vid}<div class="row">{"".join(figs)}</div></section>')
page = f"""<title>Ten Minute v4</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>
:root {{ --bg:#f3f4f6; --card:#fff; --fg:#1a1d24; --mut:#5d6472; --rule:#d9dce2; }}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{ --bg:#121418; --card:#1b1e24; --fg:#e8eaef; --mut:#9aa2b1; --rule:#2c3039; color-scheme:dark; }} }}
:root[data-theme="dark"] {{ --bg:#121418; --card:#1b1e24; --fg:#e8eaef; --mut:#9aa2b1; --rule:#2c3039; color-scheme:dark; }}
body {{ background:var(--bg); color:var(--fg); font:16px/1.5 system-ui,-apple-system,sans-serif; margin:0; padding-block:28px 60px;
  padding-left:max(16px,env(safe-area-inset-left,0px)); padding-right:max(16px,env(safe-area-inset-right,0px)); }}
main {{ max-width:1200px; margin:0 auto; }} h1 {{ margin:0; font-size:28px; }} .sub,.note,section>p {{ color:var(--mut); max-width:75ch; }}
section {{ margin-top:28px; }} h2 {{ font-size:20px; margin:0 0 4px; }}
.row {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(200px,1fr)); gap:12px; }}
figure {{ margin:0; background:var(--card); border:1px solid var(--rule); border-radius:6px; padding:6px; min-width:0; }}
img {{ width:100%; display:block; border-radius:4px; }} figcaption {{ font-size:13px; color:var(--mut); margin-top:4px; }}
.wait {{ aspect-ratio:9/16; display:grid; place-items:center; color:var(--mut); background:var(--bg); }} code {{ font-size:13px; }}
</style>
<main><h1>Ten minute v4</h1><p class="sub">The lead's phone call remade with FLUX.2 klein and our new LoRA (klein-v1), with moving hands, hair and background. Every image is drawn on your Mac. Newest step at the top. Updated {time.strftime('%H:%M')}.</p>
{''.join(secs)}</main>"""
open(os.path.join(H, "ten-minute-v4.html"), "w").write(page)
