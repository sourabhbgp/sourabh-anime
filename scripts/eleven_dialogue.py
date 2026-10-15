"""Hindi dialogue take on ElevenLabs: every character in their own voice, one request.

Usage: python3 scripts/eleven_dialogue.py <script.txt> <out.mp3> [cast.json]
Script lines: "[SPEAKER, mood, pace] text" (SPEAKER = a key of brand/voice/cast.json).
The mood becomes the line's leading v3 audio tag; inline tags in the text ([sighs], [gulps],
[laughs], [whispers]) pass through for emotion inside a line (split_take.py drops them).
Uses Text to Dialogue (Eleven v3), so hand-offs between speakers sound like one scene. Voice
Library ids work without adding them to My Voices. Then split with scripts/split_take.py as usual.
"""
import json, os, re, sys, urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
root = Path(__file__).resolve().parent.parent
for line in (root / ".env").read_text().splitlines():
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip("'\""))

script, out = Path(sys.argv[1]), Path(sys.argv[2])
cast = json.loads(Path(sys.argv[3] if len(sys.argv) > 3 else root / "brand/voice/cast.json").read_text())

# script mood -> v3 audio tag
TAG = {
    "frustrated": "frustrated", "exasperated": "exasperated", "careless": "casually",
    "deadpan": "deadpan", "playful": "mischievously", "casual": "casually",
    "suspicious": "suspiciously", "excited": "excited", "confident": "confidently",
    "teasing": "teasing", "warm": "warmly", "friendly": "cheerfully", "happy": "happy",
    "amused": "amused", "relieved": "relieved", "angry": "angry", "proud": "proudly",
    "sheepish": "sheepishly", "shouting": "shouting", "whispering": "whispers",
    "sarcastic": "sarcastically", "nervous": "nervously", "mischievous": "mischievously",
    "surprised": "surprised", "tired": "tired", "stern": "sternly", "firm": "firmly",
    "sweet": "sweetly", "panicked": "panicked", "distracted": "distracted",
    "sad": "sad", "hurt": "hurt", "emotional": "emotional", "tender": "softly", "hopeful": "hopeful",
    "whiny": "whining",  # a small child complaining (reel five BOY)
}

inputs = []
for raw in script.read_text().splitlines():
    m = re.match(r"\[([A-Z]+), (\w+), (\w+)\] (.+)", raw.strip())
    if m:
        who, mood, _pace, text = m.groups()
        if who not in cast or who.startswith("_"):
            sys.exit(f"{who} is not in the cast")
        # mood "plain": no leading tag (Sourabh 2026-10-01: a tag on every line adds sounds before the words;
        # tag only the lines whose emotion the words alone do not carry)
        lead = "" if mood == "plain" else f"[{TAG.get(mood, mood)}] "
        inputs.append({"text": f"{lead}{text}", "voice_id": cast[who]["voice_id"]})
# the take's last word was cut off once; a trailing pause lets it finish
inputs[-1]["text"] += " [pause]"
print("lines:", len(inputs), "characters:", sum(len(i["text"]) for i in inputs))

req = urllib.request.Request(
    "https://api.elevenlabs.io/v1/text-to-dialogue?output_format=mp3_44100_128", method="POST",
    data=json.dumps({"model_id": cast.get("_settings", {}).get("model", "eleven_v3"), "language_code": "hi", "inputs": inputs,
                     # STABILITY=0.5 env override: the narrator is recorded in his own calmer take (Sourabh 2026-10-02:
                     # "narrator only gives context, keep him less expressive"); 0.0 creative stays for the family
                     "settings": {"stability": float(os.environ.get("STABILITY", cast.get("_settings", {}).get("stability", 0.5)))}}).encode(),
    headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
with urllib.request.urlopen(req) as r:
    out.write_bytes(r.read())
print("wrote", out)
