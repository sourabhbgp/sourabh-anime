#!/usr/bin/env python3
"""Scene 4 LIGHT, version S4-L1 (reel eight, board/s4-light/S4-PLAN-V2.md, 15 shots, 38.4 s).
Writes cues-S4L1.json for mix_s4l.py. Times are scene seconds (sample 0 = frame 0 of Scene 4).
Every voice clip is placed so its measured onset lands on the plan's anchor (same onset code as the mixer).
Levels are the FINAL3 Scene 4 numbers (audio-s4-s5/cues-S4S5v9.json, A = -13.4) unless noted; the scene is
then raised by FINAL3's own final makeup (+3.6 dB) into a true-peak limiter (mix_s4l.py). -15 LUFS integrated
was the brief; it needs +8.7 dB and the limiter then takes about 5 dB off her cry (measured), so the voice level wins (see qa).
Run (repo root):
  .venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s4-light/build_cues_S4L1.py
  .venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s4-light/mix_s4l.py cues-S4L1.json"""
import json, os
import numpy as np, soundfile as sf
from scipy import signal
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE); SR = 48000
DUR = 38.4

def rd(p):
    x, sr = sf.read(os.path.join(PROJ, p), dtype="float64", always_2d=True); x = x[:, 0]
    if sr != SR: g = np.gcd(SR, sr); x = signal.resample_poly(x, SR // g, sr // g)
    return x
def onset(p, rel=-20):   # = mixer's foley onset (first sample within rel dB of the peak), seconds
    x = rd(p); e = np.abs(x); return float(np.nonzero(e > 10 ** (rel / 20) * e.max())[0][0]) / SR
def speech_onset(p, rel=-30):   # first 10 ms frame within rel dB of the loudest frame
    m = rd(p); w = int(0.01 * SR); nb = len(m) // w
    e = 20 * np.log10(np.sqrt((m[:nb * w].reshape(nb, w) ** 2).mean(1)) + 1e-12)
    return int(np.nonzero(e > e.max() + rel)[0][0]) * 0.01

V4 = "media/voice/s4/picks/"; V3 = "media/voice/s3/picks/"; FX = "media/sfx/"
PEAK = "media/voice/s4/word-v2/peak-test-A.wav"; CALL = V4 + "mummy-s4-call.wav"
T = dict(tp_day_night=1.3, master=2.5, reach=4.3, tip=5.4, tick=5.9, clank=6.2, look=6.9, look_up=8.1, jug=9.3, door=10.8,
         click1=11.2, hand=12.2, click2=12.6, loosen=13.5, plug=14.1, strain=15.7, feet=17.3, call=18.7, swallow_shot=22.1,
         swallow=23.3, cry=24.5, sob=26.0, tear=26.4, peak=26.8, lids_half=35.0, lids_closed=35.3, end_wide=36.6, end=DUR)

# peak file (44.1 kHz, read through rd at 48 kHz): the file's sample 0 sits at T['peak'] (plan: 26.8 to 35.0, 8.2 s)
peak_start = T["peak"]
call_start = round(T["call"] - speech_onset(CALL), 3)

lines = [
    dict(id="call", file=CALL, start=call_start, level=-3.0, wet_under=14, pan=-0.05, what='MUMMY (toward the door): "Be.. be.." (her POV, close)'),
    dict(id="peak", file=PEAK, start=peak_start, level=-2.0, cal=[0.0, 3.14], wet_under=16, pan=-0.1,
         what='MUMMY (crying): "Be.. be.. bai.. bai.." 0.7 s, then "Be...ta" (peak-test-A, 8.2 s)'),
]

def hit(id, file, t, level, what, **k): return dict(id=id, file=file, t=round(t, 3), level=level, what=what, **k)
hits = [
    # time pass and the master: only her breath, low
    hit("b0", V4 + "mummy-s4-smile-breath-3.wav", 3.05, -29, "her breath, low, on the master", voice=True),
    # reach
    hit("b1", V3 + "mummy-breath-1b-one-K1.wav", 4.15, -21, "one dry breath as she decides to reach", voice=True),
    hit("reach", FX + "s2-s3/fx2-arm-slack.wav", 4.45, -34, "her left arm lifts off the blanket (sleeve and sheet)", pan=-0.05),
    # glass: finger tick on steel, the clank on the tray, a short roll touching the thali
    hit("tick", FX + "s2-s3/fx3-glass-rim.wav", T["tick"], -21, "fingertips knock the empty steel glass (tick)", align="onset", pan=0.05, phone_check=True),
    hit("clank", FX + "hook-v3/fx-glass-clang.wav", T["clank"], -15, "the glass tips and hits the wooden tray: hollow steel clank, rocks", align="onset", pan=0.05, phone_check=True),
    hit("roll", FX + "s2-s3/fx3-glass-down.wav", 6.62, -29, "it rolls a little and stops, a light touch", align="onset", pan=0.08, lp=4000),
    # the look: a breath as her eyes lift to the jug
    hit("b2", V4 + "mummy-s4-smile-breath-2.wav", 8.25, -27, "small breath in as her eyes lift to the jug", voice=True),
    # bell: two dry plastic clicks, nothing after
    hit("press1", FX + "s4-s5/fx4-click-press-1.wav", T["click1"], -20, "press 1, dry plastic, no bell", align="onset", pan=0.1),
    hit("rel1", FX + "s4-s5/fx4-click-rel-1.wav", T["click1"] + 0.32, -27, "release 1", align="onset", pan=0.1),
    hit("press2", FX + "s4-s5/fx4-click-press-2.wav", T["click2"], -16, "press 2, hard, knuckle white", align="onset", pan=0.0, phone_check=True),
    hit("rel2", FX + "s4-s5/fx4-click-rel-2.wav", 13.05, -25, "thumb lifts: release 2", align="onset", pan=0.0),
    hit("slack", FX + "s2-s3/fx2-arm-slack.wav", 13.55, -36, "her fingers loosen on the blanket", pan=0.0, pitch=1.06),
    hit("cord", FX + "hook/fx-cord-tap-1.wav", 14.12, -33, "the button tips off her palm, its cord taps the rail", align="onset", pan=0.2, lp=5000),
    # struggle: the blanket pull and strain, the foot push
    hit("b3", V3 + "mummy-breath-1-strain-K1.wav", 15.85, -12, "strain through the nose (pitched: not Scene 2's breath)", pitch=0.9715, tail_out=[17.25, 17.5], voice=True),
    hit("pull", FX + "s4-s5/fx4-heel-sheet.wav", 15.95, -25, "she grips the blanket and pulls", pan=-0.05, pitch=1.04),
    hit("heel", FX + "s4-s5/fx4-heel-sheet.wav", 17.45, -24, "her left heel pushes on the sheet (her POV)", pan=0.1),
    hit("settle", FX + "s4-s5/fx4-cloth-settle.wav", 17.95, -30, "cloth settles, she has not moved", pan=0.1, pitch=0.94),
    hit("b4", V3 + "mummy-breath-4-lieback-K1.wav", 17.75, -14, "one breath out", voice=True, tail_out=[18.25, 18.4]),
    hit("b5", V4 + "mummy-s4-smile-breath-2.wav", 18.28, -19, "breath in before the call", voice=True, tail_out=[18.62, 18.66]),
    # the dry swallow
    hit("tablet", FX + "s2-s3/fx2-tablet-tick.wav", 22.15, -30, "her fingers take the tablet from the steel bowl (tick)", align="onset", pan=0.05),
    hit("lift", FX + "s2-s3/fx2-arm-slack.wav", 22.25, -37, "the hand lifts to her lips (sleeve)", pan=0.0, pitch=0.94),
    hit("sw1", V4 + "mummy-s4-swallow-4.wav", T["swallow"] - 0.05, -16, "dry swallow, throat works", voice=True),
    hit("sw2", V4 + "mummy-s4-swallow-2.wav", 23.93, -20, "throat click", voice=True),
    hit("drop", FX + "s2-s3/fx2-arm-slack.wav", 23.45, -38, "her hand drops back to the blanket", pan=0.0, pitch=0.9),
    # breaking, the cry, giving up
    hit("sob1", V4 + "mummy-s4-sob-2.wav", T["sob"], -13, "small sob (she breaks)", voice=True),
    hit("b6", V3 + "mummy-breath-2-inhale-K1.wav", 26.47, -14, "gathers, breath in", voice=True, tail_out=[26.86, 26.9]),
    hit("b7", V3 + "mummy-breath-4-lieback-K1.wav", 35.45, -16, "soft exhausted breath out as her lids close", voice=True),
]

ROOM = dict(fan_target=-35, fan_file=FX + "s4-s5/fan-air-s4s5.wav", fan_lp=5000, night_target=-41, night_file="audio-s4-s5/amb-night-S4S5v6.wav",
            day_target=-37, day_file=FX + "s2-s3/amb-street-base-80.wav", day_lp=1500, day_out=[0.9, 2.6], night_in=[0.9, 2.6], start_fade=0.25,
            call_hush=[[20.5, 0], [21.0, -2.0], [21.9, -2.0], [22.6, 0]],   # the silence after the call: the room thins by 2 dB
            cry_hush=[[24.5, 0], [26.0, -2.0], [35.3, -2.0], [36.6, -1.0]])

# music: "Wounded" (Kevin MacLeod, CC BY 4.0), the FINAL3 file from track 54.0 (cues-S4S5v9 score_f), width 0.7, ridden
# toward a drawn level relative to A (ride 0.75, as v9); ducked under every voiced syllable of hers
MUSIC = dict(file="music/v4/tracks/km-wounded.mp3", pos=54.0, t=T["swallow_shot"], width=0.7, seg_ref=-15, ride=0.75, win=3.0, gmax=12,
             level=[[22.1, -60], [23.6, -24], [25.1, -20], [26.8, -19], [29.9, -19], [30.6, -17.5], [33.4, -18], [34.6, -15],
                    [35.6, -12.5], [36.6, -11.5], [38.4, -11.5]],
             duck=dict(depth=-4.0, ramp_in=0.08, ramp_out=0.3, thr=-40),
             what='"Wounded" (Kevin MacLeod, CC BY 4.0) from 0:54.0, enters under the swallow, swells softly under "Be...ta", carries into Scene 5')

QA = dict(windows=[["S4 light", 0.0, DUR], ["time pass", 0.0, 2.5], ["glass", 5.4, 6.9], ["bell", 10.8, 14.1], ["call", 18.6, 20.6],
                   ["silence after call", 20.6, 22.1], ["swallow", 22.1, 24.5], ["breaking", 24.5, 26.8], ["cry", 26.8, 29.94],
                   ["word", 30.64, 35.0], ["giving up", 35.0, 38.4]],
          whisper=[["call", call_start - 0.2, call_start + 2.1], ["cry", peak_start - 0.1, peak_start + 3.3], ["beta", peak_start + 6.3, peak_start + 8.2]])

c = dict(version="S4-L1", dur=DUR, A_lufs=-13.4, target_I=-15.0, makeup_dB=3.6, tp_ceiling=-1.6, ir={"bedroom": 0.4, "house": 0.6},
         bus={"limit_dbfs": -2.4, "oversample": 4, "attack_ms": 1, "release_ms": 150}, voice_cap_dbfs=-3.5,
         lines=lines, hits=sorted(hits, key=lambda h: h["t"]), room=ROOM, music=MUSIC, qa=QA, anchors=T,
         _note="Built by audio-s4-light/build_cues_S4L1.py; never edit by hand.")
json.dump(c, open(os.path.join(HERE, "cues-S4L1.json"), "w"), indent=1)
print("call file start", call_start, "peak file start", peak_start)
