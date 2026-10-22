"""Reel six v5 "Agli Diwali": sound-only cut, version C (2026-10-22), per MUSIC-PLAN.md.
Same sound as radio_v5.py (A/B) except: S7 held about 7 s, and the music is Scott Buckley "Home Was You" (CC BY 4.0)
as a cue list in HER world only: M1 her theme from S2 (sits alone with twenty diyas) to the dark screen in S4, drowned
by the 2022 platform and back on the one bowl; no music in S1, S2's flat or S5; M2 from her thumb ending the call to a
hard stop at the flame-out (tanpura on the same C); M3 the same opening notes over the empty step in S7, rung out.
Writes media/sfx/v5/timeline.json (C, the current timeline), radio-C.wav/.mp3, levels-C.json.
Usage: .venv-parler/bin/python projects/everyday-ai-diwali-safai-hi/media/sfx/make/radio_v6.py
"""
import json, subprocess, wave, re
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, lfilter
from scipy.ndimage import minimum_filter1d, uniform_filter1d

M = Path(__file__).resolve().parent; SFX = M.parent; MEDIA = SFX.parent; P = MEDIA.parent
FS = SFX / "src/freesound"; VOICE = MEDIA / "voice"; OUT = SFX / "v5"; OUT.mkdir(exist_ok=True)
TMP = Path("/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/aa401d33-36ae-47ec-9374-02cea2b8cd14/scratchpad/v5work")
TMP.mkdir(parents=True, exist_ok=True)
import argparse
_ap = argparse.ArgumentParser(description="radio-F: the reel on the section M clock with a swappable bed")
_ap.add_argument("--track", default=str(MEDIA / "music/candidates/bansuri-bhairav-alap-E.ogg"), help="bed track (any file ffmpeg reads)")
_ap.add_argument("--offset", type=float, default=0.0, help="track position at the bed's entry (16.64)")
_ap.add_argument("--return-from", type=float, default=None, help="track position for the return over the village (default: --offset)")
_ap.add_argument("--name", default="J", help="output name: radio-<name>.wav")
_ap.add_argument("--no-tension", action="store_true", help="leave out the tanpura tension layer (if the new track is not in E)")
ARGS = _ap.parse_args()
MUSIC = Path(ARGS.track)   # Sourabh's pick (2026-10-22): raga Bhairav alap, public domain, in E
SR = 48000
f = lambda n: FS / n

# ======================================================================================================
# STEP 1: TIMELINE
# ======================================================================================================
TV = json.loads((VOICE / "timing-v5.json").read_text())
B = {b["id"]: b for b in TV["beats"]}
def wend(bid, k=-1): return B[bid]["words"][k]["e"]      # word end inside the beat file
# R2 (STORYBOARD-v5.md section 0): trim pauses inside two beats, cut in true silence (or a -40 dB tail) with short
# equal-power crossfades. Ranges are FILE seconds found by energy (Whisper's word times are early in these two beats).
CUTS_R2 = {"02-agli-diwali": [(1.08, 1.43)],                 # Mummy's pause after "Amma..." -0.35 s
           "03-haan-haan": [(0.75, 1.05), (2.30, 2.45)]}      # after the soft laugh -0.30, before "theek hai" -0.15
BC = VOICE / "beats-c"; BC.mkdir(exist_ok=True)
def _rdw(fn):
    with wave.open(str(fn)) as w: return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float64) / 32768
def _wrw(fn, x):
    with wave.open(str(fn), "wb") as o:
        o.setnchannels(1); o.setframerate(48000); o.setsampwidth(2); o.writeframes((np.clip(x, -1, 1) * 32767).round().astype("<i2").tobytes())
for bid, cuts in CUTS_R2.items():
    x = _rdw(VOICE / B[bid]["file"]); xf = int(0.02 * 48000); words = [dict(w) for w in B[bid]["words"]]
    for a, b in sorted(cuts, reverse=True):
        ia, ib = int(a * 48000), int(b * 48000); fo = np.cos(np.linspace(0, np.pi / 2, xf)); fi = np.sin(np.linspace(0, np.pi / 2, xf))
        x = np.concatenate([x[:ia], x[ia:ia + xf] * fo + x[ib:ib + xf] * fi, x[ib + xf:]])
        for w in words:
            for k in ("s", "e"):
                if w[k] >= b: w[k] = round(w[k] - (b - a), 3)
                elif w[k] > a: w[k] = round(a, 3)
    _wrw(BC / f"{bid}.wav", x)
    B[bid] = {**B[bid], "file": f"beats-c/{bid}.wav", "duration": round(len(x) / 48000, 3), "words": words, "r2_cuts": cuts}
def wsta(bid, k=0): return B[bid]["words"][k]["s"]

scenes, voices, events, beds = [], [], [], []
def scene(sid, a, b, title, plays): scenes.append({"scene": sid, "start": round(a, 3), "end": round(b, 3), "title": title, "what_plays": plays})
def voice(bid, t, row, note=""):
    voices.append({"id": bid, "speaker": B[bid]["speaker"], "start": round(t, 3), "end": round(t + B[bid]["duration"], 3),
                   "file": B[bid]["file"], "row": row, "note": note}); return t + B[bid]["duration"]
def ev(t, kind, what, **kw): events.append({"t": round(t, 3), "kind": kind, "what": what, **kw})
def bed(name, a, b, what, **kw): beds.append({"bed": name, "from": round(a, 3), "to": None if b is None else round(b, 3), "what": what, **kw})

# ---- the clock: STORYBOARD-v5.md section M "New full clock" (supersedes L's times, keeps L's holds); transitions per C.
def flips(t_pages, settle, what):
    for k_, tp in enumerate(t_pages): ev(tp, "flip", f"{what}: calendar page {k_ + 1} of {len(t_pages)}, soft paper flick")
    if settle is not None: ev(settle, "settle", f"{what}: the last page settles, a softer tap")
# S1: frame 0 is the bag at night (flash-forward), then the 2019 morning
F0 = (0.0, 1.50, 2.30)                                # bag, dissolve 1.50 to 2.30 into the sunny packing courtyard
n1 = voice("01-bitiya", 0.30, "close, in the morning courtyard (no flash-forward; no J-cut)")
ev(0.05, "cloth", "packing: her good saree laid into the open zip travel bag, soft cloth")
ev(0.15, "bangles", "her bangles as she packs", seg=3.90, d=0.55, lv=-33)
ev(1.35, "zip_short", "packing: a short tug on the cheap bag's zip (in her pause after 'Bitiya...')")
cut_in = 4.40                                        # F1, after "Kuch din?"
m0 = 5.50
m_end = voice("02-agli-diwali", m0, "close, flat room")
cut_out = m0 + B["02-agli-diwali"]["words"][-1]["s"] + 0.23     # back to N3 on "pakka" (10.23)
ev(cut_in, "doorbell", "doorbell on the cut into the flat")
ev(m0 + 0.42, "mattress", "a mattress flop off screen (low, muffled)")
REACT1 = (m_end, 12.11)
n3e = voice("03-haan-haan", 12.19, "close")
AFTER1 = (15.14, 16.64)
click1 = 16.64
ev(click1, "keyclick", "the call ends on the dissolve to E: keypad click; the earpiece TV stops")
ev(15.95, "zip_shut", "one slow pull of the zip shut, 15.95 to about 16.40 (A4 into the B1 close-up)")
ev(16.83, "drag", "the zip travel bag dragged under the charpai on packed earth")
H1 = (17.64, 18.84)
F5, F4 = 18.84, 19.34; MD = 19.84; md_end = 20.34    # their Diwali; their noise falls away 19.84 to 20.34
ev(18.92, "shutter", "selfie shutter, laughter")
ev(19.40, "match_lost", "Mummy's door diya match, lost in the noise")
ev(19.62, "cracker_near", "a cracker right outside; falls away with their noise")
ev(20.70, "bangles", "bangles as she sits alone by the lit row (CF-1)", seg=16.30, d=0.8, lv=-41)
ev(21.05, "thud_far", "far flash 20.60, then the soft far thud")
Y1 = (21.34, 23.34); Y1x = (21.84, 22.84); flips([21.34, 21.94, 22.54], 23.14, "2019 to 2022 (2020, 2021, 2022)")
bed("s1_village", 0.0, F5 + 0.15, "2019 morning from frame 0: birds, village air; 0.3 s crossfade into their Diwali", fi=0.02, fo=0.3)
bed("s1_radio", 0.0, F5 + 0.15, "a neighbour's radio bhajan, far", fi=0.02, fo=0.3)
bed("flat", 0.0, click1, "THEIR flat: TV song, kids, chatter; tiny in her earpiece, full size 4.40 to 10.23 (0.25 s up, 0.3 s down)",
    full=[[cut_in, cut_out]], fu=0.25, fd=0.3, fi=0.02)
