import json,urllib.request
from pathlib import Path
for l in (Path(__file__).resolve().parents[5]/".env").read_text().splitlines():
    if l.startswith("ELEVENLABS_API_KEY"): k=l.split("=",1)[1].strip().strip("'\"")
d=json.load(urllib.request.urlopen(urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription",headers={"xi-api-key":k})))
print({a:d.get(a) for a in("tier","status","character_count","character_limit")})
