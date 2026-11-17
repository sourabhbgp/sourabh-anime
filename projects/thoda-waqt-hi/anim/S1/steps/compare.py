"""Side by side for Sourabh: S1 v13 (she stands) | the walk (v14 drop-in), 15.8 to 20.4 s, 3 passes, with the scene's
sound (the same bytes in both). -> compare.mp4 (1080x960) + compare-phone.mp4 (808x720).   (.venv-parler)
"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "JOIN"))
import qafix_tools as Q

A, B_, FPS = 15.8, 20.4, 24
OLD, NEW = HERE.parent / "S1-motion-v13.mp4", HERE / "S1-motion-v14-steps.mp4"
STEPS = (17.47, 18.14, 18.73, 19.29)                 # her step sounds in the mix (the last one = the puddle step)

if __name__ == "__main__":
    n0, n1 = round(A * FPS), round(B_ * FPS) - 1
    left, right = Q.decode(OLD, n0, n1), Q.decode(NEW, n0, n1)
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 22)
    PW, PH = 540, 960
    raw = HERE / "work" / "sbs.mp4"
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{PW * 2}x{PH}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "12",
                            "-pix_fmt", "yuv420p", str(raw)], stdin=subprocess.PIPE)
    for i, (L, R) in enumerate(zip(left, right)):
        t = (n0 + i) / FPS
        im = Image.new("RGB", (PW * 2, PH))
        for k, (F, txt) in enumerate(((L, "v13: she stands"), (R, "new: she walks on the steps"))):
            im.paste(Image.fromarray(F).resize((PW, PH), Image.LANCZOS), (k * PW, 0))
            d = ImageDraw.Draw(im)
            bb = d.textbbox((k * PW + 12, 10), txt, font=font)
            d.rectangle((bb[0] - 6, bb[1] - 4, bb[2] + 6, bb[3] + 4), fill=(0, 0, 0))
            d.text((k * PW + 12, 10), txt, fill=(255, 255, 255), font=font)
            step = any(0 <= t - s < 0.13 for s in STEPS)
            d.text((k * PW + 12, PH - 34), f"{t:5.2f}s" + ("  step" if step else ""), fill=(255, 255, 255), font=font)
        enc.stdin.write(np.asarray(im).tobytes())
    enc.stdin.close(); enc.wait()
    n, d_ = len(left), B_ - A
    for out, scale in ((HERE / "compare.mp4", ""), (HERE / "compare-phone.mp4", "scale=808:720:flags=lanczos,")):
        fc = (f"[0:v]{scale}loop=loop=2:size={n}:start=0[v];"
              f"[1:a]atrim={A}:{B_},asetpts=PTS-STARTPTS,aloop=loop=2:size={int(d_ * 48000)}[au]")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-i", str(OLD), "-filter_complex", fc,
                        "-map", "[v]", "-map", "[au]", "-c:v", "libx264", "-preset", "slow", "-crf", "15",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-r", str(FPS),
                        "-movflags", "+faststart", str(out)], check=True)
        print("wrote", out)
