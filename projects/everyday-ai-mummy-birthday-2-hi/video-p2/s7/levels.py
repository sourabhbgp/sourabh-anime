# Per-window levels of the S7 stems as they will sit in the S1 to S7 join (voice + foley at G1 + X, music at X).
#   .venv-voice/bin/python video-p2/s7/levels.py [X]   (run from the P2 root after mix.sh)
import subprocess, sys, json, numpy as np
X = float(sys.argv[1]) if len(sys.argv) > 1 else 1.6; G1 = 14.9
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
W = "video-p2/s7"; v = rd(f"{W}/voice.wav") * 10 ** ((G1 + X) / 20); f = rd(f"{W}/foley.wav") * 10 ** ((G1 + X) / 20); m = rd(f"{W}/music.wav") * 10 ** (X / 20)
st = lambda sid: float(subprocess.run(["python3", f"{W}/make_s7.py", "--start", sid], capture_output=True, text=True).stdout)
def db(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
def pk(x): return 20 * np.log10(np.abs(x).max() + 1e-9)
S = {k: st(k) for k in ["kc","pl","sb","d1","m1","m2","d2","hi","ts","ph","of","tk","o2","pc","rc","pt","pr","pm","pv","pg"]}
rows = [("clock shot", 0, S["kc"]), ("knock", S["kc"], S["pl"]), ("her side", S["pl"], S["sb"]), ("his side wait", S["sb"], S["d1"]),
        ("her first line", S["d1"], S["m1"]), ("koi baat", 20.5, 21.8), ("tease", 28.4, 30.2), ("step", S["ts"], S["ph"]),
        ("pov-him", S["ph"], S["of"]), ("HB line", 32.5, 33.8), ("take", S["tk"], S["o2"]), ("card 34.55", 34.50, 34.70),
        ("reply", 35.1, 37.2), ("card front", S["pc"] + 0.25, S["rc"] - 0.02),
        ("silence", S["rc"] + 0.12, S["rc"] + 1.5), ("recog tail", S["rc"] + 1.5, S["pt"]), ("thumb", S["pt"], S["pr"]),
        ("press", S["pr"], S["pm"]), ("palm rise", S["pm"] - 0.3, S["pm"] + 1.7), ("palm end", S["pm"] + 1.7, S["pv"]),
        ("hand-back", S["pv"], S["pg"]), ("grin", S["pg"], S["pg"] + 2.2)]
for l, a, b in rows:
    s_ = slice(int(a * 48000), int(b * 48000))
    print(f"{l:15s} {a:6.2f}-{b:6.2f} voice {db(v[s_]):6.1f} music {db(m[s_]):6.1f} foley rms {db(f[s_]):6.1f} pk {pk(f[s_]):6.1f}")
