"""Reel nine audio v4 (speech 1.25x, sounds and pauses at v2 pace): opening scene (kitchen chop, door creak, slipper steps), seven voice beats from media/voice/v2/beats,
newspaper foley, room bed, bus, loudness. Run from the project folder:
../../.venv-voice/bin/python media/mix/mix_v15.py  ->  out/audio-v15.wav, out/audio-v15.mp3, media/voice/v2/timing.json"""
import json, re, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR, END, SPEED = 48000, 26.77, 1.25
V, S = "media/voice/v15/beats/", "media/sfx/v2/"
# beat id, speaker, where its first sound lands (s), loudness target before the bus (LUFS), first sound inside the file (s)
BEATS = [("01-suniye", "MUMMY", 3.20, -18.5, 0.200),    # low, tense thriller read
         ("02-kaun", "PAPA", 6.88, -18.0, 0.136),        # v1, bone dry
         ("03-main-hoon", "BETA", 8.06, -15.8, 0.152),   # yawn + "Mummy... main hoon": lifted for the phone (v1 too soft)
         ("04-maaf", "MUMMY", 10.99, -16.5, 0.030),      # stressed "bhaisaab!" and "din mein..."
         ("05-rukenge", "PAPA", 17.06, -16.8, 0.152),    # after a 1.16 s comic pause
         ("06-kya-papa", "BETA", 19.23, -17.0, 0.136),
         ("08-follow", "PAPA", 23.12, -16.8, 0.02)]   # sigh + small tired "Kya Papa..." (not outraged)
# foley: file, start (s), peak dBFS before the bus (set so each sits about 10 to 16 LU under the lines), pan (-1 left .. +1 right), lowpass Hz (distance) or None
# Kitchen (Mummy) a little left, Papa's chair a little right, the bedroom door off right; steps come closer to centre.
CUES = [("chop", 0.00, -8, -0.35, None),          # chop... chop... then she stops
        ("door-creak", 0.33, -7, 0.45, 9000),     # creak heard from 0.43 s
        ("step1", 2.00, -19, 0.40, 2500),          # far, in the corridor
        ("step2", 2.62, -12, 0.35, 4000),
        ("step3", 3.96, -15, 0.25, 6000),          # in Mummy's pause after "Suniye..."
        ("step4", 7.48, -7, 0.10, None),          # "one more step", right after "Kaun hai?"
        ("paper-lower", 16.02, -13, 0.25, None),   # the paper dips: the long comic pause, then "Aap kitne din rukenge?"
        ("paper-up", 20.89, -7, 0.25, None),      # back up with a shake, then clean quiet before the last line
        ("paper-snap", 21.82, -4, 0.25, None),
        ("paper-lower", 22.39, -13, 0.25, None),   # he lowers the paper, looks at the viewer
        ("paper-snap", 26.12, -4, 0.25, None)]     # final button after the ask    # the button, 0.68 s after the last word
BED_GAIN = -29.0

def lufs(path):
    o = subprocess.run(["ffmpeg", "-i", path, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1])

def load(path):
    x, sr = sf.read(path, always_2d=True)
    if sr != SR:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-ar", str(SR), "/tmp/r9-rs.wav"], check=True)
        x, sr = sf.read("/tmp/r9-rs.wav", always_2d=True)
    return x.mean(1)

n = int(END * SR)
voice = np.zeros(n); timing = []
old = {**{b["id"]: b for b in json.load(open("media/voice/timing.json"))["beats"]}}
src = {"08-follow": None, "04-maaf": None, "01-suniye": "takes/Z", "03-main-hoon": "takes/Y", "05-rukenge": "takes/W", "06-kya-papa": "takes/Z"}
for bid, who, at, tgt, lead in BEATS:
    x = load(V + bid + ".wav"); x = x * 10 ** ((tgt - lufs(V + bid + ".wav")) / 20)
    i = int((at - lead) * SR); x = x[:n - i]; voice[i:i + len(x)] += x
    tj = json.load(open(f"media/voice/v2/{src[bid]}/media/voice/timing.json")) if src.get(bid) else None
    words = [] if bid in ("08-follow", "04-maaf") else next(b for b in tj["beats"] if b["id"] == bid)["words"] if tj else old[bid]["words"]
    if bid == "04-maaf":  # 0.13 s cut from the silence after "bhaisaab!" (4.10 to 4.23 in the take's beat)
        words = [{**w, "s": round(w["s"] - 0.13 * (w["s"] > 4.1), 3), "e": round(w["e"] - 0.13 * (w["e"] > 4.1), 3)} for w in words]
    words = [{**w, "s": round(w["s"] / SPEED, 3), "e": round(w["e"] / SPEED, 3)} for w in words]
    timing.append({"id": bid, "speaker": who, "start": round(at - lead, 3), "speech_start": at,
                   "duration": round(len(x) / SR, 3), "words": words})
json.dump({"voice": "audio-v5 (last line cut; media/voice/v4/beats, v2 beats at 1.25x)", "total": END, "beats": timing}, open("media/voice/v15/timing.json", "w"),
          ensure_ascii=False, indent=1)
