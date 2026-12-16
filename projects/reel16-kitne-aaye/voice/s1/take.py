"""Scene 1 takes (ElevenLabs Text to Dialogue, eleven_v4, hi). Run from anywhere:
  python3 take.py <name> <voice_id> <stability> "<line>" ["<line>" ...]   -> takes/<name>.mp3, one row in takes/log.jsonl
Words are the approved ones; only [tags] are ours. Refuses to overwrite a take."""
import json, os, sys, urllib.request
from pathlib import Path
here = Path(__file__).resolve().parent; root = here.parents[3]
for l in (root / ".env").read_text().splitlines():
    if "=" in l and not l.startswith("#"):
        k, v = l.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip("'\""))
name, vid, stab, lines = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4:]
out = here / "takes" / f"{name}.mp3"
if out.exists(): sys.exit(f"{out} exists")
body = {"model_id": "eleven_v4", "language_code": "hi", "settings": {"stability": stab},
        "inputs": [{"text": t, "voice_id": vid} for t in lines]}
req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-dialogue?output_format=mp3_44100_128", method="POST",
    data=json.dumps(body).encode(), headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req) as r:
        out.write_bytes(r.read()); cost = r.headers.get("character-cost")
except urllib.error.HTTPError as e:
    sys.exit(f"FAIL {name} {e.code} {e.read()[:300]}")
row = {"take": name, "voice_id": vid, "stability": stab, "lines": lines, "sent": sum(map(len, lines)), "cost": cost}
with open(here / "takes" / "log.jsonl", "a") as f: f.write(json.dumps(row) + "\n")
print(name, "sent", row["sent"], "cost", cost)
