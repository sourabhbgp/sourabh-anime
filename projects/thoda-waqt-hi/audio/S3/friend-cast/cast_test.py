"""Friend casting (Scene 3): each candidate says the real line (Text to Dialogue, cast settings, stability 0.0).
Usage: python3 cast_test.py A|B <out_dir> name=voice_id ..."""
import json, os, sys, urllib.request
from pathlib import Path
root = Path(__file__).resolve().parents[5]
for line in (root / ".env").read_text().splitlines():
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip("'\""))
cast = json.loads((root / "brand/voice/cast.json").read_text())
LINES = {"A": ["[warmly, easy, not pushing] तू आया कर, बात करने का मन नहीं है तो मत कर।"],
         "B": ["[laughing, animated] अरे सुन ना, फिर वो बंदा सीधा अंदर घुस गया, और बोला भैया दो चाय! [laughs]"]}
who, out = sys.argv[1], Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
for arg in sys.argv[3:]:
    name, vid = arg.split("=")
    body = {"model_id": cast["_settings"]["model"], "language_code": "hi",
            "inputs": [{"text": t, "voice_id": vid} for t in LINES[who]], "settings": {"stability": 0.0}}
    req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-dialogue?output_format=mp3_44100_128", method="POST",
        data=json.dumps(body).encode(), headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r: (out / f"{name}.mp3").write_bytes(r.read()); print("ok", name)
    except urllib.error.HTTPError as e: print("FAIL", name, e.code, e.read()[:300])
