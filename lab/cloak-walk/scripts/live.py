# Live page helper. Usage:
#   python3 live.py status "text"                 set the STATUS line
#   python3 live.py add <relative path> "note"    add a strip/render (newest first)
import json, sys, pathlib, html, time
HERE = pathlib.Path(__file__).resolve().parents[1]
DB, PAGE = HERE / "render/live.json", HERE / "live.html"
d = json.loads(DB.read_text()) if DB.exists() else {"status": "", "items": []}
if sys.argv[1] == "status": d["status"] = sys.argv[2]
elif sys.argv[1] == "add": d["items"].insert(0, {"path": sys.argv[2], "note": sys.argv[3], "t": time.strftime("%H:%M")})
DB.write_text(json.dumps(d, indent=1))
def media(p):
    if p.endswith(".mp4"): return f'<video src="{p}" controls loop muted autoplay playsinline></video>'
    return f'<a href="{p}"><img src="{p}"></a>'
items = "\n".join(f'<div class="it"><div class="n"><b>{html.escape(i["t"])}</b> {html.escape(i["note"])} <code>{html.escape(i["path"])}</code></div>{media(i["path"])}</div>' for i in d["items"])
PAGE.write_text(f"""<!doctype html><html><head><meta charset="utf-8"><meta http-equiv="refresh" content="5">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Cloak walk lab</title>
<style>body{{background:#111;color:#eee;font:15px system-ui;margin:16px}} .s{{background:#2b2410;border:1px solid #a80;padding:10px;font-size:17px;margin-bottom:16px}}
.it{{margin:0 0 28px}} .n{{margin:6px 0}} img,video{{max-width:100%;max-height:85vh;border:1px solid #333}} code{{color:#999}}</style></head><body>
<div class="s"><b>STATUS:</b> {html.escape(d["status"])} <span style="color:#999">({time.strftime("%H:%M:%S")})</span></div>
{items or "<p>No renders yet.</p>"}
</body></html>""")
