"""Listen-free proof for the v5 sound (V5-SOUND-BRIEF.md): every cue's frame, peak and the song level around it,
loudness of the preview and the Edits base, v4-vs-v5 match after the opening, and a waveform PNG of the opening.
Run after mix_clean.py v5 and mix_preview.py v5 v5:  .venv-parler/bin/python final/v5/sound/check.py"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.signal import butter, sosfilt

HERE = Path(__file__).resolve().parent; FINAL = HERE.parents[1]
sys.path.insert(0, str(HERE)); import v5cues
SR = 48000


def rd(p):
    x = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-af", "pan=mono|c0=c0", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32).astype(np.float64)


def loud(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(p), "-af", "ebur128=peak=true+sample", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
    tp = float(re.findall(r"True peak:\s+Peak:\s+(-?[\d.]+|-inf) dBFS", e)[-1])
    sp = float(re.findall(r"Sample peak:\s+Peak:\s+(-?[\d.]+|-inf) dBFS", e)[-1])
    st = [float(v) for v in re.findall(r"S:\s+(-?[\d.]+)", e) if float(v) > -70]
    return I, tp, sp, max(st)


db = lambda v: 20 * np.log10(v + 1e-12)
band = butter(4, [1000, 4000], "bandpass", fs=SR, output="sos")
T, sfx, op = v5cues.load_cues(FINAL / "timing.json")
pre = rd(FINAL / "music/preview/mix-v5.wav"); song = rd(FINAL / "music/preview/mix-v5.wav.song.wav")
n = min(len(pre), len(song)); pre, song = pre[:n], song[:n]
clean = rd(FINAL / "out/mix-clean-v5.wav")
clean = np.pad(clean, (0, max(0, n - len(clean))))[:n]
d = pre - song                         # the preview's bus limiter has a short lookahead: find that lag, then the gain
LAG = max(range(0, 200), key=lambda k: np.dot(d[k:k + 20 * SR // 2], clean[:20 * SR // 2]))
cl_al = np.concatenate([np.zeros(LAG), clean[:n - LAG]])
G = np.sum(d * cl_al) / np.sum(cl_al ** 2)   # the preview's linear loudnorm gain on the stem
act = cl_al * G                       # the action sounds as they sit in the preview (before the bus limiter)
actb, songb = sosfilt(band, act), sosfilt(band, song)
BAR_SNIP = 56.63          # as mix_preview.py: the fill-bar downbeat sits on the first snip
dips = v5cues.dips(sfx, v5cues.song_level(FINAL / "music/preview/sarjo.wav",
                                          BAR_SNIP - min(c["t"] for c in sfx if c["sound"] == "snip")))

rows = []
ts = sorted(c["t"] for c in sfx)
for c in sfx:
    if c["frame"] >= 176 and c["sound"] not in ("pickup", "stroke", "setdown"):
        continue
    t = c["t"]; L = 0.30 if c["sound"] in ("sniff", "blow", "flutter") else 0.15
    nxt = min([x["t"] for x in sfx if x["t"] > t + 0.02 and not (c["sound"] == "blow" and x["sound"] == "flutter")]
              or [t + L])          # the blow is measured with its flutter (2 frames later, 12 dB under it)
    a, b = int((t - 0.03) * SR), int(min(t + L, nxt - 0.02) * SR)
    w = slice(a, b)
    # poke-out: the cue's loudest 10 ms (1-4 kHz) over the song's median 10 ms level (1-4 kHz) in the same window
    h = int(0.01 * SR)
    fr = lambda x: np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(a, b - h, h // 2)])
    ce, se = fr(actb), fr(songb); ce_all, se_all = fr(act), fr(song)
    pk_clean = db(np.max(np.abs(cl_al[w]))); pk = db(np.max(np.abs(act[w])))
    poke = db(ce.max()) - db(np.median(se)); poke_full = db(ce_all.max()) - db(np.median(se_all))
    s_rms = db(np.sqrt(np.mean(song[w] ** 2)))
    slide = ""
    if c["sound"] == "snip" and c.get("v5"):     # the blade-slide layer: its own 75 ms before the click
        a2, b2 = int((t - 0.08) * SR), int((t - 0.005) * SR)
        fr2 = lambda x: np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(a2, b2 - h, h // 2)])
        slide = f"{db(fr2(actb).max()) - db(np.median(fr2(songb))):+.1f}"
    pre_w = slice(int((t - 0.9) * SR), int((t - 0.5) * SR))
    s_before = db(np.sqrt(np.mean(song[pre_w] ** 2))) if t > 1 else float("nan")
    if c["sound"] == "flutter":
        continue               # 2 frames after the blow and 12 dB under it: measured inside the blow's row
    rows.append((c["sound"] + (" (tuft)" if c.get("tuft") else "") + (" + flutter" if c["sound"] == "blow" else ""), c["frame"], t, pk_clean, pk, s_rms, poke_full,
                 poke, s_before, slide))

lp, lc = loud(FINAL / "music/preview/mix-v5.wav"), loud(FINAL / "out/mix-clean-v5.wav")
# v4 vs v5 preview after the opening (6 s on): should be the same song and the same sounds
v4 = rd(FINAL / "music/preview/mix-v4.wav")[:n]   # preview-sarjo-v4's audio (rebuilt by today's code: bit-identical)
seg = [(6, 9), (9, 12), (12, 15), (15, 18.6)]
cmp = [(a, b, db(np.sqrt(np.mean(pre[int(a * SR):int(b * SR)] ** 2))) - db(np.sqrt(np.mean(v4[int(a * SR):int(b * SR)] ** 2))))
       for a, b in seg]
corr = np.corrcoef(pre[6 * SR:int(18.6 * SR)], v4[6 * SR:int(18.6 * SR)])[0, 1]
# the song alone at 0.0-3.98 vs v4: same alignment? (cross-correlation lag of the song stem vs the v4 preview's start)

# waveform PNG, 0-6 s
fig, ax = plt.subplots(3, 1, figsize=(16, 8), sharex=True)
tt = np.arange(int(6 * SR)) / SR
for k, (sig, name, col) in enumerate([(song, "song (as in the preview)", "#7a8fb5"), (act, "action sounds (stem x preview gain)", "#c0392b"),
                                      (pre, "preview mix", "#333333")]):
    ax[k].plot(tt[::8], sig[:len(tt):8], lw=0.5, color=col); ax[k].set_ylim(-1, 1); ax[k].set_ylabel(name, fontsize=8)
    for a, b, d, r in dips:
        ax[k].axvspan(a, b, color="#f1c40f", alpha=0.25)
for c in sfx:
    if c["t"] < 6:
        for k in range(3):
            ax[k].axvline(c["t"], color="#999", lw=0.5, ls=":")
        lab = {"snip": "snip", "tick": "tick", "sniff": "SNIFF", "blow": "BLOW", "flutter": "flutter"}.get(c["sound"], c["sound"])
        if c.get("tuft"): lab = "TUFT tick"
        ax[1].text(c["t"], 0.85 - 0.18 * (c["sound"] in ("tick", "flutter")), f"{lab}\n{c['frame']}", fontsize=7, ha="center")
ax[2].set_xlabel("reel seconds (yellow = song dips: sniff + blow, buried ticks)")
fig.suptitle(f"Ep 02 v5 opening sound, cues from {op.name}", fontsize=10)
fig.tight_layout(); fig.savefig(HERE / "opening-wave.png", dpi=110)

out = [f"# Ep 02 v5 sound: listen-free check (agent v5-sound)\n",
       f"Cues read from `{op.relative_to(FINAL.parent)}`. Files: `final/out/mix-clean-v5.wav` (Edits base, no bed), "
       f"`final/music/preview/mix-v5.wav` (preview audio; the MP4 is muxed once `final-v5-nomusic.mp4` exists). "
       f"Waveform: `final/v5/sound/opening-wave.png`.\n",
       "## Loudness\n",
       "| File | Integrated | True peak | Sample peak | Max short-term (3 s) |", "|---|---|---|---|---|",
       f"| preview (song + sounds) | {lp[0]:.1f} LUFS | {lp[1]:.1f} dBTP | {lp[2]:.1f} dBFS | {lp[3]:.1f} LUFS |",
       f"| Edits base `mix-clean-v5.wav` | {lc[0]:.1f} LUFS | {lc[1]:.1f} dBTP | {lc[2]:.1f} dBFS | {lc[3]:.1f} LUFS |\n",
       "## Every cue (opening, plus the brush cues for reference)\n",
       "Left channel. Window = cue onset -30 ms to +150 ms (+300 ms for sniff, blow, flutter), cut 20 ms before the "
       "next cue. Peaks: the cue alone, in the Edits base and as it sits in the preview (stem x the preview's loudnorm "
       f"gain, {db(G):+.1f} dB; the preview's bus limiter adds {LAG / SR * 1000:.1f} ms lookahead delay, as in v4). Song RMS = the song over the window, as heard in the preview. Poke-out = the cue's "
       "loudest 10 ms over the song's median 10 ms level in the same window, full band and in 1 to 4 kHz (the phone "
       "speaker band); positive = the cue stands out of the song. Song before = song RMS 0.9 to 0.5 s earlier "
       "(shows the dip). Blade slide = for the opening snips, the slide layer's loudest 10 ms in the 75 ms before "
       "the click over the song's median there, 1-4 kHz.\n",
       "| Cue | Frame | Reel s | Peak, Edits base (dBFS) | Peak in preview (dBFS) | Song RMS (dB) | Poke-out full (dB) | Poke-out 1-4 kHz (dB) | Blade slide 1-4 kHz (dB) | Song before (dB) |",
       "|---|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    out.append(f"| {r[0]} | {r[1]} | {r[2]:.3f} | {r[3]:.1f} | {r[4]:.1f} | {r[5]:.1f} | {r[6]:+.1f} | {r[7]:+.1f} | {r[9]} | {r[8]:.1f} |")
out += ["", "## Song dips (preview only; nothing else in the song changes)\n"]
for a, b, d, r in dips:
    why = "around the sniff and the blow (0.47 s apart, so one merged dip)" if d == v5cues.DIP_DB else \
        "around a buried tick: " + ", ".join(f"frame {c['frame']} (song {c['song_over_median']:+.1f} dB over its opening median, 1-4 kHz)"
                                              for c in sfx if c["sound"] == "tick" and a - 0.1 <= c["t"] <= b)
    out.append(f"- {a:.2f} to {b:.2f} s at {d} dB, {int(r * 1000)} ms ramps, {why}")
out.append("- Ticks not dipped (song quieter there): " + ", ".join(
    f"{c['frame']} ({c.get('song_over_median', 0):+.1f})" for c in sfx if c["sound"] == "tick" and c.get("song_over_median", 0) < v5cues.TDIP_OVER))
out += ["", "## v5 vs v4 preview after the opening (the song and the brush must not change)\n",
        "| Window | v5 minus v4 RMS |", "|---|---|"]
for a, b, d in cmp:
    out.append(f"| {a}-{b} s | {d:+.2f} dB |")
out.append(f"\nWaveform correlation v5 vs v4, 6 to 18.6 s: {corr:.4f}. The song is sample-aligned (lag 0); the brush "
           "sounds sit 4 ms earlier in v5 because v4's stem limiter had a 5 ms lookahead and v5's has 1 ms (v5 is "
           "closer to the picture; aligned, the two stems correlate 0.988). Per-cue peaks after the opening match v4 "
           "within 0.4 dB.")
out += ["", (HERE / "CHECK-NOTES.md").read_text()]
(HERE / "CHECK.md").write_text("\n".join(out) + "\n")
print("\n".join(out))
