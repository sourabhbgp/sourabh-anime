"""His non-verbal sounds (breaths, held-in crying) in his own voice (BETA, Chinku), Text to Dialogue, one voice.
These are the character's voice, not sound effects. Usage: python3 breath_take.py <name> <text>"""
import json, os, sys, urllib.request
from pathlib import Path
root = Path(__file__).resolve().parents[5]
for line in (root / ".env").read_text().splitlines():
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip("'\""))
cast = json.loads((root / "brand/voice/cast.json").read_text())
name, text = sys.argv[1], sys.argv[2]
body = {"model_id": cast["_settings"]["model"], "language_code": "hi",
        "inputs": [{"text": text, "voice_id": cast[os.environ.get("WHO","BETA")]["voice_id"]}], "settings": {"stability": 0.0}}
req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-dialogue?output_format=mp3_44100_128", method="POST",
    data=json.dumps(body).encode(), headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req) as r: (Path(__file__).parent / f"{name}.mp3").write_bytes(r.read())
except urllib.error.HTTPError as e: sys.exit(e.read().decode()[:400])
print("ok", name)
