"""Print the ElevenLabs character balance (limit, used, left)."""
import json, os, urllib.request
from pathlib import Path
root = Path(__file__).resolve().parents[5]
for l in (root / ".env").read_text().splitlines():
    if "=" in l and not l.startswith("#"):
        k, v = l.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip("'\""))
r = urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription", headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]})
d = json.load(urllib.request.urlopen(r))
print(json.dumps({"limit": d["character_limit"], "used": d["character_count"], "left": d["character_limit"] - d["character_count"]}))
