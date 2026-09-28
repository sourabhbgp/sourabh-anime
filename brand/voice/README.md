# Voice (borrowed for now)

**This is the Scrapemill channel voice, copied from `scrapeforge-videos` as a stand-in.** A
personal brand should sound like Sourabh, so the end state is his own voice: record 5 to 10
minutes on a phone in a quiet room, then clone from a clip or LoRA-train VoxCPM2 (see "Later"
below). Until he decides, `reference.flac` is the Scrapemill voice and every reel made with it
sounds like that channel. Open question in `docs/STATE.md`. Hindi or Hinglish narration has not
been tested with this model.

Setup (once): `/opt/homebrew/bin/python3.12 -m venv .venv-voice && .venv-voice/bin/pip install
mlx-audio==0.5.6 mlx-whisper==0.4.3 soundfile`. The models are already in the Hugging Face cache
on this Mac (`VoxCPM2-8bit`, `whisper-large-v3-turbo`).

The notes below are from the Scrapemill project and still describe how the voice works.

---


**Changed 2026-09-27 (session nine):** Sourabh did not like the first voice's accent on video
three. `reference.flac` is now "1_calm_bangalore_male" (VoxCPM2 voice design: "A man in his late
twenties from Bangalore with a soft, neutral Indian English accent. Calm, warm and clear, like a
patient teacher."), picked from five in `candidates-v2/`. Pace: `"tempo": 0.93`, about 145 to 155
words a minute, chosen from three speeds in `speed-test/`. Every phrase is its own segment with a
`"tone"` and a pause that follows the meaning (`speed-test/performance.json` is the model).
The first voice is kept as `reference-v1-2026-09-27.flac`.

Chosen 2026-09-27 by Sourabh from four VoxCPM2 designed voices ("2_indian_male"). Why: `docs/DECISIONS.md`. Research, only if reopening the choice: `docs/research/VOICE.md`.

| File | What it is |
|---|---|
| `reference.flac` | **The voice.** 14.5 s, the clip every narration clones from. A brand asset: if it is lost, the channel voice changes for good. Not regenerable |
| `sample-full.flac` | The full 28 s sample Sourabh picked |
| `sample-text.txt` | The text both clips read. `reference.flac` ends after "...whatever number you put in the box." |
| `design_voice.py` | The recipe that made the four candidates. Re-running it makes a *different* speaker |

## How it was made

- Model: VoxCPM2 (OpenBMB, Apache 2.0), run on the Mac as `mlx-community/VoxCPM2-8bit` through
  `mlx-audio` 0.5.6, Python 3.12.
- Mode: voice design, `inference_timesteps=20`, with this description:
  > A man in his early thirties speaking English with a clear, natural Indian accent. Friendly,
  > confident and conversational, like a tech YouTuber explaining a tool. Medium pace.
- Speed on the M5: about 2.5 minutes of compute per 30 s of speech at 20 timesteps, so a
  five-minute narration takes roughly 25 minutes. The per-segment cache in `build_voice.py` means
  only changed lines re-render.

## How to use it

Clone mode: `model.generate(text=..., ref_audio="brand/voice/reference.flac")`. If the voice drifts
between segments, try VoxCPM2's continuation mode as well (`prompt_audio` = this clip,
`prompt_text` = its transcript).

Known pronunciation to watch: "skim" came out close to "scheme" in the sample. Fix such words with a
respelling in the pronunciation list (planned: `brand/voice/pronunciations.json`, synthesis text
only, captions keep the real spelling).

## Pipeline (wired 2026-09-27, session nine)

`scripts/build_voice.py` with `"engine": "voxcpm2"` in `narration.json`, run with
`.venv-voice/bin/python` (Python 3.12, mlx-audio 0.5.6, mlx-whisper). Every segment clones from
`reference.flac` at 20 timesteps, 48 kHz. Word times: mlx-whisper word timestamps aligned onto the
script tokens, unheard words interpolated. A take whose transcript matches the script below 0.9 is
regenerated, up to 3 takes. Cache key = text + engine + hash of this clip + hash of
`pronunciations.json`. Speed on the M5: about 13 s of compute per 4 s line.

`pronunciations.json`: `{"word": "respelling"}`, synthesis only.

## Later

Sourabh's own voice: record 5 to 10 minutes on a phone in a quiet room, clean it, and either clone
from a clip or LoRA-train VoxCPM2 on a free Colab or Kaggle GPU. Not now; he will say when.
