# Old Mummy (65 to 68): the approved aging recipe

Approved by Sourabh 2026-12-04 on the hook (voice/hook.html, option (a)+(c)): the SAME voice, Kahani (cast `MUMMY`,
`ZthnDvLLxYzM9qeFVSJe`), made older in two steps: old-age cues in the take, then a fixed post chain. No other voice,
no remix (ElevenLabs remixes only our own voices; Kahani is a library voice). Use it for every old-Mummy line
(scenes 1 and 6 to 10), with the SAME post settings on every line so she stays one woman.

## 1. The take (cues)

- Recorder: `voice/scripts/take.py` (Text to Dialogue with timestamps), model `eleven_v4`, stability `0.0`,
  `language_code hi`, a throwaway guard line from another voice at the end of the request.
- Line format: the scene's mood as the leading tag, then `[old voice]`, then the delivery cue, words unchanged.
  The approved hook line (`voice/scenes/h-old3.txt`, take `ho3-2`):

  ```
  [MUMMY, hopeful, fast] [old voice] [panting] Aa rahi hoon... [panting] aa rahi hoon!
  ```
  Sent text: `[hopeful] [old voice] [panting] Aa rahi hoon... [panting] aa rahi hoon!`
- `[panting]` only where she is out of breath (hurrying to the door, after the fall). Calm lines: `[old voice]` plus
  the scene mood only (for example `[warmly] [old voice]`), and let the post chain do the rest.
- Cues that did NOT work (hook, 2026-12-04): `[shaky voice]` / `[trembling voice]` gave no shake and ran the two halves
  together with no pause; `[elderly woman, frail voice]` blurred the words once in two takes ("aaren yoo"). The shake
  comes from the post chain, not from cues.
- Split with `voice/scripts/split.py` (pace `fast` = no tempo change; `normal` 0.95, `slow` 0.92 as in the pipeline).
  Pick takes whose words Whisper hears (match 0.9+) and whose pitch dropped (the hook pick: 284 Hz before post,
  against 376 Hz for the same line without the cues).

## 2. The post chain (exact settings)

`voice/scripts/age_voice.py <in.wav> <out.wav>` with its defaults, which are the approved settings:

| Step | Setting |
|---|---|
| Pitch | `-1.5` semitones, Rubber Band 4.0 R3 engine (`-3`), formants preserved (`-F`) |
| Tempo | `0.93` (7% slower), same Rubber Band pass: `rubberband -q -3 -F -p -1.5 -T 0.93` |
| Tremor (shake) | pitch wobble 5.2 Hz, rate wandering +-0.6 Hz at 0.37 Hz and +-0.3 Hz at 0.91 Hz (never a steady LFO), depth +-1.2 % (about +-20 cents), applied only where she speaks (loudness mask: within 30 dB of the line's peak, 50 ms smoothing); done as a time-varying resample |
| Shimmer | loudness wobble +-6 % on the same tremor |
| Breath | noise band-passed 1.2 to 7 kHz (4th-order Butterworth), following her own loudness (20 ms envelope), at `-30` dB (x1.4) |
| Peak | scaled to -1 dBFS only if it passes -1 dBFS |
| Seed | 7 (fixed: the same wander on every run) |

Command for the hook: `<scratch venv with parselmouth, scipy> voice/scripts/age_voice.py
voice/beats/ho3-2/01-mummy-aa-rahi.wav voice/beats/hac-panting/01-mummy-aa-rahi.wav`. Needs `rubberband` (Homebrew)
and Python with numpy and scipy.

## 3. What it measured (the approved hook line)

| | Pitch | Voiced share | Length | Tone (HNR) |
|---|---|---|---|---|
| Kahani as first recorded (young) | 376 Hz | 0.92 | 2.18 s | 15.4 dB |
| Cues only (`ho3-2`) | 284 Hz | 0.56 | 4.19 s | 15.5 dB |
| **Cues + post (approved, `hac-panting`)** | **256 Hz** | **0.55** | **4.51 s** | 14.9 dB |

Target for later old-Mummy lines: clearly under her young lines (her 30-year-old lines sit at about 240 to 250 Hz on
calm speech; calm old lines should land roughly 1.5 to 3 semitones under that after post), breath audible, every word
heard. Check each set by ear on a page before it goes into a mix (Sourabh approves audio).

## 4. Timing note

The cues make her slower and breathier, so old lines run longer than the plan's estimates (the hook's line went from
2.2 s to 4.5 s). Leave room in the scene timing; do not speed the lines back up.
