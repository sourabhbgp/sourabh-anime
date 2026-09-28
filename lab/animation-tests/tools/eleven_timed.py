"""One ElevenLabs line with per-character timings (for lip sync).

Usage: python3 lab/animation-tests/tools/eleven_timed.py <line.txt> <out-dir> [model] [voice-name]
Writes <out-dir>/line.mp3 and <out-dir>/alignment.json. line.txt holds one "[mood, pace] text" line.
"""
import base64, json, os, re, sys, urllib.request
from pathlib import Path

root = Path(__file__).resolve().parents[3]
for line in (root / ".env").read_text().splitlines():
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip("'\""))
KEY = os.environ["ELEVENLABS_API_KEY"]

src, out = Path(sys.argv[1]), Path(sys.argv[2])
model = sys.argv[3] if len(sys.argv) > 3 else "eleven_v3"
voice_name = sys.argv[4] if len(sys.argv) > 4 else "Chinku"
out.mkdir(parents=True, exist_ok=True)


def api(path, body=None):
    req = urllib.request.Request("https://api.elevenlabs.io" + path, method="POST" if body else "GET",
                                 data=json.dumps(body).encode() if body else None,
                                 headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r:
        return r.read()


voice = json.loads(api("/v2/voices?page_size=100&search=" + voice_name))["voices"][0]
m = re.match(r"\[(\w+), (\w+)\] (.+)", src.read_text().strip())
mood, _pace, text = m.groups()
text = f"[{mood}] {text}" if model == "eleven_v3" else text

res = json.loads(api(f"/v1/text-to-speech/{voice['voice_id']}/with-timestamps?output_format=mp3_44100_128",
                     {"text": text, "model_id": model, "language_code": "hi",
                      "voice_settings": {"stability": 0.5}}))
(out / "line.mp3").write_bytes(base64.b64decode(res["audio_base64"]))
(out / "alignment.json").write_text(json.dumps({"text": text, "alignment": res.get("alignment"),
                                                "normalized": res.get("normalized_alignment")},
                                               ensure_ascii=True, indent=1))
al = res.get("alignment") or {}
print("model", model, "chars", len(al.get("characters", [])),
      "end", (al.get("character_end_times_seconds") or [None])[-1])
