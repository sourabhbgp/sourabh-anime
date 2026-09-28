"""Hindi test: VoxCPM2 clone of brand/voice/reference.flac, one line per call, joined with pauses."""
import sys
from pathlib import Path
import numpy as np, soundfile as sf
from mlx_audio.tts.utils import load_model

here = Path(__file__).parent
ref = here.parents[2] / "brand/voice/reference.flac"
lines = [l.strip() for l in (here / "script-hi.txt").read_text().splitlines() if l.strip()]
tone = sys.argv[1] if len(sys.argv) > 1 else "Warm, natural conversational Hindi, like explaining a handy trick to family."
out = here / (sys.argv[2] if len(sys.argv) > 2 else "voxcpm2-clone.wav")
m = load_model("mlx-community/VoxCPM2-8bit")
parts = []
for i, t in enumerate(lines):
    res = list(m.generate(text=t, ref_audio=str(ref), instruct=tone, inference_timesteps=20))
    a = np.concatenate([np.asarray(r.audio) for r in res]); sr = res[0].sample_rate
    parts += [a, np.zeros(int(sr * (0.35 if t.endswith(("।", "?")) else 0.2)))]
    print(i, round(len(a) / sr, 2), flush=True)
sf.write(out, np.concatenate(parts), sr)
print("wrote", out)
