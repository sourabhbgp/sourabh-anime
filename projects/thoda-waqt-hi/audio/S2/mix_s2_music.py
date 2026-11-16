"""Thoda Waqt, Scene 2: music proposals M1 to M3 over the APPROVED version A (brief AUDIO-BRIEF-S2-MUSIC.md).

Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S2/mix_s2_music.py
In:   stems-A/ (voice, room, fx, music = Scene 1's ring-out), unchanged; timing.json (beats).
Out:  S2-FINAL-M1/M2/M3.wav/.mp3, stems-M1/M2/M3/music.wav (ring-out + the new cue, pre-master scale).

The cue: nothing after the ring-out until his head lift (his_turn); the track fades in over 3 s, low and slow under
her face, steps and sitting, lower still in the two-second silence, then each track's OWN quiet dip falls on the
breath and swallow and its own re-entry (cello or piano) lands on head_to_shoulder: a small swell, never a hit.
Still playing at the scene end so it can carry into Scene 3. Under his two catches the music's 0.9 to 2.4 kHz band
is cut 8 dB (as Scene 1) and the whole cue dips 4 dB; the re-entry ramps in from -6 dB over 1.2 s. Levels are dB vs speech (stems are at speech -18 LUFS, mix_s2.py SPEECH_LUFS); the master
gain and limiter are Scene 1's.

Tracks (licences and credit lines: CREDITS.md; files: ../S1/music-cands/, research CANDIDATES.md there):
  M1 Trio for Piano, Cello, and Clarinet (Kevin MacLeod): piano, a near-silent dip at 46 to 49, cello in at 49.1
  M2 Bittersweet (Kevin MacLeod): piano and cello, dip at 98 to 100, re-entry at 100.1
  M3 Helena's Lament (Shane Ivers): solo piano, dip at 48 to 49, re-entry at 49.05
"""
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy import signal

HERE = Path(__file__).resolve().parent
S1 = HERE.parent / "S1"
CANDS = S1 / "music-cands"
SR = 48000
SPEECH_LUFS = -18.0
MASTER_DB = json.loads((S1 / "timing.json").read_text())["master_gain_db"]
T = json.loads((HERE / "timing.json").read_text())
B = T["beats"]
END = T["total"]
N = int(round(END * SR))
t = np.arange(N) / SR

# id: (file, the track second of its re-entry after its own dip, pre-swell trim dB, catch dip dB)
# measured: M1's cello sat level with catch 2 in the phone band at -4, so -7 there; M3's piano sat at the room bed's
# level before the swell, so +2
TRACKS = {
    "M1": ("03-trio-piano-cello.mp3", 49.10, 0.0, -7.0),
    "M2": ("08-bittersweet.mp3", 100.10, 0.0, -4.0),
    "M3": ("05-helenas-lament.mp3", 49.05, 2.0, -4.0),
}
IN_AT = B["his_turn"]          # 8.363: he looks up at her
SWELL = B["head_to_shoulder"]  # 24.463
PRE_DB = -25.0                 # the entry level (before the swell), vs speech
POST_DB = -21.0                # after the swell, vs speech: a SMALL swell (4 dB); -17 sat 3 to 7 dB over his catches