bed("flat2", F5 - 0.15, md_end, "THEIR Diwali: film song, voices, laughter; falls away 19.84 to 20.34", fi=0.3, fo=md_end - MD)
bed("s2_night", MD, Y1x[1], "her 2019 night: a cricket, children far off", fi=0.5, fo=Y1x[1] - Y1x[0])
scene("S1", 0.0, H1[0], "2019, the hook", "frame 0: the morning packing courtyard (birds, far bhajan, the flat tiny in her earpiece, cloth, bangles, a zip tug), her line close; flat full size 4.40 to 10.23; Mummy 5.50; reaction 10.61 to 12.11; haan haan 12.19; "
      "after-line 15.14 to 16.64; click 16.64; drag 16.83; the bed enters 16.64")
scene("H1", H1[0], H1[1], "2019 morning hold (1.2 s)", "birds, far radio")
scene("S2", F5, Y1[0], "2019, Diwali night", "their Diwali (selfie, door diya, cracker) falling away over the match dissolve "
      "19.84 to 20.34; her row of diyas, bangles, cricket, far children, far thud")
scene("Y1", Y1[0], Y1[1], "pages 2020, 2021, 2022", "three flicks 0.6 s apart and a settle; beds crossfade 21.84 to 22.84")
# S3 2022
ev(23.40, "bell", "far temple bell (establishing)", seg=0.60, lv=-41)
n4 = voice("04-munna", 23.84, "close")
WAIT2 = (30.94, 32.44)
swell_a, mama0 = 32.20, 32.70
ev(32.51, "horn", "train horn: the K1b swap, the swell")
mama_end = voice("05-mama", mama0, "phone band, shouting over the platform", "cut mid-word: the line drops")
ev(mama_end, "sit", "network drop: three tones (a hard SOUND event inside the shot)")
H2 = (mama_end, 43.52)
ev(41.24, "spoon_bowl", "H2: her steel spoon touches her steel bowl")
ev(42.20, "bell", "the bell, once more, far", seg=3.00, lv=-43)
Y2 = (43.52, 44.92); Y2x = (43.92, 44.62); flips([43.52, 44.44], 44.90, "2022 to 2024 (2023, 2024)")
bed("s3_cricket", Y1x[0], Y2x[1], "2022: a cricket (467099), low", fi=Y1x[1] - Y1x[0], fo=Y2x[1] - Y2x[0])
bed("stir", Y1x[1] - 0.3, WAIT2[0] + 0.3, "ladle stirring the brass pot (establishing and under her line)")
bed("platform", 23.70, mama_end, "THEIR platform, tiny in her earpiece (through her line and her wait), then the flood", swell=[swell_a, mama0])
scene("S3", Y1[1], mama_end, "2022, Mama: ek din", "stir, far bell, cricket; platform tiny; the swell and horn 32.20 to "
      "32.70; flood under Mama; the drop 37.52: three network tones")
scene("H2", H2[0], H2[1], "2022 hold", "cricket; spoon 41.24; far bell 42.20")
scene("Y2", Y2[0], Y2[1], "pages 2023, 2024", "two flicks and a settle; beds crossfade 43.92 to 44.62")
# S4 2024
ev(45.15, "comb", "comb stroke", seg=7.45)
ev(45.75, "comb", "comb, second stroke", seg=8.50)
ev(46.54, "tap", "one careful finger on the green circle")
n6 = voice("06-video-call", 46.59, "close")
WAIT3 = (52.62, 54.12)
beta_end = voice("07-pakka", 54.15, "phone band, a cracker behind him")
REACT3 = (beta_end, 58.63)
ev(57.25, "boys", "in the earpiece: his friends laughing (her reaction hold)")
ev(57.90, "shutter_tiny", "group selfie shutter, tiny")
ev(59.00, "cracker_tiny", "a cracker; the call ends under it")
call4_end = 59.38; ev(call4_end, "endbeep", "call-end beeps, tiny")
later, hum_end = 59.73, 62.53
ev(later, "hum_on", "CF-3 and PW: the propped phone's faint hum (the 11:58 to 11:59 tick is silent)")
ev(hum_end, "hum_off", "the screen goes dark: the hum stops")
H3 = (hum_end, 65.53)
Y3 = (65.53, 66.93); Y3x = (65.93, 66.63); flips([65.53, 66.13], 66.73, "2024 to 2026 (2025, 2026)")
bed("s4_cricket", Y2x[0], Y3x[1], "2024: a cricket, nothing else near", fi=Y2x[1] - Y2x[0], fo=Y3x[1] - Y3x[0])
bed("low_flames", later, Y3x[1], "the four low diya flames, a faint flutter (H3)", fi=1.0, fo=Y3x[1] - Y3x[0])
bed("beta_world", 46.65, call4_end, "THEIR world: crackers, a speaker, boys laughing (her earpiece; through her wait and reaction)")
bed("hum", later, hum_end, "phone hum (synthesized, faint, unsteady)")
scene("S4", Y2[1], hum_end, "2024, Beta: bas video call", "comb, cricket, tap; crackers tiny; Beta 54.15; laughter "
      "through her reaction; call ends 59.38; hum 59.73 to 62.53 (CF-3, PW clock)")
scene("H3", H3[0], H3[1], "2024 hold: the dark wait", "cricket and the low flames")
scene("Y3", Y3[0], Y3[1], "pages 2025, 2026", "two flicks and a settle; beds crossfade 65.93 to 66.63")
# S5 2026
for k, tk in enumerate((67.93, 68.38, 68.91)):
    ev(tk, "key", "soft key tone (her one finger)", digit="947"[k])
papa_end = voice("08-pranaam", 69.23, "phone band, party behind him")
REACT5 = (papa_end, 76.68)
n9_end = voice("09-rehne-do", 76.68, "close")
AFTER5 = (84.13, 85.93)
thumb = 85.93
ev(thumb, "keyclick", "HARD: she ends the call with her thumb; their world never comes back")
H4 = (86.73, 89.73)
LY, DC = 89.73, 95.73
s6 = LY; tan_in = 90.73; rise = 94.50; lean = 96.00; flame_out = 97.53
ev(90.85, "cricket_once", "a cricket, once")
ev(lean, "gust", "gust: the flame leans and recovers")
ev(96.60, "gutter", "the flame gutters, shrinking and flickering low, to 97.40")
ev(97.30, "gust_out", "the last small gust: it takes the flame and dies with it (to 97.83)")
ev(flame_out, "flame_out", "FLAME OUT: the tanpura layer and pulse release (0.4 s); the bansuri resolves on one long Sa, ringing out about 3 s")
TEN = {"in": papa_end - 5.45, "tan_e2_in": tan_in, "pulse": [flame_out - 8.0, flame_out], "peak": flame_out - 0.13}
bed("breeze", Y3x[0], 100.93, "2026: breeze in the neem; rises from 94.50, gusts; after the flame a night breeze under the smoke, crossfading at 100.53 into the empty house's wind",
    fi=Y3x[1] - Y3x[0], rise=rise)
bed("papa_world", 69.00, thumb, "THEIR world: a crowd, a song, 'Happy Diwali!' (451445), in her earpiece through her "
    "reaction and her line; dies on the click")
bed("flutter", LY, flame_out, "the flame's flutter, close; gutters 96.60 to 97.40")
scene("S5", Y3[1], thumb, "2026: Bas aise hi phone kiya tha", "keys; breeze; the party tiny; Papa 69.23 (the tension layer "
      "starts under the bansuri); 2.0 s reaction; her answer 76.68; 1.8 s after; HARD click 85.93")
scene("D2", thumb, H4[0], "the end key", "breeze")
scene("H4", H4[0], H4[1], "2026 hold: the phone in her lap", "breeze; the layer grows")
scene("S6", LY, flame_out + 1.0, "she lies down, the wind takes the flame", "flutter, cricket once, the second tanpura "
      "(E2) 90.73, breeze rising 94.50, soft low pulse in the last 8 s, gust 96.00, gutter, FLAME OUT 97.53: the tanpura and "
      "pulse release; the bansuri's last long Sa rings out under the smoke; breeze, cricket 98.60, far cracker 99.60; breeze only, falling, to 102.03")
