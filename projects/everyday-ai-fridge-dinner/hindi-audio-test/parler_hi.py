"""Hindi test: Indic Parler-TTS, one call per script line, emotion and pace from its [tag].

Usage: .venv-parler/bin/python parler_hi.py [speaker] [seed] [script] [pause]  ->  <script-stem>-<speaker>.wav + lines/
The brand voice is Aman, seed 0 (chosen 2026-09-28).
"""
import re, sys, json
from pathlib import Path
import numpy as np, soundfile as sf, torch
from parler_tts import ParlerTTSForConditionalGeneration
from transformers import AutoTokenizer

here = Path(__file__).parent
speaker = sys.argv[1] if len(sys.argv) > 1 else "Aman"
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
script = Path(sys.argv[3]) if len(sys.argv) > 3 else here / "script-hi-v3.txt"
pause = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0  # scales the gaps between lines
tag = f"{script.stem}-{speaker.lower()}"

# Words the model should hear in Devanagari (captions keep the real spelling).
SAY = {"ChatGPT": "चैटजीपीटी", "AI": "एआई"}
# Script tag -> words Indic Parler's description encoder was trained on.
MOOD = {
    "tired": "a tired, sighing", "curious": "a curious, questioning", "deadpan": "a flat, deadpan",
    "amused": "an amused, playful", "exasperated": "an exasperated", "frustrated": "a frustrated",
    "playful": "a playful, teasing", "casual": "a casual, conversational", "excited": "an excited, surprised",
    "happy": "a happy, cheerful", "friendly": "a warm, friendly",
    "careless": "a careless, offhand", "suspicious": "a doubtful, amused", "confident": "a confident, clear",
    "teasing": "a teasing, playful", "warm": "a warm, friendly", "relieved": "a relieved, happy",
}
PACE = {"slow": "slightly slow", "steady": "moderate", "fast": "slightly fast"}

lines = []
for raw in script.read_text().splitlines():
    m = re.match(r"\[(\w+), (\w+)\] (.+)", raw.strip())
    if m:
        lines.append(m.groups())

dev = "mps" if torch.backends.mps.is_available() else "cpu"
name = "ai4bharat/indic-parler-tts"
model = ParlerTTSForConditionalGeneration.from_pretrained(name).to(dev)
tok = AutoTokenizer.from_pretrained(name)
dtok = AutoTokenizer.from_pretrained(model.config.text_encoder._name_or_path)
sr = model.config.sampling_rate

out_dir = here / "lines" / tag
out_dir.mkdir(parents=True, exist_ok=True)
parts, meta = [], []
for i, (mood, pace, text) in enumerate(lines):
    say = text
    for k, v in SAY.items():
        say = say.replace(k, v)
    desc = (f"{speaker} speaks in {MOOD.get(mood, 'an expressive')} tone at a {PACE.get(pace, 'moderate')} pace, "
            f"with an expressive, animated delivery and a varied pitch. The recording is very clear and close-sounding, "
            f"with no background noise.")
    torch.manual_seed(seed + i)
    d = dtok(desc, return_tensors="pt").to(dev)
    p = tok(say, return_tensors="pt").to(dev)
    with torch.no_grad():
        audio = model.generate(input_ids=d.input_ids, attention_mask=d.attention_mask,
                               prompt_input_ids=p.input_ids, prompt_attention_mask=p.attention_mask)
    a = audio.cpu().numpy().squeeze().astype(np.float32)
    sf.write(out_dir / f"{i:02d}.wav", a, sr)
    parts += [a, np.zeros(int(sr * pause * (0.35 if text.endswith(("।", "?", "!", "...")) else 0.2)), np.float32)]
    meta.append({"i": i, "text": text, "mood": mood, "pace": pace, "sec": round(len(a) / sr, 2)})
    print(i, mood, meta[-1]["sec"], flush=True)

sf.write(here / f"{tag}.wav", np.concatenate(parts), sr)
(out_dir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
print("wrote", here / f"{tag}.wav", round(sum(len(x) for x in parts) / sr, 1), "s")
