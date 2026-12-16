"""Reel 16 scene 1 round 3: only the boy's last line changes ("Papa... kisi ko dena mat."). Run from sound/s1:
uv run --no-project --python 3.12 --with numpy,scipy,soundfile,pyloudnorm python mix_s1_r3.py
Rebuilds the round 2 mix (mix_s1_r2.py, untouched), swaps that one line before the limiter at the same gain, room and place, then lays ONLY the window
IN to OUT (film time) into the real s1-r2.wav. Everything outside the window is copied from s1-r2.wav, sample for sample."""
src = open("mix_s1_r2.py").read(); exec(src[:src.index("assert len(cut) == NE")])
IN, OUT = 25.50, 28.46                                     # from just before his old breath to just before the pat (28.47)
# take: (file start, file end, film time) for "Papa..." and for "kisi ko dena mat." The first sound lands on 25.85 and 26.95.
TAKES = {"1": ("r3-beta-4.mp3", [(1.80, 2.68, 25.79), (3.22, 4.36, 26.88)]),
         "2": ("r3-beta-5.mp3", [(1.91, 2.75, 25.79), (2.97, 4.17, 26.88)]),
         "3": ("r3-beta-6.mp3", [(3.63, 4.32, 25.79), (4.50, 5.80, 26.88)])}
r2, _ = sf.read("s1-r2.wav", dtype="int32"); r2h, _ = sf.read("hook-plus-s1-r2.wav", dtype="int32")
q24 = lambda x: np.round(np.clip(x, -1, 1 - 2 ** -23) * 2 ** 23).astype(np.int64) * 256
D = np.abs(q24(cut) - r2) / 2 ** 31; print("rebuilt round 2 against the file, largest difference", D.max())
old = pan(room(last, -19), .08) * db(g); smp = lambda t: int(round((t - T0) * SR)); a, b = smp(IN), smp(OUT); n = int(.01 * SR)
k = np.zeros(NE); k[a:b] = 1; k[a:a + n] = np.linspace(0, 1, n); k[b - n:b] = np.linspace(1, 0, n); k = k[:, None]
lev = lambda x: round(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9), 1)
for lab, (f, parts) in TAKES.items():
    ln = pan(room(say(f, parts, -1), -19), .08) * db(g); new = limit(mix - old + ln)[:NE]
    print(lab, f, "line LUFS old/new", round(lufs(old[a:b]), 1), round(lufs(ln[a:b]), 1), "| room tail after OUT, old/new", lev(old[b:b + 4800]), lev(ln[b:b + 4800]), "room there", lev((st["hall"] + st["street"])[b:b + 4800]),
          "| limiter change just outside", np.abs(new[a - 4800:a] - cut[a - 4800:a]).max().round(6), np.abs((new - ln[:NE] + old[:NE] - cut)[b:b + 4800]).max().round(6))
    y = r2.astype(np.int64).copy(); y[a:b] = (np.round((r2 * (1 - k) / 256 + q24(new) * k / 256)) * 256).astype(np.int64)[a:b]; y = y.astype(np.int32)
    sf.write(f"last-r3-{lab}.wav", y[smp(20.40):], SR, subtype="PCM_24")              # about the last 9 s, from "haan?"
    os.makedirs("stems-r3", exist_ok=True); sf.write(f"stems-r3/last-{lab}.wav", ln, SR, subtype="PCM_24")
    if lab == "1": sf.write("s1-r3.wav", y, SR, subtype="PCM_24"); sf.write("hook-plus-s1-r3.wav", np.vstack([r2h[:4 * SR], y]), SR, subtype="PCM_24")