# section O ending: the smoke (97.53 to 100.53, as N), then the empty house: no music; a wall clock (one real recording,
# 830193, about one tick a second, no loop) heard through the shut door, close on the clock shot, receding, low under the
# narrator; a little wind; the narrator slot 112.13 to about 124.13 is EMPTY until the new take arrives
ev(98.60, "cricket_once", "one cricket under the smoke")
ev(99.60, "cracker_far", "one very soft far cracker from another house")
flips([100.63], None, "2026 to 'Agli Diwali' (one page, on the door shot)")
O = {"O1_door": (100.53, 103.03), "O2_tulsi": (103.03, 105.33), "O3_clock": (105.33, 107.83), "O4_pot": (107.83, 110.13), "O5_bag": (110.13, 122.35)}
NARR_SLOT = (112.13, 121.35)                          # the new shorter take: last sound 121.35, 1.0 s tail
CLOCK = {"file": "fs-830193_843915.mp3", "file_from": 0.0, "from": 100.53, "to": 122.05,
         "perspective_db_pre_master": [[100.53, -60], [101.10, -44], [105.08, -44], [105.58, -36], [107.58, -36], [108.08, -43],
                                       [111.80, -43], [112.13, -46], [116.40, -46], [119.40, -80], [122.05, -80]],
         "muffled_until": 105.33, "muffled_from": 107.83, "tick_times": [round(101.59 + k * 1.0013, 2) for k in range(18)], "what": "distant through the door (low-passed) O1 and O2; close and clear on O3; receding O4; very low under the narrator, falling away under his question (gone by 119.40)"}
bed("clock", CLOCK["from"], CLOCK["to"], "the wall clock: " + CLOCK["what"])
bed("house_wind1", 100.33, 112.43, "a little wind outside the shut house (843000)", fi=0.5, fo=0.5)
bed("house_wind2", 112.13, 121.90, "a little wind under the narrator slot (865353), fading", fi=0.3, fo=2.0)
total = 122.35                                        # 1.0 s after the narrator's last sound (121.35)
scene("N1", flame_out, 100.53, "the smoke", "the bansuri's long Sa rings out; breeze; cricket 98.60; far cracker 99.60")
TITLES = {"O1_door": "the shut door, padlock", "O2_tulsi": "the dead tulsi", "O3_clock": "the clock and her shelf",
          "O4_pot": "the upturned pot, unused diyas", "O5_bag": "the bag at night; narrator slot"}
PLAYS = {"O1_door": "no music; the clock far through the door; a little wind; page flick 100.63",
         "O2_tulsi": "the clock far; wind", "O3_clock": "the clock close and clear (the second hand steps on each tick)",
         "O4_pot": "the clock receding; wind", "O5_bag": "2.0 s, then the narrator 112.13 to 121.35, dry; the clock very low, gone under his question; fade 121.55 to 122.35"}
for k_, (a_, b_) in O.items(): scene(k_.split("_")[0], a_, b_, TITLES[k_], PLAYS[k_])
# the sad narrator beat in the slot, dry and close; word onsets measured from its waveform (Whisper's times were wrong):
# "share" file 4.70 (the "sh" burst), "Comment" 9.30 (the k after the pause), "follow" 10.44 (the f after the pause)
B["10-narrator-sad"] = {"id": "10-narrator-sad", "speaker": "NARRATOR", "file": "beats/10-narrator-sad.wav", "duration": 9.379,
                        "words": [{"k": "share", "s": 3.30, "e": 3.58}, {"k": "comment", "s": 7.88, "e": 8.20}, {"k": "follow", "s": 8.56, "e": 8.90}]}
NAR0 = NARR_SLOT[0]
nar_end = voice("10-narrator-sad", NAR0, "narrator, sad, dry, close")
NAR_WORDS = {w["k"]: round(NAR0 + w["s"], 2) for w in B["10-narrator-sad"]["words"]}
QUESTION = (round(NAR0 + 4.40, 2), round(NAR0 + 7.30, 2))      # "Aapki Nani ki kaunsi baat aaj bhi yaad hai?"
ZERO = [[122.05, total]]
MUSIC_BUS = {"track": "Bansuri sample E bass (raga Bhairav alap), Prithoo, Wikimedia Commons, public domain",
    "file": "media/music/candidates/bansuri-bhairav-alap-E.ogg",
    "in": 16.64, "fade_in": 1.5, "under_speech": -11, "hard_stop": flame_out, "level_shift": 8, "level_cap": -2, "flood": -24,
    "resolve": {"at": flame_out, "file": 89.45, "dur": 3.0, "xfade": 0.4, "decay": 1.4, "what": "the alap's long Sa (E4, file 89.45 to 92.45), its natural decay faded over the last 1.4 s"},
    "levels": [[16.64, -14], [H1[0], -11], [F5, -16], [MD, -11], [Y1[0], -12], [Y1[1], -14], [WAIT2[0], -14],
               [swell_a - 0.1, -14], [mama0 + 0.4, -32], [mama_end, -32], [mama_end + 1.5, -10], [Y2[0], -12], [Y2[1], -14],
               [WAIT3[0], -14], [REACT3[0], -14], [later, -11], [hum_end, -9], [Y3[0], -12], [Y3[1], -14],
               [REACT5[0], -14], [n9_end - 7.4, -20], [AFTER5[0], -11], [thumb - 0.05, -11], [thumb + 0.05, -15], [thumb + 0.6, -15],
               [H4[0], -12], [LY, -13], [95.00, -12], [97.40, -11], [flame_out, -11], [flame_out + 3.0, -11]],
    "tension": {"in": 69.23, "e2_in": tan_in, "pulse": [round(flame_out - 8.0, 3), flame_out], "peak": round(flame_out - 0.13, 3),
                "cut": flame_out, "curve_db_under_sp": [[69.23, -24], [72.00, -15], [76.00, -13], [80.00, -11.5], [84.13, -10], [89.73, -8], [95.73, -5], [97.40, -3]],
                "release": 0.4, "what": "tanpura 153262 retuned C# to E from the 2026 call; tanpura 148850 (E2) from 90.73; slowly opening low-pass; "
                        "a soft low pulse (lub-dub, 58 bpm) only in the last 8 s; peaks a breath before the flame; released over 0.4 s at the flame"}}
TL = {"reel": "six, v5 Agli Diwali, section O ending (122.35 s): radio-J (the empty house, the clock, the shorter sad narrator take)", "total": total, "sr": SR,
      "scenes": scenes, "voices": voices, "events": sorted(events, key=lambda e: e["t"]), "beds": beds,
      "cuts": {"S1_cut_in": round(cut_in, 3), "S1_cut_out": round(cut_out, 3), "S2_match_dissolve": [MD, md_end], "holds": {"react1": REACT1, "after1": AFTER1, "H1": H1, "wait2": WAIT2, "H2": H2, "wait3": WAIT3, "react3": REACT3, "H3": H3, "react5": REACT5, "after5": AFTER5, "H4": H4},
               "S3_swell": [round(swell_a, 3), mama0], "S3_drop": round(mama_end, 3), "S4_call_end": call4_end,
               "S4_later": later, "S4_dark": hum_end, "frame0": list(F0), "S5_thumb": thumb, "S6_flame_out": flame_out,
               "year_dissolves": [list(Y1), list(Y2), list(Y3)], "year_picture_dissolves": [list(Y1x), list(Y2x), list(Y3x)], "smoke": [flame_out, 100.53], "house_shots": O, "narrator_slot": NARR_SLOT, "clock": CLOCK, "narrator_words": NAR_WORDS, "narrator_question": QUESTION},
      "digital_zero": [[round(a, 3), round(b, 3)] for a, b in ZERO], "music_bus": MUSIC_BUS,
      "notes": "Times in reel seconds on the section M clock. Voice 'start' is the beat file start. Older cuts: timeline-D.json (L), timeline-C.json, timeline-AB.json."}
(OUT / "timeline.json").write_text(json.dumps(TL, indent=1))
TC = {"note": "Reel six voice timing on the section M clock. Words carry times only (no text); flap from the "
              "waveform phrases in STORYBOARD-v5.md, not from these Whisper word times.",
      "total": total, "beats": [{"id": v["id"], "speaker": v["speaker"], "start": v["start"], "end": v["end"], "file": v["file"],
      "r2_cuts": B[v["id"]].get("r2_cuts", []), "words": [{"k": k, "s": w["s"], "e": w["e"]} for k, w in enumerate(B[v["id"]]["words"])]}
      for v in voices]}
(VOICE / "timing-v5e.json").write_text(json.dumps(TC, indent=1))
print(f"timeline: total {total:.2f}s")
for s_ in scenes: print(f"  {s_['scene']} {s_['start']:6.2f} to {s_['end']:6.2f}  {s_['title']}")

