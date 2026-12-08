"""Reel 14 Darwaza r13: the scene 4 airport insert kit (SOUND-R13-BRIEF.md: the r13 builder restores the flight/airport
shot, about 4 to 6 s, with "Mummy! Pahunch gaya!" DIRECT there). Same sources, levels and chain as the approved r8/r10
airport (sound/s4/mix_s4_r8.py, CUES.md), made 7.0 s long so any shot length up to 6.5 s fits:
file t = 0.5 is the hard cut INTO the airport (the gust lands on it); the builder cuts the bed where the shot ends
(4 to 6 s after the cut, a 20 ms fade; the next shot's own room takes over, as r10's cut3).
- airport-bed.wav (stereo): snow hush (455929, LP 3 kHz, -27 under speech, read from 2 s and 7.5 s: never looped),
  the airport front far off (843280 from 30 s: cars, far doors, no voices; LP 4.5 kHz, -25, 3 dB under his line),
  the gust on the cut (738085, +4 peak, decays in 2 s), his trolley's last roll (423707, -16) and one far car
  (843280 at 41 s, -22) 2.75 s after the cut, as r8.
- airport-line.wav (stereo): his DIRECT "Mummy! Pahunch gaya!" (the approved take, voice/s4/04-beta-pahunch-gaya.wav as
  r8/r10 used it: cut from the r10 voice stem, where it is dry + the open-air snow IR at -22), at 1.0 s after the cut
  (file t = 1.5), level = r12's line A level (active RMS -13.1 dB at the r12/r13 stem gain).
Levels are at the r13 stem gain (add to the r13 scene/voice stems before mix_r13's glue and limiter).
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r13/airport_r13.py
"""
import json, sys
import numpy as np, soundfile as sf
sys.path.insert(0, "sound/r10"); import lib10 as LB  # noqa: E402
SR = 48000; D = "sound/r13/airport/"; S = "sound/s4/src/"; S3 = "sound/s3/src/"
J10 = json.load(open("sound/r10/reel-r10.json")); J12 = {l["line"]: l for l in json.load(open("sound/r12/reel-r12.json"))["lines"]}
def db(g): return 10 ** (np.asarray(g, float) / 20)
def rdb(x): return 20 * np.log10(np.sqrt(np.mean(np.asarray(x) ** 2)) + 1e-12)
def active(x): x = np.asarray(x); return rdb(x[np.abs(x) > 0.05 * np.abs(x).max()])

LEN, CUT, LINE = 7.0, 0.5, 1.5
N = int(LEN * SR); tt = np.arange(N) / SR
# speech reference = the line level; r8 levels are "dB under speech"
SPEECH = J12["s4 A"]["voice_db"] - 4.0          # active RMS sits ~4 dB over the plain RMS reference used in r8
def padn(x): return np.pad(x, (0, max(0, N - len(x))))[:N]
def at(x, t): return padn(np.concatenate([np.zeros(int(t * SR)), x]))
win = np.clip((tt - CUT) / 0.004, 0, 1)
IR_SNOW = LB.make_ir(0.25, 0.5, 5000, 41)

# the direct line from the r10 voice stem (r10 master 4.60 dB vs r12's 4.30)
v10 = sf.read("sound/r10/stems/voice.wav", always_2d=True)[0]
la = [l for l in J10["lines"] if l["line"] == "s4 A"][0]
seg = v10[int((la["at"] - 0.1) * SR):int((la["end"] + 0.35) * SR)].mean(1)
seg = LB.fade(seg, 0.01, 0.12) * db(J12["s4 A"]["voice_db"] - active(seg[:int((la["end"] - la["at"] + 0.1) * SR)]))
on = np.argmax(np.abs(seg) > 0.05 * np.abs(seg).max()) / SR
line = at(seg, LINE - on)
L_end = LINE + (la["end"] - la["at"])

