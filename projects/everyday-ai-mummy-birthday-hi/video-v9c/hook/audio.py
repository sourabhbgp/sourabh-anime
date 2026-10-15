#!/usr/bin/env python3
"""Hook audio (version C, 2026-10-03): her call cut off by his shout, the spoon drop, silence, rewind, clock pause.
Voices are the approved takes, sliced from video-v9b/voice/voice-full-b.wav. Gain +5.7 dB matches their loudness in
out/final-instagram-b.mp4 (her line -11.5, his shout -11.7 LUFS there). Output: video-v9c/hook/hook.wav (48 kHz stereo).
Timeline (seconds, hook time) is written to video-v9c/hook/timeline.json for the scene builder."""
import json, subprocess, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
V = "video-v9b/voice/voice-full-b.wav"
K = "media/sfx/make/kenney/kenney_impact-sounds/Audio/"
OUT = "video-v9c/hook/"
G = 5.7
T = {  # hook-time layout (v2, Sourabh: more silence after the scold, slow-motion drop, slower rewind)
    "beta": 0.15,          # "Beta!"            src 54.28-54.78
    "aaj": 0.80,           # "Aaj kheer banaun ya gajar ka"  src 55.16-57.10 (cut off mid-sentence)
    "shout": 2.66,         # "Kya hai yaar Mummy! Subah se dimaag kha rahi ho!"  src 59.38-61.88 (ends 5.16)
    "fall": 6.36,          # 1.2 s true silence on her face, then the slow-motion fall starts (2.2 s)
    "clang": 8.56,         # slow-motion clang, long ring
    "rewind": 11.06,       # 2.5 s of stillness after the clang, then a 2.0 s rewind
    "pause": 13.06,        # 1.0 s clock pause, then version B starts (narrator at its own 0.2 s lead)
    "end": 14.06,
}
src = {"beta": (54.28, 0.50), "aaj": (55.16, 1.94), "shout": (59.38, 2.50)}
ins, fl, mix = [], [], []

TMP = OUT + "tmp/"
os.makedirs(TMP, exist_ok=True)

def add(path, t, gain=1.0, chain=""):
    if "asetrate" in chain:  # pre-render: asetrate inside one big graph shifted cue times
        out = TMP + "fx%02d.wav" % len(ins)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-af",
                        "aformat=sample_rates=48000:channel_layouts=stereo" + chain, "-ar", "48000", out], check=True)
        path, chain = out, ""
    i = len(ins) // 2
    ins.extend(["-i", path])
    ms = int(round(t * 1000))
    fl.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo{chain},volume={gain},adelay={ms}|{ms}[a{i}]")
    mix.append(f"[a{i}]")

for k, (s, d) in src.items():
    fade = "afade=t=out:st=%.3f:d=0.04" % (d - 0.04) if k == "aaj" else "afade=t=out:st=%.3f:d=0.08" % (d - 0.08)
    room = ",aecho=1.0:0.92:28|47:0.10|0.06" if k == "shout" else ""   # small room: he is in the next room
    add(V, T[k], 10 ** ((G + (0.6 if k == "shout" else -0.8)) / 20), f",atrim={s}:{s+d},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,{fade}{room}")

# stirring: two soft spoon-on-steel-pot touches before she calls
add(K + "impactMetal_light_002.ogg", 0.02, 0.05)
add(K + "impactMetal_light_004.ogg", 0.55, 0.04)
# slow-motion fall: a low reversed-reverb swell rising into the clang (no hum, no music)
add(K + "impactMetal_medium_001.ogg", T["fall"], 0.06,
    ",asetrate=48000*0.5,aresample=48000,aecho=0.8:0.9:400|700|1100:0.5|0.35|0.2,apad=pad_dur=2.5,atrim=0:2.25,areverse,afade=t=in:d=1.2,afade=t=out:st=2.05:d=0.2")
# the clang in slow motion: pitched down, long metallic ring, two slow bounces
add(K + "impactMetal_medium_001.ogg", T["clang"], 1.6, ",asetrate=48000*0.62,aresample=48000,aecho=0.8:0.85:180|420|800:0.45|0.3|0.18")
add(K + "impactMetal_light_000.ogg", T["clang"] + 0.42, 0.7, ",asetrate=48000*0.65,aresample=48000,aecho=0.8:0.8:250|600:0.35|0.2")
add(K + "impactMetal_light_003.ogg", T["clang"] + 0.80, 0.38, ",asetrate=48000*0.65,aresample=48000,aecho=0.8:0.8:250|600:0.3|0.15")
# rewind (2 s): reversed whir and swish, the whir speeding up, a riser at the end
add("media/sfx/clock-whir.mp3", T["rewind"], 0.30, ",areverse,asetrate=48000*0.7,aresample=48000")
add("media/sfx/swish-soft.mp3", T["rewind"] + 0.10, 0.50, ",areverse,asetrate=48000*0.8,aresample=48000")
add("media/sfx/clock-whir.mp3", T["rewind"] + 0.70, 0.35)
add("media/sfx/clock-whir.mp3", T["rewind"] + 1.20, 0.40, ",asetrate=48000*1.2,aresample=48000")
add("media/sfx/swish-soft.mp3", T["rewind"] + 1.30, 0.55, ",areverse")
add("media/sfx/riser.mp3", T["rewind"] + 1.55, 0.30)
# pause: the morning clock ticking
add("media/sfx/clock-tick.mp3", T["pause"], 0.30, ",atrim=0:1.0,afade=t=out:st=0.85:d=0.15")

# faint simmer under the silence (bubbling, not a hum): brown noise, band-limited, random slow wobble, 5.6 to 8.2 s
i = len(ins) // 2
ins.extend(["-f", "lavfi", "-i", "anoisesrc=color=brown:amplitude=0.6:duration=2.3:seed=7"])
ms = int((T["clang"] + 1.2) * 1000)
fl.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=180,lowpass=f=1400,"
          f"tremolo=f=6:d=0.7,afade=t=in:d=0.6,afade=t=out:st=1.6:d=0.7,volume=0.025,adelay={ms}|{ms}[a{i}]")
mix.append(f"[a{i}]")

graph = ";".join(fl) + ";" + "".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,apad,atrim=0:{T['end']},aresample=192000,alimiter=limit=0.84:attack=2:release=60:level=0,aresample=48000[o]"
subprocess.run(["ffmpeg", "-y", "-v", "error"] + ins + ["-filter_complex", graph, "-map", "[o]", "-ar", "48000",
                "-c:a", "pcm_s16le", OUT + "hook.wav"], check=True)
json.dump({"times": T, "src": src, "gain_db": G}, open(OUT + "timeline.json", "w"), indent=1)
print("hook.wav built")