# ======================================================================================================
# STEP 2: RENDER (reads only timeline.json)
# ======================================================================================================
TL = json.loads((OUT / "timeline.json").read_text())
T = TL["total"]; N = int(round(T * SR))
E = {}                                                  # kind -> list of events
for e in TL["events"]: E.setdefault(e["kind"], []).append(e)
BD = {b["bed"]: b for b in TL["beds"]}; CU = TL["cuts"]
VO = {v["id"]: v for v in TL["voices"]}

def rd(fn, a=0.0, d=None, ch=1, rate_mul=None):
    af = []
    if rate_mul: af = ["-af", f"asetrate={44100 * rate_mul:.1f},aresample={SR}"]
    cmd = ["ffmpeg", "-v", "error", "-ss", str(a)] + (["-t", str(d)] if d else []) + ["-i", str(fn)] + af + ["-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, "<f4").astype(np.float64)
    return x.reshape(-1, ch) if ch > 1 else x
def wr(fn, x):
    x = x if x.ndim == 2 else x[:, None]
    with wave.open(str(fn), "wb") as o:
        o.setnchannels(x.shape[1]); o.setframerate(SR); o.setsampwidth(2)
        o.writeframes((np.clip(x, -1, 1) * 32767).round().astype("<i2").tobytes())
def band(x, lo, hi, order=2):
    sos = []
    if lo: sos.append(butter(order, lo, "highpass", fs=SR, output="sos"))
    if hi: sos.append(butter(order, hi, "lowpass", fs=SR, output="sos"))
    return sosfilt(np.vstack(sos), x, axis=0)
_B1, _A1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
_B2, _A2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
def lufs(x):                                           # ungated K-weighted loudness of the segment (good for sounds)
    x = x if x.ndim == 2 else x[:, None]; k = lfilter(_B2, _A2, lfilter(_B1, _A1, x, axis=0), axis=0)
    return -0.691 + 10 * np.log10((k ** 2).mean(axis=0).sum() + 1e-20)
def gated(x):                                          # speech loudness: mean of 400 ms blocks above -50
    x = x if x.ndim == 2 else x[:, None]; k = lfilter(_B2, _A2, lfilter(_B1, _A1, x, axis=0), axis=0)
    h = int(0.4 * SR); bl = [(k[i:i + h] ** 2).mean(0).sum() for i in range(0, len(k) - h, h // 4)]
    bl = np.array([v for v in bl if -0.691 + 10 * np.log10(v + 1e-20) > -50]); return -0.691 + 10 * np.log10(bl.mean() + 1e-20)
def at(x, target, meas=lufs): return x * 10 ** ((target - meas(x)) / 20)
def db(v): return 10 ** (v / 20)
def plimit(x, ceil_db, win=0.004):                     # lookahead peak limiter on one stem (taming hits at the source)
    c = db(ceil_db); a = np.abs(x) if x.ndim == 1 else np.abs(x).max(1)
    need = np.minimum(1.0, c / (a + 1e-12)); w = int(win * SR)
    g = uniform_filter1d(minimum_filter1d(need, 2 * w + 1), w + 1)
    g = uniform_filter1d(minimum_filter1d(g, int(0.03 * SR)), int(0.02 * SR))   # 30 ms hold, gentle release
    return x * (g if x.ndim == 1 else g[:, None])
def vcomp(fn):                                         # light voice compression, about 3 dB on the loud syllables
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(fn), "-af",
        "acompressor=threshold=-22dB:ratio=2.5:attack=4:release=90:makeup=1", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
        capture_output=True, check=True).stdout, "<f4").astype(np.float64)
def fades(x, fi=0.005, fo=0.03):
    x = x.copy(); a, b = int(fi * SR), int(fo * SR)
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x
def place(dst, x, t):
    a = int(round(t * SR)); s = max(0, -a); a = max(0, a); b = min(len(dst), a + len(x) - s)
    if b > a: dst[a:b] += x[s:s + b - a]
def env(points, n=N):                                  # cosine-eased dB envelope over the reel
    tt = np.arange(n) / SR; out = np.full(n, float(points[0][1]))
    for (ta, da), (tb, dbb) in zip(points, points[1:]):
        m = (tt >= ta) & (tt < tb)
        if tb > ta: u = (tt[m] - ta) / (tb - ta); out[m] = da + (dbb - da) * (1 - np.cos(np.pi * u)) / 2
    out[tt >= points[-1][0]] = points[-1][1]
    return 10 ** (out / 20)
def gate(a, b, fi=0.005, fo=0.005, n=N):              # hard window (a few ms anti-click only)
    w = np.zeros(n); ia, ib = int(round(a * SR)), int(round(b * SR)); w[ia:ib] = 1
    x, y = int(fi * SR), int(fo * SR)
    if x: w[ia:ia + x] *= np.linspace(0, 1, x)
    if y: w[ib - y:ib] *= np.linspace(1, 0, y)
    return w
def ir(rt, lo=200, hi=6000, seed=3, pre=0.006):
    n = int(rt * SR); rng = np.random.default_rng(seed)
    h = rng.standard_normal(n) * np.exp(-6.9 * np.arange(n) / n); h = band(h, lo, hi)
    h = np.concatenate([np.zeros(int(pre * SR)), h]); h[0] = 0
    for ms, g in ((7, .5), (11, .35), (17, .25), (23, .18)): h[int(ms * SR / 1000) + int(pre * SR)] += g * np.abs(h).max()
    return h / np.sqrt((h ** 2).sum())
def wet(x, h, under_db):
    w = fftconvolve(x, h)[:len(x)]; w = w * db(lufs(x) - under_db - lufs(w)) if np.any(x) else w
    return x + w
IR_YARD, IR_FLAT = ir(0.30, 250, 5000, 5), ir(0.50, 200, 6000, 9)
def phone(x, drive=2.0, lo=300, hi=3400):             # phone band: 300 to 3400 Hz, a little tanh grit
    y = band(x, lo, hi, 4); pk = np.abs(y).max() + 1e-9
    return np.tanh(drive * y / pk) * pk / np.tanh(drive)
def earpiece(x):                                       # what leaks out of a phone held to her ear: thin and tiny
    y = band(x, 450, 3000, 4); pk = np.abs(y).max() + 1e-9
    return np.tanh(3.0 * y / pk) * pk / np.tanh(3.0)
def pink(n, seed):
    rng = np.random.default_rng(seed); w = rng.standard_normal(n)
    return lfilter([0.049922035, -0.095993537, 0.050612699, -0.004408786], [1, -2.494956002, 2.017265875, -0.522189400], w)
def seg_n(a, b): return slice(int(round(a * SR)), int(round(b * SR)))

SP = -20.0                                             # speech reference (LUFS) before the master gain
st = {k: np.zeros(N) for k in ("voice", "phone_voice", "nani_world", "their_full", "leak", "foley", "tanpura")}
lv = {}

# ---------------- VOICES
vo_mask = np.zeros(N)                                  # speech activity, for music ducking
for v in TL["voices"]:
    x = vcomp(VOICE / v["file"]); sp = v["speaker"]
    if sp in ("MAMA", "BETA", "PAPA"):
        y = phone(band(x, 80, None)); target = SP - 2.0 if sp == "MAMA" else SP - 3.5
        y = at(y, target, gated)
        n = pink(len(y) + int(0.3 * SR), hash(sp) % 99); n = band(n, 300, 3400, 4)
        n = at(n, target - 30) * env([(0, -60), (0.08, 0), (len(n) / SR - 0.1, 0), (len(n) / SR, -60)], len(n))
        if v["id"] == "05-mama":                           # the line drops: noise dies with the voice
            n = n[:len(y)]; y[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))
        place(st["phone_voice"], y, v["start"]); place(st["phone_voice"], n, v["start"] - 0.1 if v["id"] != "05-mama" else v["start"])
    elif sp == "MUMMY":                                    # close in the flat; her tail after the cut is in Nani's earpiece
        y = at(wet(band(x, 80, None), IR_FLAT, 15), SP, gated); c = B[v["id"]]["words"][-1]["e"] + 0.02; ic = int(c * SR)   # "pakka" stays whole and close; only the flat dies on the cut
        full = y.copy(); full[ic:] = 0; full[ic - 120:ic] *= np.linspace(1, 0, 120)
        tail = y.copy(); tail[:ic] = 0
        gl = db(SP - 30 - lufs(earpiece(y)))
        place(st["voice"], full, v["start"]); place(st["leak"], earpiece(tail) * gl, v["start"])
    elif sp == "NARRATOR":
        place(st["voice"], at(band(x, 80, None), SP, gated), v["start"])
    else:                                                  # NANI: dry and close, a touch of her courtyard
        y = at(wet(band(x, 80, None), IR_YARD, 21), SP, gated)
        place(st["voice"], y, v["start"])
    e = np.abs(x); h = int(0.05 * SR); r = np.sqrt(np.convolve(x ** 2, np.ones(h) / h, "same"))
    act = (20 * np.log10(r + 1e-9) > -42).astype(float); place(vo_mask, act, v["start"])
