#!/usr/bin/env python3
"""Live page for the film 02 copy: python3 live.py -> http://localhost:8765/ (repo root served; /status.json scans on request)."""
import json, os, http.server, socketserver
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
COPY = "projects/film-02-mummy-birthday/copy"
def status():
    jobs = []
    seen=set()
    for f in ("jobs-thumb.json", "jobs-endcard.json", "jobs-phone.json", "jobs-m2.json", "jobs-m1.json", "jobs-w1.json", "jobs-w2.json"):
        p = os.path.join(ROOT, COPY, "new", f)
        if os.path.exists(p):
            for j in json.load(open(p))["jobs"]:
                if j["id"] in seen: continue
                seen.add(j["id"])
                out = os.path.join(ROOT, j["out"])
                old = next(("/" + COPY + "/video/assets/img/" + d + "/" + j["id"] + ".png" for d in ("v9c", "v8") if os.path.exists(os.path.join(ROOT, COPY, "video/assets/img", d, j["id"] + ".png"))), None)
                if j["id"].startswith("thumb-"): old = "/" + j["refs"][0]
                if old is None and os.path.exists(os.path.join(ROOT, COPY, "orig/frames", j["id"] + ".png")): old = "/" + COPY + "/orig/frames/" + j["id"] + ".png"
                if old is None: old = "/" + ([r for r in j["refs"] if "/copy/video/" in r] or j["refs"])[-1]
                jobs.append({"id": j["id"], "old": old, "new": "/" + j["out"],
                             "done": os.path.exists(out), "his_t": (os.path.getmtime(os.path.join(ROOT, COPY, "new", "sourabh", j["id"] + ".txt")) if os.path.exists(os.path.join(ROOT, COPY, "new", "sourabh", j["id"] + ".txt")) else 0), "his": (open(os.path.join(ROOT, COPY, "new", "sourabh", j["id"] + ".txt")).read().strip() if os.path.exists(os.path.join(ROOT, COPY, "new", "sourabh", j["id"] + ".txt")) else ""), "note_t": (os.path.getmtime(os.path.join(ROOT, COPY, "new", "check", j["id"] + ".txt")) if os.path.exists(os.path.join(ROOT, COPY, "new", "check", j["id"] + ".txt")) else 0), "note": (open(os.path.join(ROOT, COPY, "new", "check", j["id"] + ".txt")).read().strip() if os.path.exists(os.path.join(ROOT, COPY, "new", "check", j["id"] + ".txt")) else ""), "t": os.path.getmtime(out) if os.path.exists(out) else 0})
    renders = []
    rd = os.path.join(ROOT, COPY, "render")
    if os.path.isdir(rd):
        for n in sorted(os.listdir(rd)):
            if n.endswith((".mp4", ".png")):
                renders.append({"name": n, "src": f"/{COPY}/render/{n}", "t": os.path.getmtime(os.path.join(rd, n))})
    st = os.path.join(ROOT, COPY, "live", "STATUS.txt")
    return {"status": open(st).read().strip() if os.path.exists(st) else "", "jobs": jobs, "renders": renders}
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
    def do_POST(s):
        if s.path.startswith("/verdict"):
            n = int(s.headers.get("Content-Length", 0)); d = json.loads(s.rfile.read(n) or b"{}")
            i = "".join(c for c in d.get("id", "") if c.isalnum() or c in "-_")
            if i:
                import time
                with open(os.path.join(ROOT, COPY, "new", "sourabh", i + ".txt"), "w") as f:
                    f.write((d.get("verdict", "") + (": " + d["note"] if d.get("note") else "")).strip() + "\n" + time.strftime("%H:%M:%S") + "\n")
            s.send_response(200); s.end_headers(); s.wfile.write(b"ok"); return
        s.send_response(404); s.end_headers()
    def do_GET(s):
        if s.path.startswith("/status.json"):
            b = json.dumps(status()).encode()
            s.send_response(200); s.send_header("Content-Type", "application/json"); s.send_header("Cache-Control", "no-store")
            s.end_headers(); s.wfile.write(b); return
        if s.path in ("/", "/index.html"): s.path = f"/{COPY}/live/index.html"
        return super().do_GET()
socketserver.TCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(("127.0.0.1", 8765), H) as srv: srv.serve_forever()
