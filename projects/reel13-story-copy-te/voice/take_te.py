#!/usr/bin/env python3
"""One Telugu Text to Dialogue take (copy of reel14-darwaza/voice/scripts/take.py with language te).
Usage: take_te.py voice/scenes/<s>.txt voice/takes/<s>-a    Scene lines: "<id> | SPEAKER | text with inline tags".
"guard" is a throwaway last line (cut off at split). Prints the credit counter."""
import base64, json, os, sys, time, urllib.request, urllib.error
from pathlib import Path
R = Path(__file__).resolve().parents[3]
for l in (R / ".env").read_text().splitlines():
    if "=" in l and not l.startswith("#"):
        k, v = l.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip("'\""))
KEY = os.environ["ELEVENLABS_API_KEY"]; CAP = int(os.environ.get('CAP', 0))
cast = json.loads((R / "brand/voice/cast.json").read_text())
def used(): return json.load(urllib.request.urlopen(urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription", headers={"xi-api-key": KEY})))["character_count"]
scene, stem = sys.argv[1], Path(sys.argv[2])
rows = [[x.strip() for x in l.split("|", 2)] for l in Path(scene).read_text().splitlines() if "|" in l and not l.startswith("#")]
inp = [{"text": t, "voice_id": cast[w]["voice_id"]} for _, w, t in rows]; inp[-1]["text"] += " [pause]"
n = sum(len(i["text"]) for i in inp); u0 = used()
if u0 + n > CAP: sys.exit(f"credit cap: used {u0} + {n} chars > {CAP}")
body = {"model_id": "eleven_v4", "language_code": "te", "inputs": inp, "settings": {"stability": 0.0}}
req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_128", method="POST", data=json.dumps(body).encode(), headers={"xi-api-key": KEY, "Content-Type": "application/json"})
try: d = json.load(urllib.request.urlopen(req))
except urllib.error.HTTPError as e: sys.exit(f"HTTP {e.code}: {e.read().decode()[:400]}")
Path(str(stem) + ".mp3").write_bytes(base64.b64decode(d["audio_base64"]))
Path(str(stem) + ".json").write_text(json.dumps(dict(scene=scene, rows=rows, voice_segments=d.get("voice_segments"), alignment=d.get("alignment")), ensure_ascii=False, indent=1))
print(stem.name, "chars", n, "used before", u0, "| segs", [(rows[s["dialogue_input_index"]][0], round(s["start_time_seconds"], 2), round(s["end_time_seconds"], 2)) for s in d.get("voice_segments") or []])
