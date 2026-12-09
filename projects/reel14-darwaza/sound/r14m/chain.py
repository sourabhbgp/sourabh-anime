"""r14m: the reel's mix chain (mix_r14k.py chain(): r13 glue with its scene 6 bypass, then the limiter), on the r14l
clock (= r14k). T6/T7 = mix_r14k.py's T6_NEW/T7_NEW."""
import subprocess, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
SR = 48000
T6_R14K = 71.36733333333333 - 479 / 30 - 29 / 30
T7_R14K = 77.80033333333333 - 479 / 30 - 29 / 30
def rd(p): return sf.read(p, always_2d=True)[0]
def gw(a0, a1, t6, t7):
    t = np.arange(a0, a1) / SR
    w = np.clip((t - 5.45) / 0.5, 0, 1)
    return (w * (1 - np.clip((t - (t6 - 0.08)) / 0.06, 0, 1) * np.clip((t7 + 0.012 - t) / 0.006, 0, 1)))[:, None]
def chain(S, a0, a1, t6=T6_R14K, t7=T7_R14K):
    with tempfile.TemporaryDirectory(dir="/private/tmp") as td:
        tmp = Path(td); x = S[a0:a1]
        sf.write(tmp / "pre.wav", x, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "pre.wav"), "-af",
                        "acompressor=threshold=%f:ratio=2:attack=10:release=100:knee=2:makeup=1:detection=peak" % 10 ** (-9.0 / 20),
                        "-c:a", "pcm_f32le", str(tmp / "glue.wav")], check=True)
        gl = rd(tmp / "glue.wav"); gl = np.pad(gl, ((0, max(0, len(x) - len(gl))), (0, 0)))[:len(x)]
        w = gw(a0, a1, t6, t7)
        sf.write(tmp / "glue2.wav", (1 - w) * x + w * gl, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "glue2.wav"), "-af",
                        "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                        "-c:a", "pcm_s24le", str(tmp / "lim.wav")], check=True)
        return rd(tmp / "lim.wav")[:len(x)]
