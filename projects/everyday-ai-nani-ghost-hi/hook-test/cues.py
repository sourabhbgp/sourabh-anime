"""One timing source for picture AND sound of the hook test (HOOK-TEST.md timeline).

render_hook.py and mix_hook.py both import this. Run it to print the cue table and write cues.json:
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/cues.py
"""
import json
import wave
from pathlib import Path

P = Path(__file__).resolve().parents[1]
FPS = 30
LABEL = 1.0  # "Version A" / "Version B" card before each version (comparison file only)
# v4.1 (Sourabh, 2026-10-26): ONE version, her only line is a whispered "Beta..." (no label cards)
VERSIONS = [
    ("beta", "media/voice/hook/ghost-beta.wav", None),
]
WORD_END = 0.82  # "Beta..." ends here in ghost-beta.wav; the rain and dread bed cut right after it
# the ending: her low malicious laugh three times, going away (Sourabh 2026-10-26). One constant: he picks the take.
LAUGH = "media/sfx/hook-v2/laugh/laugh-3b-triple.wav"  # Sourabh's pick (CC0): three laughs back to back, each quieter and farther
# v5 lightning flicker patterns (fraction of the lit picture per frame; above 1 = overexposed toward white),
# from the taste review; each strike then holds the position's own dark frame
# v7.1 (Sourabh: the flashes looked like a floodlight): the peak is a cold blue brightening of the drawn light, at
# most 1.1x; only the close strike gets one brief brighter frame
FAR = [1.1, 0.2, 0.9, 0.45, 0.30, 0.20, 0.14]                     # 2 pulses
MID = [1.1, 0.2, 0.9, 0.1, 0.6, 0.45, 0.30, 0.20, 0.14]           # 3 pulses
CLOSE = [1.3, 0.75, 0.35, 0.15, 0.55, 0.25, 0.12, 0.40, 0.20, 0.14]  # 1 brief brighter frame + 2 aftershocks


def wav_dur(path):
    with wave.open(str(P / path)) as w:
        return w.getnframes() / w.getframerate()


def fr(t):
    """snap a time to the frame grid so picture cuts and sound cues share one clock"""
    return int(t * FPS + 0.5 + 1e-9) / FPS


