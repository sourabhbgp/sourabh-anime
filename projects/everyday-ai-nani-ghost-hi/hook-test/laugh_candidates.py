"""Cut the six laugh candidates out of the two laugh takes (laugh-hi.txt) and make each one's fading triple:
the same laugh three times, loud, then softer and farther, then very faint and far (lowpassed more each time).
Writes media/voice/hook/laugh/cand-N.wav, cand-N-triple.wav and a listening page hook-test/laugh-page.html.
Run from the repo root.
"""
import subprocess
from pathlib import Path

P = Path(__file__).resolve().parent.parent
src = P / "media/voice/hook"
out = src / "laugh"
out.mkdir(exist_ok=True)
# (take, start, end): cut in the middle of the pauses around each guard line
cuts = [("laugh-take1", 0.0, 2.85), ("laugh-take1", 3.90, 6.73), ("laugh-take1", 7.75, 10.07),
        ("laugh-take2", 0.0, 3.00), ("laugh-take2", 4.02, 6.91), ("laugh-take2", 7.90, 10.67)]
STEPS = [(0, 20000, 0.0), (-9, 5000, 0.35), (-20, 2500, 0.35)]   # gain dB, lowpass Hz, gap before


def ff(*a):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)


rows = []
for i, (take, a, b) in enumerate(cuts, 1):
    c = out / f"cand-{i}.wav"
    ff("-ss", str(a), "-to", str(b), "-i", str(src / f"{take}.mp3"),
       "-af", "highpass=f=120,afade=t=in:d=0.02,areverse,afade=t=in:d=0.15,areverse", "-ar", "48000", "-ac", "1", str(c))
    parts, fc = [], []
    for k, (g, lp, gap) in enumerate(STEPS):
        fc.append(f"[0]lowpass=f={lp},volume={g}dB,adelay={int(gap * 1000)}[p{k}]")
        parts.append(f"[p{k}]")
    fc.append(f"{''.join(parts)}concat=n=3:v=0:a=1")
    ff("-i", str(c), "-filter_complex", ";".join(fc), "-ar", "48000", str(out / f"cand-{i}-triple.wav"))
    rows.append(f"<tr><td>{i}</td><td><audio controls src='../media/voice/hook/laugh/cand-{i}.wav'></audio></td>"
                f"<td><audio controls src='../media/voice/hook/laugh/cand-{i}-triple.wav'></audio></td></tr>")

(P / "hook-test/laugh-page.html").write_text(
    "<!doctype html><meta charset=utf-8><title>Nani laugh</title><style>body{font:16px system-ui;background:#111;"
    "color:#eee;padding:24px}td{padding:8px}</style><h2>Ghost Nani laugh: pick one</h2>"
    "<p>Left: the laugh alone. Right: loud, then fainter, then very faint (the hook ending).</p>"
    "<table><tr><th>#</th><th>laugh</th><th>three, fading</th></tr>" + "".join(rows) + "</table>")
print("wrote", len(rows), "candidates")
