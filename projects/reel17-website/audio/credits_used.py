"""ElevenLabs character counter (prints one number)."""
import json,urllib.request
from pathlib import Path
k=next(l.split("=",1)[1].strip().strip("'\"") for l in (Path(__file__).parents[3]/".env").read_text().splitlines() if l.startswith("ELEVENLABS_API_KEY"))
d=json.load(urllib.request.urlopen(urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription",headers={"xi-api-key":k})))
print(d["character_count"],"of",d["character_limit"])
