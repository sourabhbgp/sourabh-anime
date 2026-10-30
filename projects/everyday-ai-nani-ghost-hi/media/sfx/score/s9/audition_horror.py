"""Horror music catalogue (Sourabh: one or two horror tracks for the reel; Nu Flute stays the happy one) + each one
auditioned under S9 (Nani on his bed unzipping the bag, his two "Nani...?"): in after the black (113.6, 2 s fade),
-30 rising to -24 LUFS, ducked up to 6 dB under his whispers, HARD cut at 122.50 just before her snap and laugh.
Picture: out/full-v3d-picture.mp4 112.7 to 128.0 (S9 unchanged since). Audio base: out/full-audio-v4.wav.
Writes out/music-horror/<track>-raw.mp3 (25 s sample), <track>-s9.mp4, index.html.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/media/sfx/score/s9/audition_horror.py
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d, uniform_filter1d

H = Path(__file__).resolve().parent
P = H.parents[3]
sys.path.insert(0, str(P / "media/voice/s5"))
from mix_s5 import lufs  # noqa: E402

O = P / "out/music-horror"
SR, T0, T = 48000, 112.7, 15.3
IN, CUT = 113.6 - T0, 122.50 - T0
M2, M4 = H.parent / "m2/src", H.parent / "m4/src"
# name, file dir, offset (a good dark section), one-line character, used where now
TR = [("Unseen Horrors", M2, 0, "classic horror score, low and tense", "M2 steps (MORE)"),
      ("Long Note Four", M2, 12, "slow lonely piano into dread", "M3 the call"),
      ("Gathering Darkness", M2, 20, "pulsing dread", "M4 peeks (MORE)"),
      ("Echoes of Time", M2, 0, "dark eerie ambient", ""),
      ("Darkest Child", M2, 0, "creepy lullaby, harp and bells", ""),
      ("Lightless Dawn", M2, 30, "dark ambient, slow tick", ""),
      ("Dark Times", M2, 0, "sad, heavy theme", ""),
      ("Oppressive Gloom", M2, 15, "heavy orchestral gloom", ""),
      ("Ossuary 6 - Air", M2, 15, "cold airy drone", ""),
      ("Penumbra", M4, 30, "dark horror score, building", ""),
      ("The Descent", M4, 0, "orchestral horror theme", ""),
      ("Giant Wyrm", M4, 20, "deep gongs and rumble", ""),
      ("Darkness is Coming", M4, 0, "throbbing low pulse", "")]


def dec(f, ss=0.0, t=None):
    a = ["ffmpeg", "-v", "error", "-ss", str(ss)] + (["-t", str(t)] if t else []) + ["-i", str(f), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)


def run(a):
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error"] + a, check=True)


O.mkdir(exist_ok=True)
pic = O / "_pic.mp4"
if not pic.exists():
    run(["-ss", str(T0), "-t", str(T), "-i", str(P / "out/full-v3d-picture.mp4"), "-vf", "scale=540:-2", "-c:v", "libx264", "-crf", "22",
         "-preset", "veryfast", "-an", str(pic)])
scene = dec(P / "out/full-audio-v4.wav", T0, T)
n = len(scene)
edb = 20 * np.log10(uniform_filter1d(maximum_filter1d(np.abs(scene).mean(1), int(0.25 * SR)), int(0.5 * SR)) + 1e-9)
L = int((CUT - IN) * SR)
cards = []
run(["-i", str(pic), "-ss", str(T0), "-t", str(T), "-i", str(P / "out/full-audio-v4.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
     "-c:a", "aac", "-b:a", "192k", "-shortest", str(O / "now-s9.mp4")])
for name, d, off, desc, used in TR:
    k = name.lower().replace(" ", "-")
    run(["-ss", str(off), "-t", "25", "-i", str(d / f"{name}.mp3"), "-af", "afade=t=in:d=0.5,afade=t=out:st=23:d=2", "-b:a", "160k", str(O / f"{k}-raw.mp3")])
    m = dec(d / f"{name}.mp3", off, CUT - IN + 1)[:L]
    m = m * 10 ** ((-29.0 - lufs(m.mean(1))) / 20)
    g = 10 ** (np.linspace(-30.0, -24.0, L) / 20) / 10 ** (-29.0 / 20)
    g[:int(2 * SR)] *= np.linspace(0, 1, int(2 * SR)) ** 2
    g[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))
    i0 = int(IN * SR)
    g *= 10 ** (-6.0 * np.clip((edb[i0:i0 + L] + 24) / 10, 0, 1) / 20)
    mix = scene.copy()
    mix[i0:i0 + L] += m * g[:, None]
    mix *= min(1.0, 0.89 / np.abs(mix).max())
    wavfile.write(O / "_a.wav", SR, mix.astype(np.float32))
    run(["-i", str(pic), "-i", str(O / "_a.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
         str(O / f"{k}-s9.mp4")])
    cards.append(f'<div class="c"><h2>{name}</h2><p class="s">{desc}{" &middot; <b>now: " + used + "</b>" if used else ""}</p>'
                 f'<p class="l">Sample</p><audio controls preload="none" src="{k}-raw.mp3"></audio>'
                 f'<p class="l">Under S9 (Nani unzipping the bag)</p><video controls preload="none" src="{k}-s9.mp4"></video></div>')
    print(k)
(O / "_a.wav").unlink()
(O / "index.html").write_text(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Horror music</title>
<style>body{{font:16px system-ui;background:#111;color:#eee;max-width:1200px;margin:24px auto;padding:0 16px}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px}}.c{{background:#1c1c1c;padding:10px;border-radius:8px}}
video,audio{{width:100%}}h2{{font-size:17px;margin:4px 0}}p.s{{color:#aaa;font-size:14px;margin:4px 0}}p.l{{font-size:13px;color:#ccc;margin:8px 0 2px}}</style></head><body>
<h1>Horror music: pick one or two for the whole reel</h1>
<p>Happy music stays Nu Flute. Each card: a 25 s sample of the track, and the track under S9 (1:53 to 2:08: Nani unzipping the bag on his bed, his two "Nani...?"). In S9 the music fades in after the black, stays low under his whispers and cuts dead just before her snap and laugh. All Kevin MacLeod, CC BY 4.0.</p>
<div class="g"><div class="c"><h2>S9 now (no music)</h2><p class="s">for comparison</p><video controls preload="none" src="now-s9.mp4"></video></div>
{''.join(cards)}</div></body></html>""")
