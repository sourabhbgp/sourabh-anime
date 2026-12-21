"""Scenes 3 to 5 takes, a voice per line (key of cast.json), eleven_v4, hi. Run from sound/s3:
python3 take.py <scene s3|s4|s5> <name> <stability> "BETA|text" ["PAPA|text" ...]
Writes ../<scene>/takes/<name>.mp3 and a row in ../<scene>/takes/log.jsonl. Refuses to overwrite. Voices only."""
import json, os, sys, urllib.request, urllib.error
from pathlib import Path
here = Path(__file__).resolve().parent; root = here.parents[3]
for l in (root / ".env").read_text().splitlines():
    if "=" in l and not l.startswith("#"):
        k, v = l.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip("'\""))
cast = json.loads((root / "brand/voice/cast.json").read_text())
sc, name, stab, L = sys.argv[1], sys.argv[2], float(sys.argv[3]), [a.split("|", 1) for a in sys.argv[4:]]
T = here.parent / sc / "takes"; out = T / f"{name}.mp3"
if out.exists(): sys.exit(f"{out} exists")
body = {"model_id": "eleven_v4", "language_code": "hi", "settings": {"stability": stab}, "inputs": [{"text": t, "voice_id": cast[w]["voice_id"]} for w, t in L]}
req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-dialogue?output_format=mp3_44100_128", method="POST", data=json.dumps(body).encode(),
    headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req) as r: out.write_bytes(r.read()); cost = r.headers.get("character-cost")
except urllib.error.HTTPError as e: sys.exit(f"FAIL {name} {e.code} {e.read()[:300]}")
with open(T / "log.jsonl", "a") as f: f.write(json.dumps({"take": name, "stability": stab, "lines": ["|".join(a) for a in L], "sent": sum(len(t) for _, t in L), "cost": cost}) + "\n")
print(sc, name, "cost", cost)