def version_cues(voice):
    """v8 (coordinator + Sourabh, 2026-10-26): full screen the whole time. Lightning in the room (H1, H2, H3), she leaves
    in the dark, the dark empty room, then her fingers round the LEFT edge of the screen (J1, J2, J3: the screen's edge is
    the viewer's phone), her face peeks (J4), "Beta...", silence, the rush onto her eye, the hit, black, the laugh,
    the rewind, "3 din pehle..." """
    line_len = wav_dur(voice)

    def n(pat):
        return len(pat) / FPS
    c = {"dark": 0.0}
    c["s1"] = 1.0                             # v9.2 (Sourabh): 1 s of the dark empty room, then strike 1 shows her (H1)
    # v9.6 (Sourabh 2026-10-27): between strike 1 and strike 2 the thunder roars twice, the first as before, the
    # second stronger; she stays in her dark frame (the slow push) through both
    # v9.9 (Sourabh 2026-10-27: "thunder is little fast, not enough time to thunder"): each crack's roll rumbles out
    # (down about 18 to 20 dB) before the next flash: strikes 1.5, 1.4, 1.4 s apart (were 0.9, 0.8, 0.7)
    c["r2"] = c["s1"] + 1.5                   # the second, stronger roar, on its own flash (E1)
    c["s2"] = c["r2"] + 1.4                   # mid (H2)
    c["s3"] = c["s2"] + 1.4                   # close (H3)
    c["leave"] = c["s3"] + n(CLOSE) + 0.45    # v9.9: +0.3 s in H3's dark frame so the close roll gets about 1.4 s
    c["leave_end"] = c["leave"] + 0.3
    # v9.5 (Sourabh 2026-10-27: 3 to 6 s, the hold and the peek, took too long; 1.5 to 2 s): the dark empty room 0.3 s,
    # the grab on threes (K1 to K5 three frames each), short holds (K5 0.12, K6 0.15, K7 0.12, K8 0.2), P1 and P2 three
    # frames each. Dark room to the eye: 2.47 s -> 1.49 s.
    c["j1"] = c["leave_end"] + 0.3            # the dark empty room (slow push, near silence)
    c["k2"] = c["j1"] + 3 / FPS
    c["k3"] = c["k2"] + 3 / FPS
    c["k4"] = c["k3"] + 3 / FPS
    c["k5"] = c["k4"] + 3 / FPS
    c["k6"] = c["k5"] + 0.12
    c["k7"] = c["k6"] + 0.15
    c["k8"] = c["k7"] + 0.12
    c["j4"] = c["k8"] + 0.2                   # P1
    c["p2"] = c["j4"] + 3 / FPS
    c["peek"] = c["p2"] + 3 / FPS             # P3: the eye, the lightning pulses
    c["p4"] = c["peek"] + 0.5
    c["line"] = c["peek"] + 0.3               # "Beta..." 0.3 s after the eye
    c = {k: fr(v) for k, v in c.items()}
    c["line_end"] = fr(c["line"] + min(line_len, WORD_END + 0.05))
    c["rush"] = fr(c["line_end"] + 0.55)      # 0.55 s of silence, the push on her eye still creeping
    c["hit"] = fr(c["rush"] + 4 / FPS)        # 4 accelerating zoom frames onto her eye; the hit on the next (last)
    c["black"] = fr(c["hit"] + 6 / FPS)       # 6-frame hold with 2 frames of shake, then black (with grain)
    c["laugh"] = fr(c["black"] - 1 / FPS)     # the three laughs (not respaced) from the hold's last frame
    c["rewind"] = fr(c["black"] + 1.0)
    c["din"] = fr(c["rewind"] + 1.0)
    c["end"] = fr(c["din"] + 1.2)
    return c


def timeline():
    """global segments of the comparison file: [(kind, start, end, version, cues)]"""
    segs, t = [], 0.0
    for name, voice, label in VERSIONS:
        if label:
            segs.append({"kind": "label", "start": t, "end": t + LABEL, "png": label})
            t += LABEL
        c = version_cues(voice)
        segs.append({"kind": "hook", "start": t, "end": t + c["end"], "version": name, "voice": voice, "cues": c})
        t += c["end"]
    return segs, fr(t)


SOUND_CUES = [  # display only (the mix is built by mix_hook.py); gains in dB
    ("dark", "room_tone + rain", -22, "the floor; rain fades out over the dark empty room"),
    ("s1", "thunder1", -13, "far; cut after its flash"),
    ("r2", "thunder5", -11.5, "v9.7: the second, stronger roar, on its own flash"),
    ("s2", "thunder3", -9, "mid"),
    ("s3", "thunder4", -10.5, "close; its roll fades out in the dark"),
    ("j1", "room tone only", 0, "the fingers: no effect"),
    ("line", "voice (dry, highpass 120 Hz)", -5, "Beta..."),
    ("hit", "hit_rush", 0, "on the last zoom frame; cut dead at black"),
    ("laugh", "laugh x3", -1, "laugh-3b-triple"),
]


if __name__ == "__main__":
    segs, total = timeline()
    out = {"fps": FPS, "total": total, "segments": segs}
    (Path(__file__).parent / "cues.json").write_text(json.dumps(out, indent=1))
    for s in segs:
        if s["kind"] != "hook":
            print(f"{s['start']:6.2f}  label card {s['png']}")
            continue
        c = s["cues"]
        print(f"--- version {s['version']} starts {s['start']:.2f} s (global) ---")
        for k, v in sorted(c.items(), key=lambda kv: kv[1]):
            snd = [f"{n} {g:+g} dB" for (cn, n, g, _) in SOUND_CUES if cn == k]
            print(f"{s['start'] + v:6.2f}  (local {v:5.2f})  {k:10s} {', '.join(snd)}")
    print(f"total {total:.2f} s")
