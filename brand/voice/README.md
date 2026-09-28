# Voice

**Changed 2026-09-28 (session three): the brand voice is Chinku on ElevenLabs** ("Chinku - Hopeful,
Calm and Steady", Voice Library, Hindi), model **Eleven v3** with English audio tags per line
(`[frustrated]`, `[laughs]`...; mapping in `scripts/eleven_take.py`). Sourabh found Aman
still robotic, picked generation 2 of the first v3 take. He will move to a paid plan before posting
(free plan is non-commercial and needs "elevenlabs.io" credit). This is his exception to the
free-tools rule. `scripts/eleven_take.py` runs it by API once `ELEVENLABS_API_KEY` is in `.env` (gitignored);
the first take was made in his browser. Each generation costs about 700 credits per take.
Starter plan bought 2026-09-28 (commercial use, no credit line). Takes are split into beats with
`scripts/split_take.py`.

**Keep Aman (Parler) installed:** Sourabh wants to experiment with it again later. Do not delete `.venv-parler` or the model cache.

**The brand voice is Aman (Indic Parler-TTS), chosen by Sourabh on 2026-09-28** from Rohit and
Aman on the Hindi story script. His words: the pronunciation and everything Aman does is very
good. Male, Hindi, reads Devanagari, and follows a per-line emotion and pace.

| | |
|---|---|
| Model | `ai4bharat/indic-parler-tts` (Apache 2.0, gated: accepted on his HF account), 3.5 GB in the HF cache. Its description tokenizer is `google/flan-t5-large` (tokenizer files only) |
| Env | `.venv-parler` (Python 3.12, parler-tts from GitHub, torch MPS). Separate from `.venv-voice`, which keeps mlx-audio and mlx-whisper |
| Recipe | `projects/everyday-ai-fridge-dinner/hindi-audio-test/parler_hi.py` (speaker `Aman`, seed 0). Script lines are `[mood, pace] text`; the mood maps to words in the description |
| Gate | `check_hi.py` (run with `.venv-voice`): Whisper `language="hi"` per line, match >= 0.8. Aman scored 15 of 15 |
| Speed | about 4 s of compute per line on the M5, a whole take in about 1 minute |
| Respelling | Latin words the model should hear in Devanagari go in `SAY` (ChatGPT, AI). Captions keep the real spelling |

Not wired into `scripts/build_voice.py` yet (it still speaks VoxCPM2). Do that when the Hindi reel
is built: add an `"engine": "parler"` path that calls the same recipe, keeps the per-segment cache
and word timings.

Known: the first take ran 56 s for 138 words because of pauses and a moderate pace; tighten the
pauses and try "slightly fast" before cutting words.

**No voice cloning in this model.** Parler has fixed voices. If Sourabh wants his own voice later:
IndicF5 (MIT, 1.4 GB, clones from a 10 to 15 s clip, gated) is the free option; ElevenLabs is the
paid one (breaks the free-tools rule, his call). Tried and dropped on 2026-09-28: Edge hi-IN
voices (flat newsreader, hosted), VoxCPM2 Hindi clone (babbles), Rumik-oss-1 (female voices only,
non-commercial licence, deleted).

---

## The old English voice (Scrapemill's, borrowed; used by test reel one)

`reference.flac` below is the Scrapemill channel voice. It is kept only because reel one's
English build uses it.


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
