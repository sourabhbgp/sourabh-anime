"""finish: clip-<name>.mp4 (832x464, 16 fps source) -> Real-ESRGAN animevideov3 x2 -> 1080 high, centre crop 1920
-> first 72 source frames played on ones at 24 fps (3.0 s) -> ../../../render/cuts/S1-34-modal.mp4.
Usage: python finish.py <name>"""
import subprocess, sys, pathlib
H = pathlib.Path(__file__).resolve().parent
BIN = pathlib.Path('/Users/sourabh/tools/realesrgan/realesrgan-ncnn-vulkan')
name = sys.argv[1]
src = H / f'clip-{name}.mp4'; fr = H / f'fr-{name}'; hd = H / f'hd-{name}'
fr.mkdir(exist_ok=True); hd.mkdir(exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-frames:v', '72', str(fr / '%04d.png')], check=True)
subprocess.run([str(BIN), '-i', str(fr), '-o', str(hd), '-m', str(BIN.parent / 'models'), '-n', 'realesr-animevideov3',
                '-s', '2', '-f', 'png'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
assert len(list(hd.glob('*.png'))) == 72
out = H.parents[2] / 'render/cuts/S1-34-modal.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', str(hd / '%04d.png'), '-vf',
                'scale=-2:1080:flags=lanczos,crop=1920:1080', '-frames:v', '72', '-c:v', 'libx264', '-preset', 'medium',
                '-crf', '16', '-pix_fmt', 'yuv420p', '-an', str(out)], check=True)
print('wrote', out)
