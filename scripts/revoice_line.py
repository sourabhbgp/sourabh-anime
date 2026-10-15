"""Re-voice one line of a reel alone, a few tries, and keep the best.

Usage: .venv-voice/bin/python scripts/revoice_line.py <reel> <beat-id> <tries> [--context]
Reads the line for <beat-id> (by position in timing.json) from the reel's script-hi.txt. Each try is a small
Text to Dialogue take: (optionally the line before, for natural delivery) + the line + a throwaway guard line
from the narrator (so the line's last word is not cut). The take is split with split_take.py into a scratch
reel; the try's beat wav, its Whisper match and its non-speech tail are reported. Pick one with --use.
    revoice_line.py <reel> <beat-id> --use <try-n>   levels it to the old beat (LUFS), swaps it in, rebuilds timing.json
"""
import json, re, shutil, subprocess, sys
from pathlib import Path
root = Path(__file__).resolve().parents[1]
reel = Path(sys.argv[1]).resolve(); bid = sys.argv[2]
voice = reel / "media/voice"; fix = voice / "fix" / bid; fix.mkdir(parents=True, exist_ok=True)
timing = json.loads((voice / "timing.json").read_text()); ids = [b["id"] for b in timing["beats"]]
k = ids.index(bid)
raw = (reel / "script-hi.txt").read_text().splitlines()
lines, holds = [], {}
for r in raw:
    if re.match(r"\[[A-Z]+, \w+, \w+\] ", r.strip()): lines.append(r.strip())
    elif (h := re.match(r"#\s*HOLD\s+([\d.]+)", r.strip())) and lines: holds[len(lines) - 1] = h.group(1)
GUARD = "[NARRATOR, warm, normal] अच्छा।"

def lufs(p):
    e = subprocess.run(["ffmpeg", "-v", "info", "-i", str(p), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])

if "--use" in sys.argv:
    n = sys.argv[sys.argv.index("--use") + 1]
    new = fix / f"try{n}/media/voice/{bid}.wav"; nt = json.loads((fix / f"try{n}/media/voice/timing.json").read_text())
    nb = next(b for b in nt["beats"] if b["id"] == bid)
    old = voice / f"{bid}.wav"; gain = lufs(old) - lufs(new)
    shutil.copy(old, fix / f"{bid}-old.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(new), "-af", f"volume={gain:.2f}dB", str(old)], check=True)
    timing["beats"][k].update(duration=nb["duration"], words=nb["words"])
    t = 0.0
    for b in timing["beats"]:
        b["start"] = round(t, 3); t += b["duration"]
    timing["total"] = round(t, 3); (voice / "timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=1))
    print(f"swapped {bid} from try{n}, gain {gain:+.1f} dB, total {t:.1f}s"); sys.exit()

tries = int(sys.argv[3]); ctx = "--context" in sys.argv and k > 0
for n in range(1, tries + 1):
    d = fix / f"try{n}"; (d / "media/voice").mkdir(parents=True, exist_ok=True)
    body = ([lines[k - 1]] if ctx else []) + [lines[k]] + ([f"# HOLD {holds[k]}"] if k in holds else []) + [GUARD]
    (d / "script-hi.txt").write_text("\n".join(body) + "\n")
    take = d / "media/voice/take.mp3"
    subprocess.run(["python3", str(root / "scripts/eleven_dialogue.py"), str(d / "script-hi.txt"), str(take)], check=True, capture_output=True)
    bids = (["ctx"] if ctx else []) + [bid, "guard"]
    r = subprocess.run([sys.executable, str(root / "scripts/split_take.py"), str(d), str(take), str(d / "script-hi.txt"), *bids], capture_output=True, text=True)
    m = re.search(rf"{re.escape(bid)}\s+match ([\d.]+)", r.stdout)
    w = d / f"media/voice/{bid}.wav"
    words = json.loads((d / "media/voice/timing.json").read_text())["beats"][1 if ctx else 0]["words"]
    end_speech = words[-1]["e"] if words else 0
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(w)], capture_output=True, text=True).stdout)
    def mx(a, b):
        e = subprocess.run(["ffmpeg", "-v", "info", "-i", str(w), "-af", f"atrim={a}:{b},volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
        x = re.search(r"max_volume: (-?[\d.]+)", e); return float(x.group(1)) if x else -99
    sil = re.findall(r"silence_(start|end): ([\d.]+)", subprocess.run(["ffmpeg", "-i", str(w), "-af", "silencedetect=n=-35dB:d=0.1", "-f", "null", "-"], capture_output=True, text=True).stderr)
    print("   silences:", " ".join(f"{a[0][0]}{float(a[1]):.2f}" for a in sil))
    print(f"try{n}: match {m.group(1) if m else '?'}  dur {dur:.2f}  start-edge {mx(0, 0.06):.0f} dB  end-edge {mx(dur - 0.06, dur):.0f} dB  "
          f"after-last-word peak {mx(end_speech + 0.05, dur):.0f} dB (laugh/cry tail)  before-first-word peak {mx(0, max(0.01, words[0]['s'] - 0.05)) if words else -99:.0f} dB")
