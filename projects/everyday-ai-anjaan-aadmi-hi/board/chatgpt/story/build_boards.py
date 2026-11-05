# Build boards.html: one section per version, panels large, in order, each with its id.
import glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
css = ("body{font:18px system-ui;margin:20px;background:#222;color:#eee}"
       "h2{margin:40px 0 12px}"
       ".r{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(420px,100%),1fr));gap:24px}"
       "figure{margin:0}img{width:100%;display:block}figcaption{padding:0 0 8px;font-weight:600}")
out = ["<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>",
       "<title>Reel nine boards</title>", f"<style>{css}</style>",
       "<h1>Reel nine: three ChatGPT boards, no direction given</h1>"]
for b in "ABC":
    cells = sorted(glob.glob(f"cells/{b}-*.png"))
    out.append(f"<section><h2>Version {b}, {len(cells)} panels</h2><div class=r>")
    for c in cells:
        pid = os.path.basename(c)[:-4]
        out.append(f"<figure><figcaption>{pid}</figcaption><img src={c} alt={pid}></figure>")
    out.append("</div></section>")
open("boards.html", "w").write("\n".join(out) + "\n")
print(open("boards.html").read().count("<figure>"))
