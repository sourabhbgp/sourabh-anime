"""Ghost treatment for the hook lines (our side, never ElevenLabs): longer pause after "Beta...", a bit slower,
pitch down about a semitone, a short dark room echo, and a reversed-echo swell into the first word.
Run from the repo root: python3 projects/everyday-ai-nani-ghost-hi/hook-test/ghost_fx.py
Cuts: aajao-s10 = take-s10 0.00-1.95 s, diwali-s05 = take-s05 2.85-5.17 s (takes from hook-test-hi.txt).
"""
import subprocess
from pathlib import Path

d = Path(__file__).parent.parent / "media/voice/hook"
# source cut, where "Beta..." ends (s, middle of the pause), output name
lines = [("aajao-s10.wav", 0.95, "ghost-aajao.wav"), ("diwali-s05.wav", 0.87, "ghost-diwali.wav")]
PAUSE = 0.45      # extra silence after "Beta..."
SLOW = 0.9        # tempo
SEMI = -1.0       # pitch in semitones


def ff(*args):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args], check=True)


for src, split, out in lines:
    rate = 48000 * 2 ** (SEMI / 12)
    ff("-i", str(d / src), "-filter_complex",
       f"[0]atrim=0:{split},asetpts=N/SR/TB[a];[0]atrim={split},asetpts=N/SR/TB[b];"
       f"aevalsrc=0:d={PAUSE}:s=48000[gap];[a][gap][b]concat=n=3:v=0:a=1,"
       f"asetrate={rate:.0f},aresample=48000,atempo={SLOW / 2 ** (SEMI / 12):.4f},"
       # dry and close (2026-10-26: the echo and the reversed pre-swell were the "spooky voice" cliche, removed)
       "highpass=f=90,lowpass=f=9000,loudnorm=I=-18:TP=-2",
       "-ar", "48000", str(d / out))
    print("wrote", d / out)
