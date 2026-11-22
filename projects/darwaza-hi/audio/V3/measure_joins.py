"""Measures every scene join of a Darwaza mix from its timing file and stems (no listening by guess):
    python3 measure_joins.py timing.json stems          (v3)
    python3 measure_joins.py timing-v3b.json stems-v3b  (v3b)
Per join: the old scene's last voice and how long the story sounds ring out before the next scene's first sound,
the quiet hold (voice + foley both 35 dB under her speech level), the dissolve, the next scene's first sound and
first voice, and the music across the join (dB 1 s before and after, and its lowest point inside +-0.5 s)."""
import json, subprocess, sys, numpy as np
SR = 48000
TF, SD = sys.argv[1], sys.argv[2]
T = json.load(open(TF)); B = T["beats"]
def load(p):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                     capture_output=True).stdout, np.float32).astype(np.float64)
    return x
v, fx, mu = load(f"{SD}/voice.wav"), load(f"{SD}/sfx.wav"), load(f"{SD}/music.wav")
fr = 480                                                   # 10 ms frames
def envdb(x): n = len(x) // fr * fr; return 20 * np.log10(np.sqrt(np.mean(x[:n].reshape(-1, fr) ** 2, 1)) + 1e-12)
ev, ef, em = envdb(v), envdb(fx), envdb(mu)
spk = np.percentile(ev[ev > ev.max() - 30], 50)            # her speech level (active frames)
act = np.maximum(ev, ef) > spk - 35                        # a story sound (voice or foley) is sounding
def f2t(i): return i * fr / SR
def t2f(t): return int(round(t * SR / fr))
sc = T["scenes"]; lines = T["lines"]
NAMES = ["Hook to S1 (present to past)", "S1 to S2", "S2 to S3a", "S3a to S3b", "S3b to the floor", "the floor to the call",
         "the call to the days", "the days to the sweater"]
DIS = {1: "dissolve1", 2: "dissolve2"}
rows = []
for k in range(1, len(sc)):
    J = sc[k]["start"]; prev, nxt = sc[k - 1]["id"], sc[k]["id"]
    lv = [L for L in lines if L["scene"] == prev]; nv = [L for L in lines if L["scene"] == nxt]
    last_v = max(lv, key=lambda L: L["end"]) if lv else None
    first_v = min(nv, key=lambda L: L["start"]) if nv else None
    # the last story sound of the old scene: walk back from the join to the last active frame, then where it started
    j = t2f(J); i = j
    while i > 0 and not act[i]: i -= 1
    ring_end = f2t(i)
    # the next scene's first story sound after the join (skip the old scene's tail already sounding at J)
    i2 = j
    while i2 < len(act) - 1 and act[i2]: i2 += 1     # the tail of whatever sounds through the cut
    tail_end = f2t(i2)
    i3 = i2
    while i3 < len(act) - 1 and not act[i3]: i3 += 1
    first_new = f2t(i3)
    if act[j]:      # something sounds across the cut: the quiet before it is the gap before the join
        quiet = (ring_end, ring_end)
        a = j
        while a > 0 and act[a]: a -= 1
        b = a
        while b > 0 and not act[b]: b -= 1
        quiet = (f2t(b), f2t(a)); entry = "sounds across the cut"
    else:
        quiet = (ring_end, first_new); entry = ""
    m_b = np.mean(em[t2f(J - 1.0):t2f(J)]); m_a = np.mean(em[t2f(J):t2f(J + 1.0)]); m_min = em[t2f(J - 0.5):t2f(J + 0.5)].min()
    d = B.get(DIS.get(k, ""), None)
    rows.append(dict(join=NAMES[k - 1] if k - 1 < len(NAMES) else f"{prev} to {nxt}", at=J,
                     last_voice=(last_v["end"] if last_v else None), last_voice_txt=(last_v["text"][:28] if last_v else "-"),
                     ring_end=round(ring_end, 2), quiet=(round(quiet[0], 2), round(quiet[1], 2)), quiet_len=round(quiet[1] - quiet[0], 2),
                     first_new=round(first_new, 2) if not act[j] else None, entry=entry,
                     first_voice=(first_v["start"] if first_v else None), first_voice_txt=(first_v["text"][:28] if first_v else "-"),
                     dissolve=(round(d[1] - d[0], 2) if d else None), music=(round(m_b - spk, 1), round(m_a - spk, 1), round(m_min - spk, 1))))
print(f"{TF}: length {T['length']:.2f} s, her speech level {spk:.1f} dBFS (music given against it)")
for r in rows:
    lv = f"{r['last_voice']:.2f} ({r['at'] - r['last_voice']:+.2f} before)" if r["last_voice"] is not None else "-"
    fv = f"{r['first_voice']:.2f} ({r['first_voice'] - r['at']:+.2f} after)" if r["first_voice"] is not None else "-"
    print(f"- {r['join']} at {r['at']:.2f}: last voice ends {lv}; quiet hold {r['quiet_len']:.2f} s {r['quiet']}"
          f"{' ' + r['entry'] if r['entry'] else ''}; next first sound {r['first_new']}; first voice {fv};"
          f" dissolve {r['dissolve']}; music {r['music'][0]} / {r['music'][1]} dB (lowest {r['music'][2]})")
json.dump(rows, open(TF.replace(".json", "") + "-joins.json", "w"), indent=1)
