"""Round 2: his line re-voiced inside its scene (her two lines before as context, her 'Kaha tha to?' after as guard).
Usage: python3 line_takes.py  -> takeA.mp3 ... takeF.mp3"""
import json, os, urllib.request
from pathlib import Path
root = Path(__file__).resolve().parents[6]
for line in (root / ".env").read_text().splitlines():
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip("'\""))
cast = json.loads((root / "brand/voice/cast.json").read_text())
G, B = cast["GIRL"]["voice_id"], cast["BETA"]["voice_id"]
HIM = {
 "A5": ("[softly, controlled, hiding the hurt] तुमने कहा था... कभी छोड़कर नहीं जाओगी।", 0.5),
 "B5": ("[quietly, steady, low voice] तुमने कहा था... कभी छोड़कर नहीं जाओगी।", 0.5),
 "C5": ("[calm, restrained] तुमने कहा था... कभी छोड़कर नहीं जाओगी।", 0.5),
 "A1": ("[softly, controlled, hiding the hurt] तुमने कहा था... कभी छोड़कर नहीं जाओगी।", 1.0),
 "B1": ("[quietly, steady, low voice] तुमने कहा था... कभी छोड़कर नहीं जाओगी।", 1.0),
 "C1": ("[calm, restrained] तुमने कहा था... कभी छोड़कर नहीं जाओगी।", 1.0),
}
for k, (him, stab) in HIM.items():
    inputs = [{"text": "[coldly] मुझे अब तुम्हारे साथ नहीं रहना।", "voice_id": G},
              {"text": "[flatly] भूल जाओ मुझे।", "voice_id": G},
              {"text": him, "voice_id": B},
              {"text": "[irritated] कहा था तो? [pause]", "voice_id": G}]
    req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-dialogue?output_format=mp3_44100_128", method="POST",
        data=json.dumps({"model_id": cast["_settings"]["model"], "language_code": "hi", "inputs": inputs,
                         "settings": {"stability": stab}}).encode(),
        headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r: (Path(__file__).parent / f"take{k}.mp3").write_bytes(r.read())
    print("ok", k)