sf.write("/tmp/r9-voice.wav", voice, SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/r9-voice.wav", "-af",
                "acompressor=threshold=0.1:ratio=2.5:attack=8:release=120:makeup=1", "/tmp/r9-voicec.wav"], check=True)
vc = load("/tmp/r9-voicec.wav")
mix = np.stack([vc, vc], 1)
for name, at, peak, pan, lp in CUES:
    x = load(S + name + ".wav")
    if lp: x = sosfilt(butter(2, lp, "lowpass", fs=SR, output="sos"), x)
    x = x / np.max(np.abs(x)) * 10 ** (peak / 20)
    i = int(at * SR); x = x[:n - i]
    gl, gr = np.cos((pan + 1) * np.pi / 4) * np.sqrt(2), np.sin((pan + 1) * np.pi / 4) * np.sqrt(2)
    mix[i:i + len(x), 0] += x * gl; mix[i:i + len(x), 1] += x * gr
bed, _ = sf.read(S + "room-bed.wav", always_2d=True)
bed = bed[:n] * 10 ** (BED_GAIN / 20)
fade = np.minimum(1, (n - np.arange(n)) / (0.5 * SR))[:, None]
mix[:len(bed)] += bed * fade[:len(bed)]
mix *= np.minimum(1, (n - np.arange(n)) / (0.08 * SR))[:, None]  # clean end

# music (Sourabh 2026-11-05: suspense first, then the joke). dB levels are RMS-based gains on the track; envelope points (time s, dB)
def track(path, off, start, end):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(off), "-t", str(end - start + 0.1), "-i", path, "-ar", str(SR), "-ac", "2", "/tmp/r9-m.wav"], check=True)
    x, _ = sf.read("/tmp/r9-m.wav", always_2d=True); return x
def place(x, start, pts):
    t = start + np.arange(len(x)) / SR; g = 10 ** (np.interp(t, *zip(*pts)) / 20)
    i = int(start * SR); m = min(len(x), n - i); mix[i:i + m] += x[:m] * g[:m, None]
SUS = "media/music/The Other Side of the Door.mp3"; COM = "media/music/Sneaky Adventure.mp3"
XF0, XF1 = 8.06, 10.66  # suspense to comic: one 2.6 s equal-power crossfade across the yawn and "main hoon" (sound-mix rule), not a stop and a gap
def xf(t, rising):
    p = np.clip((t - XF0) / (XF1 - XF0), 0, 1) * np.pi / 2
    return np.sin(p) if rising else np.cos(p)
pre = mix.copy()
tt = np.arange(n) / SR
sus = track(SUS, 0, 0.0, XF1); m = min(len(sus), n)
g = 10 ** (np.interp(tt[:m], *zip(*[(0, -60), (0.25, 0), (3.0, 1), (3.25, -11), (6.6, -11), (6.75, -4), (6.88, -11), (7.4, -11), (7.5, 2), (8.06, 2), (8.3, -5), (XF1, -5)])) / 20) * xf(tt[:m], False)
mix[:m] += sus[:m] * g[:, None]
com = track(COM, 0, XF0, 26.14); i0 = int(XF0 * SR); m = min(len(com), n - i0); t2 = tt[i0:i0 + m]   # one continuous pass of the track, muted for the punchline
g = 10 ** (np.interp(t2, *zip(*[(XF0, -12), (10.60, -12), (10.80, -8), (11.00, -14), (15.60, -14), (15.90, -70), (18.67, -70), (19.27, -13), (20.72, -13), (20.97, -5), (21.80, -5), (21.82, -90), (22.37, -90), (22.67, -16), (26.07, -16), (26.10, -90)])) / 20) * xf(t2, True)
mix[i0:i0 + m] += com[:m] * g[:, None]
sf.write("/tmp/r9-music.wav", mix - pre, SR)
sf.write("/tmp/r9-premix.wav", mix, SR)
print("pre-bus peak dBFS", round(20 * np.log10(np.max(np.abs(mix))), 2))

lim = "aresample=192000,alimiter=limit=0.70:attack=1:release=150:level=false,aresample=48000"
o = subprocess.run(["ffmpeg", "-y", "-i", "/tmp/r9-premix.wav", "-af", lim + ",loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json",
                    "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(o[o.rindex("{"):o.rindex("}") + 1])
ln = (f"loudnorm=I=-14:TP=-2.0:LRA=11:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
      f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/r9-premix.wav", "-af", lim + "," + ln + ",aresample=48000",
                "-ar", "48000", "-c:a", "pcm_s24le", "/tmp/r9-ln.wav"], check=True)
# loudnorm's linear pass lands about 0.6 LU hot on this sparse file: one measured gain trim to -14.0 (only lowers peaks)
g = -14.0 - lufs("/tmp/r9-ln.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/r9-ln.wav", "-af", f"volume={g:.2f}dB", "-ar", "48000",
                "-c:a", "pcm_s24le", "out/audio-v15.wav"], check=True)
print("trim dB", round(g, 2))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "out/audio-v15.wav", "-c:a", "libmp3lame", "-b:a", "256k", "out/audio-v15.mp3"], check=True)
print("wrote out/audio-v15.wav and .mp3")
