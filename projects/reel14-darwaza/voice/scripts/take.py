"""One ElevenLabs Text to Dialogue take of one scene, with per-line timestamps.

Usage: python3 take.py <scene.txt> <cast.json> <out-stem>  (writes <out-stem>.mp3 and <out-stem>.json)
Scene file lines: "<beat-id> | [SPEAKER, mood, pace] text". Beat id "guard" = a throwaway line after the last real
one (the last line of a request can lose its last word); it is cut off at split time.
Uses /v1/text-to-dialogue/with-timestamps so every input's start and end in the take comes back from the API
(voice_segments): the splitter cuts on those, not on Whisper. Same mood -> v3 tag map as scripts/eleven_dialogue.py.
STABILITY env overrides cast _settings.stability.
"""
import base64, json, os, re, sys, urllib.request
from pathlib import Path

root = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(root / "scripts"))
for line in (root / ".env").read_text().splitlines():
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip("'\""))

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
    "whiny": "whining",
}


def parse(scene):
    rows = []
    for raw in Path(scene).read_text().splitlines():
        if "|" not in raw or raw.strip().startswith("#"):
            continue
        bid, line = [x.strip() for x in raw.split("|", 1)]
        m = re.match(r"\[([A-Z]+), (\w+), (\w+)\] (.+)", line)
        if not m:
            sys.exit(f"bad line: {raw}")
        who, mood, pace, text = m.groups()
        rows.append({"id": bid, "who": who, "mood": mood, "pace": pace, "text": text})
    return rows


def main():
    scene, castp, stem = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    cast = json.loads(Path(castp).read_text())
    rows = parse(scene)
    inputs = []
    for r in rows:
        if r["who"] not in cast:
            sys.exit(f"{r['who']} not in cast")
        lead = "" if r["mood"] == "plain" else f"[{TAG.get(r['mood'], r['mood'])}] "
        inputs.append({"text": lead + r["text"], "voice_id": cast[r["who"]]["voice_id"]})
    inputs[-1]["text"] += " [pause]"
    st = float(os.environ.get("STABILITY", cast.get("_settings", {}).get("stability", 0.0)))
    model = cast.get("_settings", {}).get("model", "eleven_v3")
    body = {"model_id": model, "language_code": "hi", "inputs": inputs, "settings": {"stability": st}}
    req = urllib.request.Request(
        "https://api.elevenlabs.io/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_128", method="POST",
        data=json.dumps(body).encode(),
        headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r:
        d = json.loads(r.read())
    stem.parent.mkdir(parents=True, exist_ok=True)
    stem.with_suffix(".mp3").write_bytes(base64.b64decode(d["audio_base64"]))
    meta = {"scene": str(scene), "cast": castp, "model": model, "stability": st, "rows": rows, "inputs": inputs,
            "voice_segments": d.get("voice_segments"), "alignment": d.get("alignment")}
    stem.with_suffix(".json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    segs = d.get("voice_segments") or []
    print(stem.name, "chars", sum(len(i["text"]) for i in inputs), "segments", len(segs))
    for s in segs:
        print(f"  in{s['dialogue_input_index']:2d} {s['start_time_seconds']:6.2f}-{s['end_time_seconds']:6.2f}")


if __name__ == "__main__":
    main()
