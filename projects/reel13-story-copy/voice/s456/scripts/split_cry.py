"""Split a three-line Scene 6 take at the first word of lines 2 and 3 (Whisper, Devanagari or Latin), cutting in the
middle of the pause before it. Reuses scripts/split_take.py helpers. Usage: split_cry.py take.mp3 outdir tag"""
import sys, json, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "scripts"))
from split_take import transcribe, silences, dur
A = [("s6l2", ["थैंक", "थेंक", "थांक", "तेंक", "झांक", "वांक", "thank", "Thank", "ठैंक", "ठा", "टैंक"]), ("s6l3", ["आपको", "आप", "aap", "Aap"])]
take, out, tag = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
heard = transcribe(take); quiet = silences(take, 0.08); total = dur(take)
print(json.dumps([h["w"] for h in heard], ensure_ascii=False), file=sys.stderr)
starts, i = [], 0
for lid, keys in A:
    while i < len(heard) and not any(heard[i]["w"].strip(".,?!").startswith(k) for k in keys): i += 1
    if i == len(heard): sys.exit(f"{lid} anchor not heard")
    starts.append(heard[i]["s"]); i += 1
cuts = [0.0]
for s in starts:
    q = [p for p in quiet if p[0] <= s + 0.15 and p[1] >= s - 1.5]
    cuts.append(round((q[-1][0] + min(q[-1][1], s)) / 2, 3) if q else round(s - 0.05, 3))
cuts.append(total)
for k, lid in enumerate(["s6l1", "s6l2", "s6l3"]):
    a, b = cuts[k], cuts[k + 1]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", str(take), "-af",
                    f"afade=t=in:d=0.02,afade=t=out:st={max(0, b - a - 0.03):.3f}:d=0.03", "-b:a", "192k", str(out / f"{lid}-{tag}.mp3")], check=True)
    print(lid, tag, a, b)