sn_l = LB.lp(LB.hp(padn(LB.load(S + "fs-455929_6253486.mp3", 2.0, LEN)), 200), 3000)
sn_r = LB.lp(LB.hp(padn(LB.load(S + "fs-455929_6253486.mp3", 7.5, LEN)), 200), 3000)
sn_l = sn_l / LB.rms(sn_l) * db(SPEECH - 27); sn_r = sn_r / LB.rms(sn_r) * db(SPEECH - 27) * 0.9
ap = LB.lp(LB.hp(padn(LB.load(S + "fs-843280_13282723.mp3", 29.5, LEN)), 120), 4500)
ap = ap / LB.rms(ap) * db(SPEECH - 25) * db(np.interp(tt, [0, LINE - 0.2, LINE, L_end, L_end + 0.3, 99], [0, 0, -3, -3, 0, 0]))
gust = LB.load(S + "fs-738085_9523513.mp3"); go = int(np.argmax(np.abs(gust) > np.abs(gust).max() * db(-18)))
gust = LB.lp(LB.hp(gust[max(0, go - int(0.01 * SR)):], 120), 7000)
gust = gust * db(np.interp(np.arange(len(gust)) / SR, [0, 0.35, 1.0, 2.0, 99], [0, 0, -8, -16, -40]))
gust = LB.fade(gust[:int(2.4 * SR)], 0.003, 0.6); gust = gust / np.abs(gust).max() * db(SPEECH + 4)
sc = LB.load(S3 + "fs-423707_8455865.mp3"); roll = LB.fade(LB.lp(sc[int(7.5 * SR):int(7.62 * SR)], 3000), 0.003, 0.06)
roll = roll / LB.rms(roll) * db(SPEECH - 16); roll = roll + LB.wet(roll, IR_SNOW, -14)
car = LB.load(S + "fs-843280_13282723.mp3", 41.0, 1.2); car = LB.fade(LB.lp(LB.hp(car, 100), 3500), 0.25, 0.4)
car = car / LB.rms(car) * db(SPEECH - 22)
Lb = (sn_l + ap * 0.9) * win + at(gust, CUT) * 0.9 + at(roll, CUT + 0.005) * 0.75 + at(car, CUT + 2.75) * 0.45
Rb = (sn_r + ap) * win + at(gust, CUT) + at(roll, CUT + 0.005) * 0.85 + at(car, CUT + 2.75) * 0.9
bed = np.stack([Lb, Rb], 1)
# the whole bed matched to the approved r10 airport (its scene stem over the shot, r10 master 4.60 > r12 4.30)
s10 = sf.read("sound/r10/stems/scene.wav", always_2d=True)[0]; o4 = J10["offsets"]["s4"]
ref = rdb(s10[int((o4 + 3.667 + 0.1) * SR):int((o4 + 7.127 - 0.1) * SR)]) - 0.3
bed = bed * db(ref - rdb(bed[int((CUT + 0.1) * SR):int((CUT + 3.36) * SR)]))
sf.write(D + "airport-bed.wav", bed.astype(np.float32), SR, subtype="FLOAT")
sf.write(D + "airport-line.wav", np.stack([line, line], 1).astype(np.float32), SR, subtype="FLOAT")
meta = dict(length_s=LEN, cut_into_airport_s=CUT, line_onset_s=LINE, line_end_s=round(L_end, 2),
            shot_end_range_s=[CUT + 4.0, CUT + 6.0], line_active_db=round(active(line), 1), bed_rms_db=round(rdb(bed), 1), bed_matched_to_r10_db=round(ref, 1),
            builder=["Insert the airport shot before her chair shot; lay airport-bed.wav + airport-line.wav with file t = 0.5 on the cut.",
                     "Cut the bed at the shot's end with a 20 ms fade; her room (the r13 scene stem from the old warm dip) follows on the cut.",
                     "Drop stems/voice-s4-phoneA.wav (her-shot phone copy of the same line); keep line B 'Aur haan, khaana bhi kha liya!' as phone on her shot.",
                     "Every later time shifts by the inserted length; the score: keep the S3 > S4 music running under the insert (no new cue), never a drop."])
json.dump(meta, open(D + "airport.json", "w"), indent=1); print(meta)