def load(p, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start}", "-i", str(p)]
    if dur:
        cmd += ["-t", f"{dur}"]
    cmd += ["-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def write(p, x):
    p.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s24le", str(p)], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)


def db(x):
    return 10 ** (np.asarray(x) / 20)


def filt(x, kind, f, order=2):
    return signal.sosfiltfilt(signal.butter(order, f, kind, fs=SR, output="sos"), x, axis=0).astype(np.float32)


def lufs(x):
    tmp = HERE / "_lvl.wav"
    write(tmp, x)
    o = subprocess.run(["ffmpeg", "-i", str(tmp), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    tmp.unlink()
    return float(o.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])


def env(points, smooth=0.0):
    ts, ds = zip(*points)
    g = db(np.interp(t, ts, ds))
    if smooth:
        k = int(smooth * SR)
        g = np.convolve(np.r_[np.full(k, g[0]), g, np.full(k, g[-1])], np.ones(k) / k, "same")[k:-k]
    return g


stems = {n: load(HERE / "stems-A" / f"{n}.wav")[:N] for n in ["voice", "room", "fx", "music"]}
ring = stems["music"]

# the ride (relative to PRE_DB before the swell): fade in over 3 s from his head lift, a touch up under her face and
# steps, very low in the silence, back as her hand lifts, rising a little into the swell
RIDE = [(0, -90), (IN_AT, -60), (IN_AT + 3.0, 0.0), (B["her_face"], 0.5), (B["she_sits"], 0.5),
        (B["silence"][0], -3.0), (B["silence"][1], -3.0), (B["hand_lifts"] + 1.0, 0.0), (SWELL - 1.0, 0.5),
        (END, 0.5)]
# under his catches: the music's 0.9 to 2.4 kHz cut 8 dB (Scene 1's recipe)
w = np.zeros(N)
for a in (B["catch_1"], B["catch_2"]):
    w[int((a - 0.1) * SR):int((a + 0.6) * SR)] = 1.0
w = np.convolve(w, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")

timing_music = {}
for mid, (fname, reentry, pre_trim, catch_dip) in TRACKS.items():
    start = round(reentry - (SWELL - IN_AT), 3)  # track second at IN_AT
    x = load(CANDS / fname, start=start, dur=END - IN_AT + 0.05)
    cue = np.zeros((N, 2), np.float32)
    i0 = int(round(IN_AT * SR))
    n = min(N - i0, len(x))
    cue[i0:i0 + n] = x[:n]
    k = int(round(SWELL * SR))
    # level the part before the re-entry and the part after it separately (the gain step sits in the track's own
    # near-silent dip, so it is never heard), then ride
    pre, post = cue[i0:k], cue[k:]
    cue[i0:k] = pre * db(SPEECH_LUFS + PRE_DB + pre_trim - lufs(pre))
    cue[k:] = post * db(SPEECH_LUFS + POST_DB - lufs(post) - 0.5)  # -0.5: the ride is +0.5 there
    cue = (cue.T * env(RIDE, 0.4)).T
    # the re-entry swells in, never a hit: 1.2 s ramp from -6 dB on the track's own attack
    ramp = np.ones(N)
    r = int(1.2 * SR)
    ramp[k:k + r] = db(np.linspace(-6, 0, r))
    cue = (cue.T * ramp).T
    band = filt(filt(cue, "highpass", 900), "lowpass", 2400)
    cue = cue - (band.T * w * (1 - db(-8))).T
    cue = (cue.T * db(catch_dip * w)).T  # and the whole music 4 (M1: 7) dB down under each catch (slow 0.25 s edges)
    music = ring + cue
    sd = HERE / f"stems-{mid}"
    write(sd / "music.wav", music)
    mix = stems["voice"] + stems["room"] + stems["fx"] + music
    mix[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
    pre_f = HERE / "_premix.wav"
    write(pre_f, mix)
    out = HERE / f"S2-FINAL-{mid}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre_f), "-af",
                    f"volume={MASTER_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                    "aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
    pre_f.unlink()
    y = load(out)
    y[:240] *= np.linspace(0, 1, 240)[:, None]  # the scene alone starts mid-note (the ring-out): no click
    write(out, y)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                    str(out.with_suffix(".mp3"))], check=True)
    timing_music[mid] = {"file": fname, "track_start_at_his_turn": start, "reentry_on_head_to_shoulder": reentry}
    print(mid, timing_music[mid])

(HERE / "music-M.json").write_text(json.dumps({"in_at": IN_AT, "swell": SWELL, "pre_db": PRE_DB, "post_db": POST_DB,
                                                "tracks": timing_music}, indent=1))
