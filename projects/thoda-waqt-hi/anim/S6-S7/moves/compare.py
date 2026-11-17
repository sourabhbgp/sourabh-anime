"""S6-S7 moves: side by side through the real builder (build_s6s7.py v1, approved audio clock, faces + layers on):
left = v1 as is (the dissolve / hard cut placeholder), right = the same builder with hook.install(only=[move]).
  python compare.py <move>     (.venv-parler)  -> <move>/S6S7-<move>-compare.mp4 (1080x960) + -phone.mp4, 3 passes, sound
"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
S67 = HERE.parent
PROJ = HERE.parents[2]
WIN = {"walk": (-0.30, 2.62), "feet": (2.35, 4.10), "turn": (7.90, 9.40), "reach": (9.90, 11.40), "lean": (14.10, 15.60)}
LABEL = {"walk": "dip through the empty lane", "feet": "one held drawing", "turn": "hard cut in a blink",
         "reach": "hard cut on the action", "lean": "S7-03a held"}

if __name__ == "__main__":
    move = sys.argv[1]
    sys.argv = [sys.argv[0]]
    sys.path.insert(0, str(S67)); sys.path.insert(0, str(HERE))
    import build_s6s7 as B
    import hook
    B.make_charts()
    a, b = WIN[move]
    fps = 24
    ts = [a + i / fps for i in range(int(round((b - a) * fps)))]
    left = [B.frame(t) for t in ts]
    hook.install(B, only=[move])
    right = [B.frame(t) for t in ts]
    out_dir = HERE / move
    out_dir.mkdir(exist_ok=True)
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 22)
    PW, PH_ = 540, 960
    raw = HERE / "work" / f"{move}-sbs.mp4"
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{PW * 2}x{PH_}",
                            "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "12",
                            "-pix_fmt", "yuv420p", str(raw)], stdin=subprocess.PIPE)
    for t, L, R in zip(ts, left, right):
        im = Image.new("RGB", (PW * 2, PH_))
        for k, (F, txt) in enumerate(((L, f"v1: {LABEL[move]}"), (R, f"video model: {move}"))):
            im.paste(Image.fromarray(F).resize((PW, PH_), Image.LANCZOS), (k * PW, 0))
            d = ImageDraw.Draw(im)
            bb = d.textbbox((k * PW + 12, 10), txt, font=font)
            d.rectangle((bb[0] - 6, bb[1] - 4, bb[2] + 6, bb[3] + 4), fill=(0, 0, 0))
            d.text((k * PW + 12, 10), txt, fill=(255, 255, 255), font=font)
            d.text((k * PW + 12, PH_ - 34), f"{t:5.2f}s", fill=(255, 255, 255), font=font)
        enc.stdin.write(np.asarray(im).tobytes())
    enc.stdin.close(); enc.wait()
    wav = PROJ / "audio" / "S6-S7" / "S6S7-FINAL-music.wav"
    fa, d_ = a + 0.35, b - a
    n = len(ts)
    for out, scale in ((out_dir / f"S6S7-{move}-compare.mp4", ""), (out_dir / f"S6S7-{move}-compare-phone.mp4",
                                                                    "scale=808:720:flags=lanczos,")):
        fc = (f"[0:v]{scale}loop=loop=2:size={n}:start=0[v];"
              f"[1:a]atrim={fa}:{fa + d_},asetpts=PTS-STARTPTS,aloop=loop=2:size={int(d_ * 48000)}[au]")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-i", str(wav), "-filter_complex", fc,
                        "-map", "[v]", "-map", "[au]", "-c:v", "libx264", "-preset", "slow", "-crf", "15",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-r", str(fps),
                        "-movflags", "+faststart", str(out)], check=True)
    # the right side alone, every frame, for the frame-by-frame check
    sd = HERE / "work" / f"{move}-right"
    sd.mkdir(exist_ok=True)
    for p in sd.glob("*.png"):
        p.unlink()
    for t, R in zip(ts, right):
        Image.fromarray(R).save(sd / f"{t:06.3f}.png")
    print("ok", out_dir)
