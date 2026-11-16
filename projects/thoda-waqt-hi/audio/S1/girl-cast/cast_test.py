"""Girl voice casting: her real Scene 1 lines in each candidate voice (Text to Dialogue, cast settings).
Usage: python3 cast_test.py <out_dir> name=voice_id ..."""
import json, os, sys, urllib.request
from pathlib import Path
root = Path(__file__).resolve().parents[5]
for line in (root / ".env").read_text().splitlines():
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip("'\""))
cast = json.loads((root / "brand/voice/cast.json").read_text())
LINES = ["[coldly] मुझे अब तुम्हारे साथ नहीं रहना।", "[flatly] भूल जाओ मुझे।",
         "[irritated] कहा था तो?", "[coldly] अब मन बदल गया। [pause]"]
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
for arg in sys.argv[2:]:
    name, vid = arg.split("=")
    body = {"model_id": cast["_settings"]["model"], "language_code": "hi",
            "inputs": [{"text": t, "voice_id": vid} for t in LINES], "settings": {"stability": 0.0}}
    req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-dialogue?output_format=mp3_44100_128", method="POST",
        data=json.dumps(body).encode(), headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r: (out / f"{name}.mp3").write_bytes(r.read()); print("ok", name)
    except urllib.error.HTTPError as e: print("FAIL", name, e.code, e.read()[:300])
