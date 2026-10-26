# Hair in wind, method B (rank 2): Wan 2.2 image-to-video on Modal from the k1 still (first and last frame = the
# still, so it loops), then ONLY the hair region of the video is put over the still: face, eyes, mouth, body and the
# rest of the frame stay the original drawing. Held drawings: the video is sampled at 10 drawings/s.
# Wan run: lab/anime-video/wan22_i2v.py::main --image wan/still704.png --last wan/still704.png (see wan/wan-raw.json).
# Usage (repo root): .venv-parler/bin/python lab/hair-wind-test/wan_composite.py
import sys, subprocess, tempfile, pathlib, time
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE)); sys.argv = sys.argv[:1]
import wind_v3 as V                                       # layers (hair mask, skull, eyes), to_out, lamp life, C

CROP = (40, 0, 728, 688)                                  # base-frame region sent to Wan (resized to 704x704)
DRAW_FPS = 10

def main():
    t0 = time.time()
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(HERE / "wan/wan-raw.mp4"), "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    vid = np.frombuffer(raw, np.uint8).reshape(-1, 704, 704, 3)
    cw = CROP[2] - CROP[0]
    frames = [np.asarray(Image.fromarray(f).resize((cw, cw), Image.LANCZOS)).astype(np.float32) for f in vid]
    Ly = V.build_layers(); key = Ly["key"]
    full, body = key.frame(None, False, 0); fullb, _ = key.frame(None, True, 0)
    # mask (base coords): where the hair is or can move to; never the eyes or the face below the brows
    m = np.zeros((1344, 768), bool)
    hair = Ly["hair"] | Ly["fringe"]
    out_room = nd.binary_dilation(hair, iterations=22) & ~Ly["face_zone"]
    in_room = nd.binary_dilation(hair, iterations=5) & Ly["face_zone"]
    head = out_room | in_room
    eyes = nd.binary_dilation(key.eyes[1][..., 0] > 0.2, iterations=4)
    ys = np.nonzero(eyes.any(1))[0]
    lower_face = Ly["face_zone"] & (Ly["yy"] > ys.max())
    head &= ~eyes & ~lower_face
    m[V.Y0:V.Y0 + V.N, V.X0:V.X0 + V.N] = head
    m[:, :CROP[0]] = False; m[CROP[3]:] = False
    ma = np.clip(nd.gaussian_filter(m.astype(np.float32), 3) * 1.3, 0, 1)[..., None]
    n = int(V.DUR * V.FPS); tmp = pathlib.Path(tempfile.mkdtemp()); used = []
    for i in range(n):
        t = i / V.FPS
        k = min(int(np.floor(t * DRAW_FPS) / DRAW_FPS * 16), len(frames) - 1)  # 16 fps video, held at 10/s
        blink = -2 <= int(round((t - V.BLINK_T) * V.FPS)) < 2
        base = (fullb if blink else full).copy()
        vf = base.copy(); vf[CROP[1]:CROP[3], CROP[0]:CROP[2]] = frames[k]
        fr = base * (1 - ma) + vf * ma
        if not blink and (not used or used[-1][0] != k): used.append((k, fr.copy()))
        fr = V.lamp_life(fr, t, body)
        V.to_out(fr).save(tmp / f"{i:05d}.png")
    out = HERE / "out/hair-wind-wan.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(V.FPS), "-i", str(tmp / "%05d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", str(out)], check=True)
    thumbs = []
    for j, (k, fr) in enumerate(used):
        c = V.to_out(fr).crop((220, 110, 880, 660)).resize((300, 250), Image.LANCZOS)
        ImageDraw.Draw(c).text((6, 4), f"{j + 1} v{k}", fill=(255, 80, 80)); thumbs.append(c)
    cols = 8; rows = (len(thumbs) + cols - 1) // cols; sheet = Image.new("RGB", (cols * 300, rows * 250), (20, 20, 20))
    for j, th in enumerate(thumbs): sheet.paste(th, ((j % cols) * 300, (j // cols) * 250))
    sheet.save(HERE / "out/drawings-sheet-wan.png")
    # motion: every frame vs frame 0 (character region only, lamp life excluded by using the composites)
    ref = np.asarray(V.to_out(used[0][1])).astype(np.float32); best = (0, 0)
    for k, fr in used:
        c = int((np.abs(np.asarray(V.to_out(fr)).astype(np.float32) - ref).max(2) > 8).sum())
        if c > best[0]: best = (c, k)
    print("max changed px vs first drawing:", best[0], "at video frame", best[1])
    sb = Image.new("RGB", (V.W_OUT * 2 + 20, V.H_OUT), (255, 255, 255))
    sb.paste(V.to_out(used[0][1]), (0, 0)); sb.paste(V.to_out([fr for k, fr in used if k == best[1]][0]), (V.W_OUT + 20, 0))
    sb.save(HERE / "out/calm-vs-peak-wan.png")
    print(f"wrote {out}, {len(used)} drawings, {time.time() - t0:.1f}s")

if __name__ == "__main__":
    main()
