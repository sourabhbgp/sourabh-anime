"""Split a multi-line take at the first word of each line (romanized split_take.py cannot align: Whisper writes
Devanagari). Reuses split_take's chunked Whisper and silence helpers; each cut is snapped to the middle of the pause
before the anchor word. Usage: .venv-voice/bin/python split_v2.py take.mp3 outdir id:anchor ...
anchor = romanized first word of the line (koi, le, maaf, thank); the nth 'thank' is taken in order."""
import sys, json, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "scripts"))
from split_take import transcribe, silences, dur
A = {"le": ["ले", "लें", "लो"], "maaf": ["माफ", "माफ़"], "koi": ["कोई"], "thank": ["थैंक", "झांक", "वांक", "तेंक", "थेंक", "थांक", "thank", "Thank"]}
take, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
pairs = [a.split(":") for a in sys.argv[3:]]
heard = transcribe(take); quiet = silences(take, 0.08); total = dur(take)
starts, i = [], 0
for bid, anc in pairs:
    while i < len(heard) and not any(heard[i]["w"].strip(".,?!").startswith(x) for x in A[anc]): i += 1
    if i == len(heard): sys.exit(f"anchor {anc} for {bid} not heard: " + json.dumps([h["w"] for h in heard], ensure_ascii=True))
    starts.append(heard[i]["s"]); i += 1
cuts = [0.0]
for s in starts[1:]:
    q = [p for p in quiet if p[0] <= s + 0.15 and p[1] >= s - 1.5]  # the pause right before the anchor
    cuts.append(round((q[-1][0] + min(q[-1][1], s)) / 2, 3) if q else round(s - 0.05, 3))
cuts.append(total)
for k, (bid, _) in enumerate(pairs):
    a, b = cuts[k], cuts[k + 1]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", str(take), "-af",
                    f"afade=t=in:d=0.02,afade=t=out:st={max(0, b - a - 0.03):.3f}:d=0.03", "-b:a", "192k", str(out / f"{bid}.mp3")], check=True)
    print(bid, a, b)
