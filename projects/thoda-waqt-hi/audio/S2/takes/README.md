# Mother's line: takes

"Raat bhar soya nahi?" (MUMMY, Kahani), each take one Text to Dialogue request with a throwaway NARRATOR guard line
after it (cut off at the pause). `mummy_takes.py` makes them, `split_takes.py` cuts and measures (`takes.json`).

| Take | Tag, stability | Whisper heard | Pitch (median, Hz) | Voiced share | Note |
|---|---|---|---|---|---|
| A | softly, a little worried; 0.5 | "raat par soya nahi?" | 216 | 0.86 | a sigh after the line |
| B | gently, concerned; 0.5 | exact | 242 | 0.83 | highest, reads more anxious than gentle |
| C | softly, a little worried; 0.0 | "raat bar soya nahi?" | 214 | 0.79 | the breathiest (closest to a whisper) |
| **D (used)** | tenderly, worried, quiet; 0.0 | exact | 219 (mid line 208) | **0.95** | fully voiced (not a whisper), in her 195 to 220 Hz band, rises as a question, a small natural pause after "raat bhar" |

Picked by ear-proxy: D is the only take that is both exact in Whisper and fully voiced; Sourabh can swap any other
take in (`TAKE` in `mix_s2.py`; every later beat moves with its length).