vo_mask = np.clip(vo_mask, 0, 1)
for k in ("voice", "phone_voice"): st[k] = plimit(st[k], -7.0)
def mseg(a, n):
    ia = int(round(a * SR)); m = vo_mask[ia:ia + n]
    return np.concatenate([m, np.zeros(n - len(m))])

# ---------------- ONE-SHOT SOUNDS
def one(fn, a, d, target, lo=None, hi=None, fi=0.004, fo=0.03, rate=None, cap=-14):
    x = rd(f(fn), a, d, rate_mul=rate); x = band(x, lo, hi) if (lo or hi) else x
    return plimit(fades(at(x, target), fi, fo), cap)
def put(stem, x, t, room=None, under=18):
    if room is not None: x = wet(np.concatenate([x, np.zeros(int(0.4 * SR))]), room, under)
    place(st[stem], x, t)

for e in E.get("knot", []):
    put("foley", one("fs-428337_8617763.mp3", 0.0, 0.5, -24, 90, 9000, 0.002, 0.08), e["t"] - 0.01, IR_YARD, 20)
    put("foley", one("fs-517849_11074083.mp3", 1.10, 0.45, -36, 120, 6000), e["t"] + 0.05, IR_YARD, 20)
for e in E.get("bangles", []):
    put("foley", one("fs-175435_3263046.mp3", e["seg"], e["d"], e["lv"], 600, 12000, 0.01, 0.15), e["t"], IR_YARD, 20)
for e in E.get("doorbell", []):
    put("their_full", one("fs-786690_16816366.mp3", 0.10, 1.1, -24, 300, 9000, 0.004, 0.35, cap=-11), e["t"], IR_FLAT, 12)
for e in E.get("mattress", []):
    put("their_full", one("fs-428337_8617763.mp3", 0.0, 0.6, -40, 60, 1200, 0.002, 0.1), e["t"], IR_FLAT, 8)   # off screen: -7 dB, low-passed 1.2 kHz, wetter
for e in E.get("keyclick", []):
    put("foley", one("fs-498823_2769056.mp3", 0.15, 0.2, -36, 400, 5000, 0.002, 0.02), e["t"])
for e in E.get("drag", []):
    put("foley", one("fs-517849_11074083.mp3", 2.30, 0.75, -38, 100, 3500, 0.03, 0.2), e["t"], IR_YARD, 20)
for e in E.get("sparrow", []):
    put("nani_world", one("fs-628949_3311539.mp3", 1.62, 0.30, -44, 1500, 9000, 0.01, 0.08), e["t"], IR_YARD, 16)
for e in E.get("match_lost", []):
    put("their_full", one("fs-181571_1857065.mp3", 0.08, 1.2, -38, 300, 9000, 0.002, 0.2), e["t"], IR_FLAT, 12)
for e in E.get("shutter", []):
    put("their_full", one("fs-636540_13523213.mp3", 0.36, 0.5, -30, 500, 10000, 0.002, 0.05), e["t"])
for e in E.get("cracker_near", []):
    put("their_full", one("fs-414515_2247456.mp3", 0.25, 1.6, -20, 60, 8000, 0.002, 0.2, cap=-8), e["t"])
for e in E.get("match", []):                             # strike at file 1.94 s, then the flare and wick
    put("foley", one("fs-464099_8644110.mp3", 1.80, 2.4, -31, 150, 12000, 0.004, 0.5), e["t"] - 0.14, IR_YARD, 22)
for e in E.get("thud_far", []):
    put("nani_world", one("fs-414515_2247456.mp3", 0.25, 2.2, -45, 40, 350, 0.02, 0.6), e["t"])
FLIPS = [0.16, 1.66, 2.96, 4.09]                       # 656546 (IENBA "Page Turn", CC0): four separate soft page turns
for k_, e in enumerate(E.get("flip", [])):               # the flipping calendar: soft paper, each page different
    seg = FLIPS[k_ % 4] - 0.08; rate = 2 ** (((k_ * 7) % 5 - 2) / 12 * 0.5)     # +-1 semitone, never the same twice in a row
    put("foley", one("fs-656546_9616576.mp3", seg, 0.55, -40 + ((k_ * 3) % 5 - 2) * 0.8, 300, 8000, 0.003, 0.12,
                     rate=rate * 48000 / 44100), e["t"] - 0.08, IR_YARD, 22)   # the file is 48 kHz; rd() assumes 44.1
for e in E.get("settle", []):                            # the last page settles: the old tick, softer
    put("foley", one("fs-842183_13307919.mp3", 0.22, 0.30, -43, 300, 7000, 0.002, 0.06), e["t"] - 0.1)
for e in E.get("cloth", []):                             # soft fabric (850704)
    put("foley", one("fs-850704_9616576.mp3", 0.3, 0.5, -42, 200, 6000, 0.05, 0.15), e["t"], IR_YARD, 20)
for e in E.get("zip_short", []):                         # 212180 (OwlStorm "Bag Zipper", CC0): one short pull, file 1.72 s
    put("foley", one("fs-212180_140737.mp3", 1.72, 0.50, -42, 300, 9000, 0.01, 0.12), e["t"], IR_YARD, 20)
for e in E.get("zip_shut", []):                          # 212180: the other full pull, file 5.32 s
    put("foley", one("fs-212180_140737.mp3", 5.33, 0.42, -38, 300, 9000, 0.01, 0.06, rate=0.92), e["t"], IR_YARD, 24)   # slowed 8 %: 0.46 s
for e in E.get("tick", []):                              # the same paper tick every year
    put("foley", one("fs-842183_13307919.mp3", 0.22, 0.30, -36, 300, 9000, 0.002, 0.06), e["t"] - 0.1)
for e in E.get("bell", []):
    put("nani_world", one("fs-271627_4939125.mp3", e["seg"], 2.6, e["lv"], 200, 3500, 0.01, 1.2), e["t"], IR_YARD, 8)
for e in E.get("horn", []):
    pass                                                 # rendered inside the platform world (below)
for e in E.get("spoon_bowl", []):                        # 507104 steel bowl hit, onset at file 0.25 s
    put("foley", one("fs-507104_7554526.mp3", 0.20, 0.75, -40, 300, 10000, 0.003, 0.25), e["t"] - 0.05, IR_YARD, 18)
for e in E.get("comb", []):
    put("foley", one("fs-455272_6914866.mp3", e["seg"], 0.7, -41, 300, 6000, 0.03, 0.2), e["t"], IR_YARD, 20)
for e in E.get("tap", []):
    put("foley", one("fs-498823_2769056.mp3", 0.17, 0.08, -48, 200, 2500, 0.002, 0.02), e["t"])
for e in E.get("key", []):                               # soft DTMF key tone through the keypad's tiny speaker
    lo_hi = {"9": (852, 1477), "4": (770, 1209), "7": (852, 1209)}[e["digit"]]
    tt = np.arange(int(0.11 * SR)) / SR; x = sum(np.sin(2 * np.pi * fq * tt) for fq in lo_hi)
    put("foley", fades(at(earpiece(x), -42), 0.004, 0.02), e["t"])
for e in E.get("sit", []):                               # SIT: 913.8, 1370.6, 1776.7 Hz; 274, 274, 380 ms
    t0 = e["t"] + 0.12
    for fq, d in ((913.8, 0.274), (1370.6, 0.274), (1776.7, 0.380)):
        tt = np.arange(int(d * SR)) / SR; x = fades(np.sin(2 * np.pi * fq * tt), 0.004, 0.006)
        put("foley", at(earpiece(x), -37), t0); t0 += d + 0.03
for e in E.get("endbeep", []):
    for k in range(2):
        tt = np.arange(int(0.12 * SR)) / SR; put("leak", fades(at(earpiece(np.sin(2 * np.pi * 425 * tt)), -47), 0.004, 0.01), e["t"] + k * 0.22)
for e in E.get("dove", []):
    put("nani_world", one("fs-795558_14886990.mp3", 2.35, 1.3, -41, 250, 2500, 0.08, 0.4), e["t"], IR_YARD, 8)
