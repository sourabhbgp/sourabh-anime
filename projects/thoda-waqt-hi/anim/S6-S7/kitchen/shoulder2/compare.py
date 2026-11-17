"""shoulder2 compare through the REAL builder on v5's clock (worker shoulder2, 2026-11-18).
left = S6S7-v5.mp4 itself (the approved file), right = build_s6s7.py --v5 with shoulder2/hook.py in place of gif2/hook.py
(nothing else differs: same clock, camera, layers, audio v7). Kitchen window on v5's clock: 7.19 .. 10.79 (v3 9.0 .. 12.6).
  PY compare.py            -> compare.mp4 (1080x960, v5 | new, sound, 3 passes), compare-phone.mp4, compare-zoom.mp4
                              (his upper body 2x), work/right/*.png, work/left/*.png, check.json
PY = repo .venv-parler; run under anim/RENDER.lock (the script takes and frees it)."""
import sys, json, subprocess, time, importlib.util, datetime
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
S67 = HERE.parents[1]
LOCK = S67.parent / "RENDER.lock"
A, B_ = 6.90, 11.30                       # v5 clock
STILL = [a for a in sys.argv[1:] if a.replace(".", "").isdigit()]

def main():
    sys.argv = ["build_s6s7.py", "--v5", "--moves", "walk,kitchen", "--tag", "v5"]
    sys.path.insert(0, str(S67))
    import build_s6s7 as B
    sys.path.insert(0, str(S67 / "moves"))
    import hook
    import os
    HK = (HERE.parent / "gif2") if os.environ.get("HOOK") == "gif2" else HERE      # HOOK=gif2: v5 itself (stills only, for checks)
    sp = importlib.util.spec_from_file_location("kshoulder2_hook", HK / "hook.py")
    k2 = importlib.util.module_from_spec(sp); sp.loader.exec_module(k2)
    T = dict(k2.install(B, only=["kitchen"]))
    T.update(hook.install(B, only=["walk"]))
    if B.V4 and "walk" in T:
        B.walk_v4(T)
    B.make_charts()
    fps, T0 = 24, B.T0
    i0, i1 = int(round((A - T0) * fps)), int(round((B_ - T0) * fps))
    if STILL:
        for v in STILL:
            Image.fromarray(B.frame(float(v))).save(HERE / "work" / f"still_{float(v):.2f}{'-v5' if HK != HERE else ''}.png")
        return
    (HERE / "work" / "right").mkdir(parents=True, exist_ok=True); (HERE / "work" / "left").mkdir(exist_ok=True)
    for d in ("right", "left"):
        for p in (HERE / "work" / d).glob("*.png"): p.unlink()
    # left: the approved file's own frames
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(S67 / "S6S7-v5.mp4"), "-vf", f"select=between(n\\,{i0}\\,{i1 - 1})",
                    "-vsync", "0", "-start_number", str(i0), str(HERE / "work" / "left" / "%04d.png")], check=True)
    chk = {}
    for i in range(i0, i1):
        R = B.frame(T0 + i / fps)
        Image.fromarray(R).save(HERE / "work" / "right" / f"{i:04d}.png")
        Lf = np.asarray(Image.open(HERE / "work" / "left" / f"{i:04d}.png").convert("RGB"), np.float32)
        chk[i] = round(float(np.abs(Lf - R).mean()), 3)
        if (i - i0) % 24 == 0: print("frame", i, chk[i], flush=True)
    (HERE / "check.json").write_text(json.dumps({"note": "mean abs difference per file frame, new vs S6S7-v5.mp4 (decoded): "
        "about 0.3-0.6 = the same picture through x264; larger = a redrawn drawing on screen", "T0": T0, "fps": fps,
        "v5_clock_window": [A, B_], "file_frames": [i0, i1], "diff": chk}, indent=1))
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 22)
    n = i1 - i0
    def enc(path, w, h):
        return subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(fps),
                                 "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "12", "-pix_fmt", "yuv420p", str(path)],
                                stdin=subprocess.PIPE)
    raw, rawz = HERE / "work" / "sbs.mp4", HERE / "work" / "sbs-zoom.mp4"
    e1, e2 = enc(raw, 1080, 960), enc(rawz, 1080, 960)
    ZB = (60, 560, 600, 1520)             # his upper body in the 1080x1920 frame (540x960 box = shown 1:1 per side)
    for i in range(i0, i1):
        Lf = Image.open(HERE / "work" / "left" / f"{i:04d}.png").convert("RGB"); R = Image.open(HERE / "work" / "right" / f"{i:04d}.png")
        for e, fn in ((e1, lambda im: im.resize((540, 960), Image.LANCZOS)), (e2, lambda im: im.crop(ZB))):
            im = Image.new("RGB", (1080, 960))
            for k, (F, txt) in enumerate(((Lf, "v5 (approved)"), (R, "new: one shared shoulder"))):
                im.paste(fn(F), (k * 540, 0)); d = ImageDraw.Draw(im)
                bb = d.textbbox((k * 540 + 12, 10), txt, font=font)
                d.rectangle((bb[0] - 6, bb[1] - 4, bb[2] + 6, bb[3] + 4), fill=(0, 0, 0)); d.text((k * 540 + 12, 10), txt, fill=(255, 255, 255), font=font)
                d.text((k * 540 + 12, 960 - 34), f"{T0 + i / fps:5.2f}s", fill=(255, 255, 255), font=font)
            e.stdin.write(np.asarray(im).tobytes())
    for e in (e1, e2): e.stdin.close(); e.wait()
    fa, dur = A - T0, n / fps
    for src, out, scale in ((raw, "compare.mp4", ""), (raw, "compare-phone.mp4", "scale=808:720:flags=lanczos,"), (rawz, "compare-zoom.mp4", "")):
        fc = (f"[0:v]{scale}loop=loop=2:size={n}:start=0[v];"
              f"[1:a]atrim={fa}:{fa + dur},asetpts=PTS-STARTPTS,aloop=loop=2:size={int(round(dur * 48000))}[au]")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-i", str(B.AUDIO), "-filter_complex", fc, "-map", "[v]", "-map", "[au]",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-r", str(fps),
                        "-movflags", "+faststart", str(HERE / out)], check=True)
    raw.unlink(); rawz.unlink()
    print("ok", n, "frames")

if __name__ == "__main__":
    (HERE / "work").mkdir(exist_ok=True)
    while LOCK.exists():
        time.sleep(15)
    LOCK.write_text(f"shoulder2 kitchen compare {datetime.datetime.now():%H:%M}\n")
    try:
        main()
    finally:
        LOCK.unlink(missing_ok=True)
