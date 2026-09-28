"""Hindi take on ElevenLabs: the whole script in one request, so the delivery flows line to line.

Usage: python3 scripts/eleven_take.py <script.txt> <out.mp3> [model] [voice-name]
Then: .venv-voice/bin/python scripts/split_take.py projects/<reel> <out.mp3> <script.txt> <beat-id>...
Needs ELEVENLABS_API_KEY in the repo's .env, and the voice added to "My Voices" on elevenlabs.io.
Models: eleven_v3 (reads [audio tags] for emotion) or eleven_multilingual_v2 (no tags).
Free plan: non-commercial, credit "elevenlabs.io" when posting.
"""
import json, os, re, sys, urllib.request
from pathlib import Path

root = Path(__file__).resolve().parent.parent
for line in (root / ".env").read_text().splitlines():
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip("'\""))
KEY = os.environ["ELEVENLABS_API_KEY"]

script = Path(sys.argv[1])
out = Path(sys.argv[2])
model = sys.argv[3] if len(sys.argv) > 3 else "eleven_v3"
voice_name = sys.argv[4] if len(sys.argv) > 4 else "Chinku"

# Script mood -> v3 audio tag (English tags, v3 reads them in any language).
TAG = {
    "frustrated": "frustrated", "exasperated": "exasperated", "careless": "casually",
    "deadpan": "deadpan", "playful": "mischievously", "casual": "casually",
    "suspicious": "laughs", "excited": "excited", "confident": "confidently",
    "teasing": "teasing", "warm": "warmly", "friendly": "cheerfully", "happy": "happy",
    "amused": "amused", "relieved": "relieved",
}


def api(path, body=None):
    req = urllib.request.Request("https://api.elevenlabs.io" + path, method="POST" if body else "GET",
                                 data=json.dumps(body).encode() if body else None,
                                 headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r:
        return r.read()


voices = json.loads(api("/v2/voices?page_size=100&search=" + voice_name))["voices"]
if not voices:
    sys.exit(f"'{voice_name}' is not in My Voices: press + on it in the Voice Library first")
voice = voices[0]
print("voice:", voice["name"], voice["voice_id"])

lines = []
for raw in script.read_text().splitlines():
    m = re.match(r"\[(\w+), (\w+)\] (.+)", raw.strip())
    if m:
        mood, _pace, text = m.groups()
        lines.append(f"[{TAG.get(mood, mood)}] {text}" if model == "eleven_v3" else text)
text = "\n".join(lines)
print("characters:", len(text))

settings = {"stability": 0.5} if model == "eleven_v3" else {"stability": 0.4, "similarity_boost": 0.8, "style": 0.35}
audio = api(f"/v1/text-to-speech/{voice['voice_id']}?output_format=mp3_44100_128",
            {"text": text, "model_id": model, "language_code": "hi", "voice_settings": settings})
out.write_bytes(audio)
print("wrote", out)
