#!/usr/bin/env python3
"""Telugu dub take on ElevenLabs Text to Dialogue (copy of scripts/eleven_dialogue.py with the language,
model and stability as settings; the repo script hardcodes language_code "hi").

Usage: python3 tts.py <scene.txt> <out.mp3>   env: LANG_CODE (te), MODEL (eleven_v3), STABILITY (0.0)
Lines: "[SPEAKER, mood, pace] text" (text in Telugu script, inline v3 tags pass through). Prints credits used."""
import json, os, re, sys, urllib.request
from pathlib import Path

root = Path(__file__).resolve().parents[3]
for line in (root / ".env").read_text().splitlines():
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip("'\""))
KEY = os.environ["ELEVENLABS_API_KEY"]
cast = json.loads((root / "brand/voice/cast.json").read_text())
TAG = {"excited": "excited", "warm": "warmly", "friendly": "cheerfully", "happy": "happy", "angry": "angry",
       "sweet": "sweetly", "distracted": "distracted", "tender": "softly", "hopeful": "hopeful", "sad": "sad"}


def used():
    r = urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription", headers={"xi-api-key": KEY})
    return json.load(urllib.request.urlopen(r))["character_count"]


def main():
    script, out = Path(sys.argv[1]), Path(sys.argv[2])
    inputs = []
    for raw in script.read_text().splitlines():
        m = re.match(r"\[([A-Z]+), (\w+), (\w+)\] (.+)", raw.strip())
        if m:
            who, mood, _p, text = m.groups()
            lead = "" if mood == "plain" else f"[{TAG.get(mood, mood)}] "
            inputs.append({"text": lead + text, "voice_id": os.environ.get("VOICE_" + who, cast[who]["voice_id"])})
    inputs[-1]["text"] += " [pause]"
    body = {"model_id": os.environ.get("MODEL", "eleven_v3"), "inputs": inputs,
            "settings": {"stability": float(os.environ.get("STABILITY", "0.0"))}}
    if os.environ.get("LANG_CODE", "te") != "none":
        body["language_code"] = os.environ.get("LANG_CODE", "te")
    before = used()
    req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-dialogue?output_format=mp3_44100_128", method="POST",
                                 data=json.dumps(body).encode(), headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r: out.write_bytes(r.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode()[:400]}")
    after = used()
    print(f"wrote {out}  lines {len(inputs)}  chars {sum(len(i['text']) for i in inputs)}  credits {after - before}  total used {after}")


if __name__ == "__main__":
    main()
