"""Scene 2: Mother's one line "Raat bhar soya nahi?" (cast MUMMY, Kahani), 4 takes, each followed by a throwaway
guard line from another voice (NARRATOR) so her last word is not cut; the guard is cut off at the pause.
Run: python3 mummy_takes.py  -> takeA.mp3 .. takeD.mp3"""
import json, os, urllib.request
from pathlib import Path
root = Path(__file__).resolve().parents[5]
for line in (root / ".env").read_text().splitlines():
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip("'\""))
cast = json.loads((root / "brand/voice/cast.json").read_text())
M, N = cast["MUMMY"]["voice_id"], cast["NARRATOR"]["voice_id"]
LINE = "रात भर सोया नहीं?"
TAKES = {  # tag, stability
 "A": ("[softly, a little worried]", 0.5),
 "B": ("[gently, concerned]", 0.5),
 "C": ("[softly, a little worried]", 0.0),
 "D": ("[tenderly, worried, quiet]", 0.0),
}
for k, (tag, stab) in TAKES.items():
    inputs = [{"text": f"{tag} {LINE}", "voice_id": M}, {"text": "[pause] अच्छा।", "voice_id": N}]
    req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-dialogue?output_format=mp3_44100_128", method="POST",
        data=json.dumps({"model_id": cast["_settings"]["model"], "language_code": "hi", "inputs": inputs,
                         "settings": {"stability": stab}}).encode(),
        headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r: (Path(__file__).parent / f"take{k}.mp3").write_bytes(r.read())
    print("ok", k)
