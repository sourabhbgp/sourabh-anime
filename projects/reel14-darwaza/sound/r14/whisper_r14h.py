"""r14h: Whisper (large-v3-turbo, hi) on EVERY line of the final mp4 vs r14g, to prove no word is lost.

Lines = voiced segments of the voice stem (sound/r14/stems-r14f-voice.wav, flight clock; r14g = flight minus the
57-frame cut at 124.053 s; r14h = r14g + 4.5 s from the S8 gap on, 89.35 s). Each segment (+0.25 s each side) is cut
from the AAC audio of video/r14/darwaza-r14g.mp4 and of the r14h mp4 (decoded), transcribed mono, compared (difflib).
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14/whisper_r14h.py <r14h.mp4>
"""
import difflib, json, subprocess, sys
import numpy as np, soundfile as sf, mlx_whisper
from scipy.signal import resample_poly

SR = 48000
CUT0, CUTN = 124.053, 1.9                       # r14g removed [124.053, 125.953) of the flight clock
GAP_AT, GAP = 89.35, 4.5


def dec(mp4):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-map", "0:a", "-ac", "1", "-ar", str(SR), "-f", "f32le",
                          "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def asr(x):
    r = mlx_whisper.transcribe(resample_poly(x, 1, 3).astype(np.float32),
                               path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="hi", temperature=0.0,
                               condition_on_previous_text=False)
    return r["text"].strip()


v = sf.read("sound/r14/stems-r14f-voice.wav", always_2d=True)[0].mean(1)
h = 480
e = np.array([np.sqrt(np.mean(v[i:i + h] ** 2)) for i in range(0, len(v) - h, h)])
on = 20 * np.log10(e + 1e-12) > -45
segs, i = [], 0
while i < len(on):
    if on[i]:
        j = i
        while j < len(on) and (on[j] or (j + 40 < len(on) and on[j:j + 40].any())):   # gaps < 0.4 s join
            j += 1
        segs.append((i * h / SR, j * h / SR)); i = j
    else:
        i += 1
segs = [(a, b) for a, b in segs if b - a > 0.25]


def to_g(t):
    return t if t < CUT0 else t - CUTN


def to_h(tg):
    return tg if tg < GAP_AT else tg + GAP


G, Hh = dec("video/r14/darwaza-r14g.mp4"), dec(sys.argv[1])
rows = []
for a, b in segs:
    if CUT0 <= a < CUT0 + CUTN:
        continue                                 # inside the removed span (r14g), nothing to compare
    ga, gb = to_g(a) - 0.25, to_g(b) + 0.25
    ha, hb = to_h(to_g(a)) - 0.25, to_h(to_g(b)) + 0.25
    tg = asr(G[int(ga * SR):int(gb * SR)]); th = asr(Hh[int(ha * SR):int(hb * SR)])
    sim = difflib.SequenceMatcher(None, tg, th).ratio()
    rows.append(dict(r14g=[round(ga, 2), round(gb, 2)], r14h=[round(ha, 2), round(hb, 2)], text_r14g=tg, text_r14h=th,
                     sim=round(sim, 3)))
    print(f"{ha:7.2f}-{hb:7.2f} sim {sim:.2f} | {th}", flush=True)
low = [r for r in rows if r["sim"] < 0.9]
json.dump(dict(n_lines=len(rows), n_below_0_9=len(low), min_sim=min(r["sim"] for r in rows), rows=rows),
          open("sound/r14/whisper-r14h.json", "w"), ensure_ascii=False, indent=1)
print("lines", len(rows), "below 0.9:", len(low))