for e in E.get("flame_out", []):
    pass                                                 # no puff file: the gust and the flutter carry it, then silence

# ---------------- BEDS (each its own recording, unlooped, drifting)
def bedx(fn, a, d, target, lo=None, hi=None, rate=None, meas=lufs):
    x = rd(f(fn), a, d, rate_mul=rate); x = band(x, lo, hi) if (lo or hi) else x
    x = at(x, target, meas); n = int(round(d * SR))
    if len(x) < n:                                     # source shorter than the span: fade its tail, then nothing (never loop)
        k = min(len(x), SR); x = x.copy(); x[-k:] *= np.cos(np.linspace(0, np.pi / 2, k)) ** 2
        x = np.concatenate([x, np.zeros(n - len(x))])
    return x[:n]
def DR(x, *a): return x * drift(len(x), *a)
def drift(n, seed, depth=3.0, rate=0.15):              # slow random level drift, so beds breathe
    rng = np.random.default_rng(seed); k = int(n / SR * rate) + 3
    pts = rng.uniform(-depth, depth, k); u = np.linspace(0, k - 1, n)
    return db(np.interp(u, np.arange(k), pts))

def B_(name): return BD[name]
def win(b, n): return b.get("fi", 0.005), b.get("fo", 0.005)
# 2019 morning (carries H1), crossfading into the flat at F4
b = B_("s1_village"); d = b["to"] - b["from"]
x = DR(bedx("fs-553079_2161107.mp3", 457.0, d, -50, 120, 9000), 11); place(st["nani_world"], fades(x, b["fi"], b["fo"]), b["from"])
b = B_("s1_radio"); d = b["to"] - b["from"]
x = bedx("fs-794589_17054918.mp3", 1.0, d, -56, 350, 2600); x = wet(x, ir(0.6, 300, 3000, 21), 6)
place(st["nani_world"], fades(x * drift(len(x), 12, 2), b["fi"], b["fo"]), b["from"])
# THEIR flat (S1): full size between the cuts with soft ramps (0.25 s up, 0.3 s down), tiny in the earpiece otherwise
b = B_("flat"); d = b["to"] - b["from"]
tvsong = wet(bedx("fs-728135_6523125.mp3", 3.0, d, -26, 150, 7000), IR_FLAT, 10)
kids = wet(bedx("fs-625344_3921263.mp3", 0.5, d, -28, 150, 9000), IR_FLAT, 10)
chat = bedx("fs-438376_2524442.mp3", 2.0, d, -32, 150, 7000)
flat = tvsong + kids + chat
a_in, a_out = CU["S1_cut_in"] - b["from"], CU["S1_cut_out"] - b["from"]
fw = env([(0, -80), (a_in, -80), (a_in + b["fu"], 0), (a_out, 0), (a_out + b["fd"], -80), (d, -80)], len(flat))
duck = 1 - 0.45 * mseg(b["from"], len(flat))
place(st["their_full"], flat * fw * duck, b["from"])
tiny = fades(at(earpiece(flat), -43) * np.clip(1 - fw, 0, 1), b.get("fi", 0.005), 0.0)
tiny[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))          # the click (off picture) ends the call
place(st["leak"], tiny, b["from"])
# THEIR Diwali (S2): 0.3 s crossfade in, falls away over the 0.5 s match dissolve
b = B_("flat2"); d = b["to"] - b["from"]
x = bedx("fs-728135_6523125.mp3", 20.0, d, -24, 120, 8000) + bedx("fs-438376_2524442.mp3", 22.0, d, -27, 150, 8000) \
    + bedx("fs-625344_3921263.mp3", 8.0, d, -31, 200, 9000)
place(st["their_full"], fades(wet(x, IR_FLAT, 12), b["fi"], b["fo"]), b["from"])
# the cracker and shutter are one-shots in their_full: fade them with the dissolve too
md0, md1 = CU["S2_match_dissolve"]; i0, i1 = int(md0 * SR), int(md1 * SR)
st["their_full"][i0:i1] *= np.cos(np.linspace(0, np.pi / 2, i1 - i0)) ** 2; st["their_full"][i1:i1 + int(4 * SR)] = 0
# her 2019 night
b = B_("s2_night"); d = b["to"] - b["from"]
x = bedx("fs-130412_2373374.mp3", 20.0, d, -53, 1500, 9000) + bedx("fs-625344_3921263.mp3", 12.0, d, -58, 200, 1500)
place(st["nani_world"], fades(x * drift(len(x), 13, 2), b["fi"], b["fo"]), b["from"])
# 2022
b = B_("s3_cricket"); d = b["to"] - b["from"]
place(st["nani_world"], fades(DR(bedx("fs-467099_1661766.mp3", 30.0, d, -54, 2000, 9000), 14, 3), b["fi"], b["fo"]), b["from"])
b = B_("stir"); d = b["to"] - b["from"]
x = wet(bedx("fs-772079_2397507.mp3", 1.0, d, -42, 150, 7000), IR_YARD, 18)[:int(d * SR)]
place(st["foley"], fades(x * (1 - 0.5 * mseg(b["from"], len(x))), 0.6, 0.25), b["from"])
b = B_("platform"); d = b["to"] - b["from"]
plat = bedx("fs-566506_753542.mp3", 2.0, d, -26, 100, 8000) + bedx("fs-684835_4627405.mp3", 1.0, d, -33, 200, 6000)
place(plat, one("fs-539923_8192401.mp3", 0.0, 3.0, -27, 150, 6000, 0.05, 0.6), E["horn"][0]["t"] - b["from"])
sw_a, sw_b = (v - b["from"] for v in b["swell"])
pf = phone(plat, 2.5)
g_tiny = env([(0, -60), (0.3, -21), (sw_a, -21), (sw_b, 0), (d, 0)], len(pf))
lvl = at(pf, -27); lvl[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))       # the drop: a hard sound event
place(st["leak"], lvl * g_tiny, b["from"])
# 2024
b = B_("s4_cricket"); d = b["to"] - b["from"]
place(st["nani_world"], fades(DR(bedx("fs-467099_1661766.mp3", 95.0, d, -55, 2000, 9000), 15, 3), b["fi"], b["fo"]), b["from"])
b = B_("low_flames"); d = b["to"] - b["from"]; n = int(d * SR)
rng = np.random.default_rng(41); k = int(d * 6) + 3
am = np.interp(np.linspace(0, k - 1, n), np.arange(k), rng.uniform(0.3, 1.0, k)) ** 2
place(st["foley"], fades(at(band(pink(n, 42), 70, 600, 2) * am, -60), b["fi"], b["fo"]), b["from"])
b = B_("beta_world"); d = b["to"] - b["from"]
w = bedx("fs-835520_14222808.mp3", 104.0, d, -30, 100, 8000) + bedx("fs-728135_6523125.mp3", 28.0, d, -33, 150, 7000)
place(w, one("fs-627214_3784464.mp3", 0.4, 1.3, -27, 200, 7000, 0.02, 0.2), E["boys"][0]["t"] - b["from"])
place(w, one("fs-636540_13523213.mp3", 0.36, 0.5, -30, 500, 9000, 0.002, 0.05), E["shutter_tiny"][0]["t"] - b["from"])
place(w, one("fs-414515_2247456.mp3", 0.25, 1.4, -22, 60, 8000, 0.002, 0.2), E["cracker_tiny"][0]["t"] - b["from"])
v7 = VO["07-pakka"]; ra, rb = v7["start"] - b["from"], v7["end"] - b["from"]
g = env([(0, -60), (0.2, -18), (ra - 0.15, -18), (ra, -12), (rb, -12), (rb + 0.15, -16), (d, -16)], len(w))
x = at(earpiece(w), -30) * g; x[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))
place(st["leak"], x, b["from"])
b = B_("hum"); d = b["to"] - b["from"]; tt = np.arange(int(d * SR)) / SR
hum = band(pink(len(tt), 77), 900, 4000, 2) * (1 + 0.25 * np.sin(2 * np.pi * 0.7 * tt)) + 0.15 * np.sin(2 * np.pi * 2093 * tt) * drift(len(tt), 16, 2)
place(st["foley"], fades(at(hum, -57) * drift(len(tt), 17, 1.5), 0.4, 0.08), b["from"])
# 2026: breeze from the year dissolve to the flame (rising from 87.55, two gusts), Papa's party in her earpiece
b = B_("breeze"); d = b["to"] - b["from"]
x = DR(bedx("fs-864398_15375955.mp3", 21.0, d, -49, 120, 7000), 18, 3, 0.25)
ri = b["rise"] - b["from"]; gu = E["gust"][0]["t"] - b["from"]; go = E["gust_out"][0]["t"] - b["from"]
fo_ = E["flame_out"][0]["t"] - b["from"]
g = env([(0, -60), (b["fi"], 0), (ri, 0), (gu - 0.4, 4), (gu, 8), (gu + 0.8, 4), (go - 0.25, 4), (go, 9), (fo_, 6), (fo_ + 0.6, 0),
         (100.53 - b["from"], -2), (d, -60)], len(x))
