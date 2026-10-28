"""mkmp4.py prefix out.mp4 'idx:frames,idx:frames,...' [loops] -> 24 fps H.264 via ffmpeg concat."""
import sys, subprocess, os
pre, out, seq = sys.argv[1], sys.argv[2], sys.argv[3]
loops = int(sys.argv[4]) if len(sys.argv) > 4 else 2
lst = out + ".txt"
with open(lst, "w") as f:
    for _ in range(loops):
        for item in seq.split(","):
            i, n = item.split(":")
            f.write(f"file '{pre}{int(i):04d}.png'\nduration {int(n)/24:.6f}\n")
    f.write(f"file '{pre}{int(seq.split(',')[0].split(':')[0]):04d}.png'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-vf", "fps=24,scale=trunc(iw/2)*2:trunc(ih/2)*2,format=yuv420p", "-c:v", "libx264", "-crf", "18", out], check=True)
os.remove(lst)
print("wrote", out)
