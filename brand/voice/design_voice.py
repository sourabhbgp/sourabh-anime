"""How the channel voice was made (2026-09-27): VoxCPM2 voice design, four candidates.

Sourabh picked 2_indian_male. It is now frozen as reference.flac; this script only
documents the recipe. Voice design invents a new speaker on every call, so re-running
it will NOT reproduce the channel voice. Clone from reference.flac instead.

Ran in a Python 3.12 venv with mlx-audio 0.5.6 (mlx-community/VoxCPM2-8bit), soundfile.
"""
import pathlib, numpy as np, soundfile as sf, mlx.core as mx
from mlx_audio.tts.utils import load
model = load("mlx-community/VoxCPM2-8bit")
text = pathlib.Path(__file__).with_name("sample-text.txt").read_text().replace("\n", " ").strip()
voices = {
 "1_american_male":  "A man in his thirties with a warm, friendly American voice, like a patient teacher explaining something useful to a friend. Relaxed, natural pace, a little smile in the voice.",
 "2_indian_male":    "A man in his early thirties speaking English with a clear, natural Indian accent. Friendly, confident and conversational, like a tech YouTuber explaining a tool. Medium pace.",
 "3_british_male":   "A calm British man in his forties, clear and thoughtful, speaking casually as if showing a colleague how something works. Unhurried and warm.",
 "4_american_female":"A woman in her early thirties with a bright, friendly American voice, clear and upbeat, like a helpful tutorial host. Natural, conversational pace.",
}
for name, desc in voices.items():
    chunks = [np.array(r.audio) for r in model.generate(text=text, instruct=desc, inference_timesteps=20)]
    sf.write(pathlib.Path(__file__).with_name(f"vox_{name}.wav"), np.concatenate(chunks), 48000)
    print(name, "done")
