"""16:9 background for a part 1 9:16 panel: the local model draws ONLY the two sides; the original panel is pasted back
in the centre (so her figure and face are part 1's own pixels), then Real-ESRGAN x2 to 1920x1080.
In the film the crisp original panel is laid over the centre again, so only the sides come from this image.
Usage: widen_bg.py <panel.png> <out.png> "<what is beside the frame>" [seed]"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageFilter

src, out, scene = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
seed = sys.argv[4] if len(sys.argv) > 4 else "11"
W, H = 1344, 768
p = Image.open(src).convert("RGB")
p = p.resize((round(p.width * H / p.height), H), Image.LANCZOS)
x0 = (W - p.width) // 2
pad = Image.new("RGB", (W, H), (128, 128, 128))
pad.paste(p, (x0, 0))
tmp, raw = out.with_name(out.stem + "-pad.png"), out.with_name(out.stem + "-raw.png")
pad.save(tmp)
raw.unlink(missing_ok=True)
prompt = ("Extend this picture to a wide 16:9 frame. The flat grey areas on the left and right are empty: fill them by "
          f"continuing the same scene naturally: {scene}. Keep the centre picture exactly as it is, same people, same pose, "
          "same objects, same warm evening light, same clean anime cel-shaded style. No grey bars, no borders, no text, "
          "no extra people.")
subprocess.run(["mflux-generate-flux2-edit", "--model", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model",
                "flux2-klein-4b", "--low-ram", "--steps", "4", "--image-paths", str(tmp.resolve()), "--prompt", prompt,
                "--width", str(W), "--height", str(H), "--seed", seed, "--output", str(raw)], check=True, capture_output=True)
g = Image.open(raw).convert("RGB").resize((W, H), Image.LANCZOS)
m = Image.new("L", (W, H), 0)
m.paste(255, (x0 + 12, 0, x0 + p.width - 12, H))
m = m.filter(ImageFilter.GaussianBlur(7))
g.paste(p.resize(p.size), (x0, 0), m.crop((x0, 0, x0 + p.width, H)))
up = out.with_name(out.stem + "-up.png")
mid = out.with_name(out.stem + "-mid.png")
g.save(mid)
subprocess.run([str(Path.home() / "tools/realesrgan/realesrgan-ncnn-vulkan"), "-i", str(mid), "-o", str(up), "-m",
                str(Path.home() / "tools/realesrgan/models"), "-n", "realesr-animevideov3", "-s", "2"], check=True, capture_output=True)
Image.open(up).resize((1920, 1080), Image.LANCZOS).save(out)
for f in (tmp, up, mid, raw):
    f.unlink(missing_ok=True)
print(out)