x = x * g
place(st["nani_world"], x, b["from"])
b = B_("papa_world"); d = b["to"] - b["from"]
w = bedx("fs-451445_612689.mp3", 3.0, d, -28, 100, 8000)
v8 = VO["08-pranaam"]; ra, rb = v8["start"] - b["from"], v8["end"] - b["from"]
g = env([(0, -60), (0.15, -18), (ra - 0.1, -18), (ra, -13), (rb, -13), (rb + 0.4, -19), (d, -19)], len(w))
x = at(earpiece(w), -30) * g; x[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))   # HARD: the thumb click
place(st["leak"], x, b["from"])
# S6: flutter and the tanpura (retuned to E, the alap's Sa: 4 semitones up from the C build)
b = B_("flutter"); d = b["to"] - b["from"]; n = int(d * SR)
rng = np.random.default_rng(31); k = int(d * 7) + 3
am = np.interp(np.linspace(0, k - 1, n), np.arange(k), rng.uniform(0.25, 1.0, k)) ** 2
fl = band(pink(n, 32), 70, 700, 2) * am
gu = E["gust"][0]["t"] - b["from"]; go = E["gust_out"][0]["t"] - b["from"]
gt = E["gutter"][0]["t"] - b["from"]
fl = at(fl, -52) * env([(0, -40), (0.6, 0), (gu, 0), (gu + 0.2, 6), (gu + 0.5, 0), (gt, 0), (gt + 0.3, 3), (d - 0.15, -8), (d, -10)], n)
fl[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR)); place(st["foley"], fl, b["from"])
if "tanpura" in BD:
  b = B_("tanpura"); d = b["to"] - b["from"]; E4 = 2 ** (4 / 12)
  tan = rd(f("fs-35476_111012.mp3"), 0.3, d / (4 / E4) + 0.3, rate_mul=0.25 * E4)[:int(d * SR)]
  tan8 = rd(f("fs-35476_111012.mp3"), 0.3, d / (2 / E4) + 0.3, rate_mul=0.5 * E4)[:len(tan)]
  tan2 = rd(f("fs-35476_111012.mp3"), 0.3, min(d * E4, 5.4), rate_mul=E4)[:len(tan)]
  tan8 = np.concatenate([tan8, np.zeros(len(tan) - len(tan8))]); tan2 = np.concatenate([tan2, np.zeros(len(tan) - len(tan2))])
  tan = band(tan, 60, 3500) + 0.6 * at(band(tan8, 150, 4000), lufs(tan)) + 0.45 * at(band(tan2, 300, 5000), lufs(tan))
  tan = at(tan, -37) * env([(0, -40), (1.0, 0), (d, 1)], len(tan))
  tan[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR)); place(st["tanpura"], tan, b["from"])
# the ending: far village festival thinning with the push, then a murmur; the empty courtyard; the bag
# section O: the clock (one continuous real recording) and a little wind
b = B_("clock"); d = b["to"] - b["from"]; C_ = TL["cuts"]["clock"]
ck = rd(f(C_["file"]), C_["file_from"], d + 0.1)[:int(d * SR)]; ck = np.concatenate([ck, np.zeros(int(d * SR) - len(ck))])
ck = at(band(ck, 150, 9000), -30)
far = wet(band(ck, 150, 1500, 2), ir(0.5, 150, 1500, 71), 4)       # through the shut wooden door
far = at(far, lufs(ck) - 3)
tl = b["from"] + np.arange(len(ck)) / SR
mix_w = np.interp(tl, [b["from"], C_["muffled_until"] - 0.25, C_["muffled_until"] + 0.25, C_["muffled_from"] - 0.25, C_["muffled_from"] + 0.25, b["to"]],
                  [0, 0, 1, 1, 0.5, 0.5])                           # 0 = through the door, 1 = close, 0.5 = receding
cl = far * np.cos(mix_w * np.pi / 2) + ck * np.sin(mix_w * np.pi / 2)
pp = np.array(C_["perspective_db_pre_master"]); gdb = np.interp(tl, pp[:, 0], pp[:, 1])
cl = cl * db(gdb - (-30))
cl = cl * db(-6 * mseg(b["from"], len(cl)))                        # never on a word's attack
place(st["nani_world"], cl, b["from"])
b = B_("house_wind1"); d = b["to"] - b["from"]
place(st["nani_world"], fades(DR(bedx("fs-843000_1339853.mp3", 13.0, d, -56, 120, 3000), 72, 2), b["fi"], b["fo"]), b["from"])
b = B_("house_wind2"); d = b["to"] - b["from"]
place(st["nani_world"], fades(bedx("fs-865353_15375955.mp3", 0.0, d, -60, 150, 4000), b["fi"], b["fo"]), b["from"])
for e in E.get("cracker_far", []):
    put("nani_world", one("fs-414515_2247456.mp3", 0.25, 2.2, -50, 50, 1500, 0.003, 0.9), e["t"], ir(1.5, 100, 1500, 63), 3)
for e in E.get("cricket_once", []):
    put("nani_world", one("fs-467099_1661766.mp3", 40.0, 0.7, -50, 2000, 9000, 0.05, 0.25), e["t"], IR_YARD, 12)

# ---------------- MUSIC BUS: one continuous bed (radio-D), section E levels on the K clock
mb = TL["music_bus"]
def bed_track(rel0, d):                                  # a section of the track, auto-levelled (3 s window, +-12 dB)
    x = rd(MUSIC, rel0, d + 0.1, ch=2)[:int(d * SR)]
    if len(x) < int(d * SR) and len(x) > SR:           # a shorter track: fade its tail, never loop
        x = x.copy(); x[-SR:] *= (np.cos(np.linspace(0, np.pi / 2, SR)) ** 2)[:, None]
    x = np.concatenate([x, np.zeros((int(d * SR) - len(x), 2))]); x = band(x, 120, 9000)
    k_ = lfilter(_B2, _A2, lfilter(_B1, _A1, x.mean(1))); en = uniform_filter1d(k_ ** 2, int(3 * SR), mode="nearest")
    gl = np.clip(-24 - (-0.691 + 10 * np.log10(2 * en + 1e-12)), -12, 12); gl = uniform_filter1d(gl, int(2 * SR), mode="nearest")
    return x * db(gl)[:, None]
tt = np.arange(N) / SR
h = int(0.9 * SR); mk = (np.convolve(vo_mask, np.ones(h), "same") > 0)
sh = int(0.8 * SR); mk = mk | np.concatenate([mk[sh:], np.zeros(sh, bool)])
lv_t = np.array([p_[0] for p_ in mb["levels"]]); lv_v = np.array([p_[1] for p_ in mb["levels"]], float)
lv_v = np.where(lv_v <= -30, mb["flood"], np.minimum(lv_v + mb["level_shift"], mb["level_cap"]))   # radio-F: the bed carries the feeling
sched = np.interp(tt, lv_t, lv_v)                         # the drawn swell curve between section E's points
GAP_UP = 2.5                                              # Sourabh: "increase the background a little when no one is speaking"
tgt = np.where(mk, np.minimum(sched, mb["under_speech"]), np.minimum(sched + GAP_UP, 0.0))
ride = np.empty(N); cur = tgt[0]
for i in range(N):
    cur = max(tgt[i], cur - 8 / SR) if tgt[i] < cur else min(tgt[i], cur + 5 / SR); ride[i] = cur   # smooth 1 to 2 s ducks
th = mb["thumb_dip"] if "thumb_dip" in mb else None
music = np.zeros((N, 2))
a = int(mb["in"] * SR); d1 = mb["hard_stop"] - mb["in"]
rv = mb["resolve"]
x = bed_track(ARGS.offset, d1 + rv["xfade"]); n_x = int(rv["xfade"] * SR)
x[-n_x:] *= (np.cos(np.linspace(0, np.pi / 2, n_x)) ** 2)[:, None]; music[a:a + len(x)] = x   # the alap, continuous, into the flame
# the resolution: the alap's own long Sa (a real sustained note), crossfaded in at the flame, ringing out with a natural decay
xr = bed_track(rv["file"] if ARGS.track.endswith("bansuri-bhairav-alap-E.ogg") else ARGS.offset + d1, rv["dur"])
xr[:n_x] *= (np.sin(np.linspace(0, np.pi / 2, n_x)) ** 2)[:, None]
nd = int(rv["decay"] * SR); xr[-nd:] *= (np.exp(-np.linspace(0, 6.0, nd)))[:, None]
ar = int(rv["at"] * SR); music[ar:ar + len(xr)] += xr
envl = np.zeros(N)
w_ = (tt >= mb["in"]) & (tt < rv["at"] + rv["dur"]); envl[w_] = 1
fi = (tt >= mb["in"]) & (tt < mb["in"] + mb["fade_in"]); envl[fi] = np.sin((tt[fi] - mb["in"]) / mb["fade_in"] * np.pi / 2) ** 2


st_music = music * (db(ride + SP + 24) * envl)[:, None]

# ---------------- TENSION LAYER (MUSIC-PLAN round 3): builds under the bansuri from the 2026 call, CUT at the flame
T_ = mb["tension"]; cutT = T_["cut"]
def tanpura(fn, off, t0, t1, rate):                       # a real tanpura section, retuned by resampling (no loop)
    d = t1 - t0; x = rd(f(fn), off, d * rate + 0.2, ch=2, rate_mul=rate)[:int(round(d * SR))]   # rate > 1 plays faster: read d * rate
    x = np.concatenate([x, np.zeros((int(round(d * SR)) - len(x), 2))]); return band(x, 50, 8000)
ten = np.zeros((N, 2))
REL = T_["release"]
a1 = int(T_["in"] * SR); x1 = tanpura("fs-153262_1859932.mp3", 20.0, T_["in"], cutT + REL, 2 ** (3 / 12))   # C# to E (E3, Pa B3)
x1 = at(x1, -24); ten[a1:a1 + len(x1)] += x1
a2 = int(T_["e2_in"] * SR); x2 = tanpura("fs-148850_1558892.mp3", 2.0, T_["e2_in"], cutT + REL, 82.41 / 80.9)    # E2 body, 30 cents up
x2 = at(x2, -24) * env([(0, -30), (2.5, -3), (len(x2) / SR, 0)], len(x2))[:, None]; ten[a2:a2 + len(x2)] += x2
# slowly opening: a low-passed version blends into the full one as it grows (darker at first, fuller at the peak)
op = env([(0, -60), (T_["in"], -60), (T_["peak"], 0), (T, 0)])
ten = band(ten, None, 2200, 2) * (1 - op)[:, None] + ten * op[:, None]   # keeps the harmonics a phone plays
# the soft low pulse, only in the last 8 s: lub-dub at 58 bpm, a 55 Hz body with a 110 Hz harmonic so a phone hears it
p0, p1 = T_["pulse"]; pulse = np.zeros(N); tb = p0
while tb < p1 - 0.05:
    for dt, g_ in ((0.0, 1.0), (0.26, 0.55)):
        k0 = int((tb + dt) * SR); n_ = int(0.25 * SR); u = np.arange(n_) / SR
        thump = (np.sin(2 * np.pi * 55 * u) + 0.35 * np.sin(2 * np.pi * 110 * u)) * np.exp(-u / 0.07) * (1 - np.exp(-u / 0.004))
        pulse[k0:k0 + n_] += g_ * thump[:max(0, min(n_, N - k0))]
    tb += 60 / 58
pulse = at(pulse[int(p0 * SR):int(p1 * SR)], -24)
pg = env([(0, -14), (p1 - p0 - 0.5, -4), (p1 - p0, -4)], len(pulse))
ten[int(p0 * SR):int(p0 * SR) + len(pulse)] += (pulse * pg)[:, None] * 0.8
# the level curve (dB under SP), 4 dB lower under any line, with a slow breathing swell
cv = np.array(T_["curve_db_under_sp"]); lvl = np.interp(tt, cv[:, 0], cv[:, 1])
lvl = lvl - 3 * mk + 1.5 * np.sin(2 * np.pi * (tt - T_["in"]) / 9.0) * (tt < T_["peak"] - 4.5)
ten = ten * db(lvl + SP + 24)[:, None] * (0 if ARGS.no_tension else 1)
ten[:a1] = 0; ic = int(cutT * SR); nr = int(REL * SR); ten[ic:ic + nr] *= (np.cos(np.linspace(0, np.pi / 2, nr)) ** 2)[:, None]; ten[ic + nr:] = 0   # release, no click
st_music = st_music + ten; wr(TMP / f"{ARGS.name}-stem-tension.wav", ten)


# the room bed comes up the same 2.5 dB wherever nobody speaks, with smooth 1 s ramps (speech ducks unchanged)
gap_db = uniform_filter1d(np.where(mk, 0.0, GAP_UP), int(1.0 * SR), mode="nearest")
st["nani_world"] = st["nani_world"] * db(gap_db)

# ---------------- BUS
def to2(x, p=0.5): return np.stack([x * np.sqrt(2 * (1 - p)), x * np.sqrt(2 * p)], 1)
def bus(with_music):
    mix = sum(to2(st[k]) for k in st)
    if with_music: mix = mix + st_music
    return mix
def limit_and_level(x, name):
    pre = TMP / f"{name}-pre.wav"; wr(pre, x * 0.5)                         # headroom for the wav write
    # measure, gain to -14, oversampled limiter at -1.9 dBFS, measure again and trim
    def meas(fn):
        e = subprocess.run(["ffmpeg", "-i", str(fn), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
        return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]), float(re.findall(r"Peak:\s+(-?[\d.inf]+) dBFS", e)[-1]), \
               float(re.findall(r"LRA:\s+(-?[\d.]+) LU", e)[-1])
    I0, _, _ = meas(pre); g = -14.0 - I0
    outp = TMP / f"{name}-lim.wav"
    for _ in range(3):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                        f"volume={g:.3f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,aresample={SR}",
                        "-c:a", "pcm_f32le", str(outp)], check=True)
        I1, tp, lra = meas(outp)
        if abs(I1 + 14.0) < 0.15: break
        g += -14.0 - I1
    y = rd(outp, 0, None, ch=2)
    lat = int(round(0.001 * SR)); y = np.concatenate([y[lat:], np.zeros((lat, 2))])     # trim the limiter's 1 ms lookahead
    y = y[:N] if len(y) >= N else np.concatenate([y, np.zeros((N - len(y), 2))])
    pk_pre = 20 * np.log10(np.abs(x * 0.5 * db(g)).max() + 1e-12)
    return y, pk_pre
STEMS = MEDIA / "music" / f"stems-{ARGS.name}"; STEMS.mkdir(parents=True, exist_ok=True)
bed_only = st_music - (ten if not ARGS.no_tension else 0)
for nm, x in (("nomusic", bus(False)), ("bed", bed_only), ("tension", ten)): np.save(STEMS / f"{nm}.npy", x.astype(np.float32))
(STEMS / "README.txt").write_text(f"Bed bus for radio-{ARGS.name}: nomusic.npy (voices, ambience, foley), bed.npy (the track on the cue "
    f"sheet in timeline.json music_bus, already ridden), tension.npy (tanpura layer). 48 kHz stereo float32, pre-master (sum, then "
    f"master to -14 LUFS). Swap the track: radio_v9.py --track FILE [--offset S] --name X\nTrack: {MUSIC.name}, offset {ARGS.offset}\n")
for name, wm in ((ARGS.name, True),):
    y, pk_pre = limit_and_level(bus(wm), name)
    for a, b2 in TL["digital_zero"]:                 # true digital silence, after the limiter
        y[int(round(a * SR)):int(round(b2 * SR))] = 0.0
    wr(OUT / f"radio-{name}.wav", y)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(OUT / f"radio-{name}.wav"), "-c:a", "libmp3lame", "-b:a", "192k",
                    str(OUT / f"radio-{name}.mp3")], check=True)
    lv[name] = {"pre_limiter_peak_dbfs": round(pk_pre, 2)}
    print(name, "pre-limiter peak", round(pk_pre, 2))
# stems for checks
for k, x in st.items(): wr(TMP / f"{ARGS.name}-stem-{k}.wav", x)
wr(TMP / f"{ARGS.name}-stem-music.wav", st_music); wr(TMP / f"{ARGS.name}-vo_mask.wav", vo_mask * 0.5)
(OUT / f"levels-{ARGS.name}.json").write_text(json.dumps(lv, indent=1))
print("done", T)
