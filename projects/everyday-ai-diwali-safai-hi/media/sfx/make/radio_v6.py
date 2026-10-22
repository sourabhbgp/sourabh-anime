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
MUSIC = MEDIA / "music/candidates/home-was-you.mp3"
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

# ---- S1 2019 hook
t = 0.0
ev(0.00, "knot", "cloth bag knot yanked tight, close")
ev(0.06, "bangles", "her bangles clash, close", seg=3.90, d=0.55, lv=-31)
n1 = voice("01-bitiya", 0.30, "close")
def _silences(fn, thr=-50, min_len=0.08):           # silent runs (10 ms frames below thr dBFS), file seconds
    x = _rdw(VOICE / fn); h = 480; db_ = 20 * np.log10(np.sqrt(np.array([(x[i:i + h] ** 2).mean() for i in range(0, len(x) - h, h)])) + 1e-9)
    runs, i = [], 0
    while i < len(db_):
        if db_[i] < thr:
            j = i
            while j < len(db_) and db_[j] < thr: j += 1
            if (j - i) * 0.01 >= min_len: runs.append((i * 0.01, j * 0.01))
            i = j
        else: i += 1
    return runs
# R1 fixed: the cut lands at the real end of "jaaun?" (the waveform's silence before "Kuch din?"), never mid-word
_sil = [r for r in _silences(B["01-bitiya"]["file"]) if 2.9 < r[0] < 3.6 and r[1] - r[0] > 0.2]
cut_in = round(0.30 + _sil[0][0], 3)                  # file 3.20 -> reel 3.50; "Kuch din?" from Mummy's phone from 3.82
m0 = n1 + 0.20                                       # Mummy's LEAD 0.2 after Nani's beat, as before
m_end = voice("02-agli-diwali", m0, "close, flat room")
cut_out = m0 + B["02-agli-diwali"]["words"][-1]["s"] + 0.23   # on the last syllable of "pakka"
ev(cut_in, "doorbell", "doorbell over everything, on the cut (before her first word)")
ev(m0 + 0.42, "mattress", "guest mattress flops open, in her pause after 'Amma...'")
n3s = m_end + 0.08
n3e = voice("03-haan-haan", n3s, "close")
click1 = n3e + 1.30                                  # R2: +1.0 s on the drained face after "theek hai"
ev(click1, "keyclick", "she ends the call: keypad click; the earpiece TV stops")
ev(click1 + 0.35, "drag", "the knotted bag dragged under the charpai on packed earth")
ev(click1 + 1.05, "sparrow", "one bird")
s1_end = n3e + 2.50
bed("s1_village", 0.0, s1_end, "courtyard morning: birds, village air (553079)")
bed("s1_radio", 0.0, s1_end, "a neighbour's radio bhajan, far (794589, radio band)")
bed("flat", 0.0, click1, "THEIR world, one continuous take: TV film song, kids, chatter; full size only between the cuts, "
    "otherwise tiny in her earpiece", full=[[cut_in, cut_out]])
scene("S1", 0.0, s1_end, "2019, the hook: Agli Diwali pakka",
      "knot + bangles; birds and far radio bhajan; the flat tiny in her earpiece; HARD CUT IN: TV song, kids, doorbell at full "
      "size under Mummy; HARD CUT OUT on 'pakka': flat dead, her tail tiny in the earpiece; haan haan; key click, bag drag, one bird")

# ---- S2 2019 Diwali night, no words
s2 = s1_end
c2 = s2 + 0.50                                       # second quick cut in the flat (selfie)
cut_nani = s2 + 1.00                                 # hard cut on the flame to her world
ev(s2 + 0.10, "match_lost", "Mummy's match strike at the door, lost in the noise")
ev(c2 + 0.08, "shutter", "selfie shutter over her shoulder")
ev(c2 + 0.30, "cracker_near", "a cracker right outside, cut dead by the picture cut")
ev(cut_nani, "match", "R6: Nani's match strike ON the cut, loud in the quiet; the wick catches")
ev(cut_nani + 0.95, "bangles", "bangles as she sits back", seg=16.30, d=0.8, lv=-40)
ev(cut_nani + 1.75, "thud_far", "a far flash, then one beat later the soft far thud")
s2_end = cut_nani + 2.65
bed("flat2", s2, cut_nani, "THEIR Diwali: film song on a speaker, twenty voices, kids (full size, stops dead on the cut)")
bed("s2_night", cut_nani, s2_end, "her night: a cricket, children far off")
scene("S2", s2, s2_end, "2019, Diwali night: two lightings",
      "flat at full size (speaker song, crowd, shutter, cracker); HARD CUT to dead quiet: her match strike, wick, bangles, "
      "cricket, far children; far thud")

# ---- S3 2022 Mama
s3 = s2_end
ev(s3 + 0.05, "tick", "calendar leaf turns: paper tick")
ev(s3 + 0.30, "bell", "far temple bell", seg=0.60, lv=-41)
n4 = voice("04-munna", s3 + 0.60, "close")
swell_a = s3 + 0.60 + wend("04-munna") - 0.25
mama0 = n4 + 0.25
ev(swell_a + 0.32, "horn", "train horn inside the swelling platform")
mama_end = voice("05-mama", mama0, "phone band, shouting over the platform", "cut mid-word: the line drops")
ev(mama_end, "sit", "network drop: three tones; the platform gone as if a door shut")
ev(mama_end + 1.25, "spoon_bowl", "R4: her steel spoon touches her small steel bowl")
ev(mama_end + 1.55, "bell", "the bell, once more, far", seg=3.00, lv=-43)
s3_end = mama_end + 2.60
bed("s3_cricket", s3, s3_end, "a cricket (467099), low")
bed("stir", s3 + 0.15, swell_a + 0.2, "ladle scraping the brass pot while she stirs (772079)")
bed("platform", s3, mama_end, "THEIR world: Diwali railway platform (566506 + 684835 PA + horn)", swell=[swell_a, mama0])
scene("S3", s3, s3_end, "2022, Mama: ek din",
      "tick; ladle stirring brass, far bell, a cricket; platform tiny in the earpiece; it swells and floods her courtyard "
      "(phone band, loud) under Mama; dead on the drop: three network tones; ladle on brass; the bell once more")

# ---- S4 2024 Beta
s4 = s3_end
ev(s4 + 0.05, "tick", "calendar leaf turns: paper tick")
ev(s4 + 0.25, "comb", "comb through her hair, slow", seg=7.45)
ev(s4 + 0.70, "comb", "comb, second stroke", seg=8.50)
ev(s4 + 1.00, "tap", "one careful finger on the green circle")
n6 = voice("06-video-call", s4 + 1.05, "close")
beta0 = n6 + 0.05
beta_end = voice("07-pakka", beta0, "phone band, a cracker behind him")
ev(beta_end + 0.05, "boys", "in the earpiece: a friend's shout and laughter")
ev(beta_end + 0.30, "shutter_tiny", "group selfie shutter, tiny")
ev(beta_end + 0.45, "cracker_tiny", "a cracker; the call ends under it")
call4_end = beta_end + 0.75
ev(call4_end, "endbeep", "call-end beeps, tiny")
later = call4_end + 0.35
hum_end = later + 1.70
ev(later, "hum_on", "LATER: the propped phone's faint hum")
ev(hum_end, "hum_off", "the screen goes dark: the hum stops dead")
s4_end = beta_end + 4.60                             # R3: +1.0 s dark-screen hold after the hum stops
bed("s4_cricket", s4, s4_end, "a cricket, nothing else near")
bed("beta_world", s4 + 1.00, call4_end, "THEIR world: crackers, a speaker, boys laughing (only in her earpiece)")
bed("hum", later, hum_end, "phone hum (synthesized, faint, unsteady)")
scene("S4", s4, s4_end, "2024, Beta: bas video call",
      "tick; comb strokes, a cricket; finger tap; crackers and a speaker tiny in the earpiece; Beta in phone band with a "
      "cracker behind him; shout, shutter, cracker, call ends; later: only the cricket and the phone's hum, which stops")

# ---- S5 2026 Papa
s5 = s4_end
ev(s5 + 0.05, "tick", "calendar leaf turns: paper tick")
for k, dt in enumerate((0.40, 0.85, 1.38)):
    ev(s5 + dt, "key", "soft key tone (her one finger)", digit="947"[k])
papa0 = s5 + 1.70
papa_end = voice("08-pranaam", papa0, "phone band, party behind him")
n9 = papa_end + 1.00
n9_end = voice("09-rehne-do", n9, "close")
thumb = n9_end + 0.25
ev(thumb, "keyclick", "she ends the call herself, thumb: click; their world never comes back")
s5_end = n9_end + 1.50
bed("breeze", s5, None, "breeze in the neem (864398), the only layer left")
bed("papa_world", s5 + 1.45, thumb, "THEIR world: a crowd, a song, 'Happy Diwali!' shouts (451445), only in her earpiece")
scene("S5", s5, s5_end, "2026, this Diwali: Bas aise hi phone kiya tha",
      "tick; three slow key tones; only the breeze; the party tiny in the earpiece; Papa in phone band; her answer close; "
      "thumb click: the leak gone")

# ---- S6 the last diya
s6 = s5_end
match6 = s6 + 0.00                                   # R6: the strike on the picture cut
tan_in = s6 + 1.00
lean = s6 + 3.00
flame_out = s6 + 4.80
s6_end = flame_out + 2.00
ev(match6, "match", "the match strike; the wick")
ev(tan_in, "tanpura_in", "the slow push: one low tanpura note enters, very quiet")
ev(lean, "gust", "the neem stirs, the flame leans and recovers")
ev(flame_out - 0.45, "gust_out", "a small breeze: the flame bends flat")
ev(flame_out, "flame_out", "flame out: tanpura, breeze, flutter all stop. TRUE DIGITAL SILENCE")
beds[-2]["to"] = round(flame_out, 3)                            # the breeze runs from S5 to the flame
bed("flutter", match6 + 0.6, flame_out, "the flame's flutter, close (soft, synthesized from shaped noise)")
bed("tanpura", tan_in, flame_out, "one low tanpura note (35476, two octaves down)")
scene("S6", s6, s6_end, "The last diya",
      "match, wick, breeze; flame flutter close; one low tanpura note very quiet; the flame leans; it goes out: everything "
      "stops; 2.0 s true digital silence")

# ---- S7 Agli Diwali
s7 = s6_end
ev(s7 + 0.05, "tick", "the leaf turns one last time: paper tick (the same one)")
ev(s7 + 1.40, "dove", "one bird, far, once")
s7_end = s7 + 7.00
m3_in, m3_fade = s7 + 0.22, s7 + 6.22
scene("S7", s7, s7_end, "Agli Diwali", "paper tick; her theme's opening notes again, solo piano, over the empty step and the dusty bag; one far dove; the last note rings out")

# ---- S8 narrator
s8 = s7_end
nar_end = voice("10-narrator", s8 + 1.00, "narrator, dry, centre")
total = round(nar_end + 1.00, 3)
scene("S8", s8, total, "Narrator close", "the S7 piano note dies away, silence, the narrator alone, dry, no music; 1 s silence")

ZERO = [[flame_out, s7 + 0.04], [m3_fade + 1.50, s8 + 1.0 + B["10-narrator"]["words"][0]["s"] - 0.12],
        [nar_end - 0.15, total]]
# MUSIC_C (MUSIC-PLAN.md section 2). Levels are dB under SP. "ride" cues follow speech: under_speech in lines.
MUSIC_C = {"track": "Home Was You (Scott Buckley, CC BY 4.0)", "cues": [
    {"id": "M1", "in": round(cut_nani + 0.95, 3), "offset": 0.30, "fade_in": 2.0, "wordless": -12, "under_speech": -20,
     "duck": [round(swell_a, 3), round(mama_end, 3), -40, 0.7], "back": [round(mama_end + 0.93, 3), 1.5, -12],
     "waiting": [round(later, 3), -11], "out": [round(hum_end - 1.18, 3), round(hum_end, 3)],
     "what": "her theme: enters on the bangles as she sits back with twenty diyas; drowned by the platform; back on the bowl; leaves with the screen light"},
    {"id": "M2", "in": round(thumb + 0.15, 3), "offset": 225.80, "fade_in": 2.5, "wordless": -11, "push": [round(tan_in, 3), -9],
     "under_speech": -20, "hard_out": round(flame_out, 3), "what": "the track's own ending piano; tanpura on the same C; hard stop with the flame"},
    {"id": "M3", "in": round(m3_in, 3), "offset": 0.30, "fade_in": 0.3, "wordless": -10, "under_speech": -20,
     "out": [round(m3_fade, 3), round(m3_fade + 1.5, 3)], "what": "the same first notes as S2, over the empty step; ring out"}]}
TL = {"reel": "six, v5 Agli Diwali, sound-only cut, version C", "total": total, "sr": SR, "scenes": scenes, "voices": voices,
      "events": sorted(events, key=lambda e: e["t"]), "beds": beds,
      "cuts": {"S1_cut_in": round(cut_in, 3), "S1_cut_out": round(cut_out, 3), "S2_cut_to_nani": round(cut_nani, 3),
               "S3_swell": [round(swell_a, 3), round(mama0, 3)], "S3_drop": round(mama_end, 3), "S4_call_end": round(call4_end, 3),
               "S4_later": round(later, 3), "S5_thumb": round(thumb, 3), "S6_flame_out": round(flame_out, 3)},
      "digital_zero": [[round(a, 3), round(b, 3)] for a, b in ZERO],
      "music_C": MUSIC_C,
      "notes": "Times in reel seconds. Voice 'start' is the beat file start (its own lead-in is inside the file). "
               "Version C: music_C (Home Was You). The A and B cut (3 s S7, Sad Trio) is timeline-AB.json."}
(OUT / "timeline.json").write_text(json.dumps(TL, indent=1))
TC = {"note": "Reel six v5 version C voice timing (after R1 to R6). Words carry times only (no text): k is the word index "
              "in the line; the romanized lines are in script-roman.txt. Beats 02 and 03 are the R2 edits in beats-c/.",
      "total": total, "beats": [{"id": v["id"], "speaker": v["speaker"], "start": v["start"], "end": v["end"], "file": v["file"],
      "r2_cuts": B[v["id"]].get("r2_cuts", []), "words": [{"k": k, "s": w["s"], "e": w["e"]} for k, w in enumerate(B[v["id"]]["words"])]}
      for v in voices]}
(VOICE / "timing-v5c.json").write_text(json.dumps(TC, indent=1))
print(f"timeline: total {total:.2f}s")
for s in scenes: print(f"  {s['scene']} {s['start']:6.2f} to {s['end']:6.2f}  {s['title']}")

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
        if v["id"] == "01-bitiya":                         # R1: after the cut we hear her from Mummy's phone in the flat
            ic = int((CU["S1_cut_in"] - v["start"]) * SR); xf = int(0.01 * SR)
            ph = at(wet(phone(band(x, 80, None)), IR_FLAT, 14), SP - 5, gated)
            w = np.zeros(len(y)); w[ic:] = 1; w[ic:ic + xf] = np.linspace(0, 1, xf)
            y = y * (1 - w) + ph * w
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
    return at(x, target, meas)
def DR(x, *a): return x * drift(len(x), *a)
def drift(n, seed, depth=3.0, rate=0.15):              # slow random level drift, so beds breathe
    rng = np.random.default_rng(seed); k = int(n / SR * rate) + 3
    pts = rng.uniform(-depth, depth, k); u = np.linspace(0, k - 1, n)
    return db(np.interp(u, np.arange(k), pts))

# S1 courtyard
b = BD["s1_village"]; d = b["to"] - b["from"] + 0.5
x = DR(bedx("fs-553079_2161107.mp3", 457.0, d, -50, 120, 9000), 11)
place(st["nani_world"], fades(x, 0.05, 0.004), b["from"])                         # the S2 cut stops her morning dead
b = BD["s1_radio"]; d = b["to"] - b["from"] + 0.5
x = bedx("fs-794589_17054918.mp3", 1.0, d, -56, 350, 2600) ; x = wet(x, ir(0.6, 300, 3000, 21), 6)
place(st["nani_world"], fades(x * drift(len(x), 12, 2), 0.05, 0.004), b["from"])

# THEIR world, S1: one continuous take of the flat (TV film song + kids + chatter), routed full or tiny
b = BD["flat"]; d = b["to"] - b["from"]
tvsong = bedx("fs-728135_6523125.mp3", 3.0, d, -26, 150, 7000); tvsong = wet(tvsong, IR_FLAT, 10)
kids = bedx("fs-625344_3921263.mp3", 0.5, d, -28, 150, 9000); kids = wet(kids, IR_FLAT, 10)
chat = bedx("fs-438376_2524442.mp3", 2.0, d, -32, 150, 7000)
flat = tvsong + kids + chat
a_in, a_out = CU["S1_cut_in"] - b["from"], CU["S1_cut_out"] - b["from"]
full_w = gate(a_in, a_out, 0.003, 0.004, len(flat)); duck = 1 - 0.45 * mseg(b["from"], len(flat))
place(st["their_full"], flat * full_w * duck, b["from"])
tiny = at(earpiece(flat), -43) * (1 - gate(a_in, a_out, 0.003, 0.003, len(flat)))
tiny[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))
place(st["leak"], tiny, b["from"])

# THEIR Diwali, S2: speaker song, crowd, kids; stops dead on the cut to Nani
b = BD["flat2"]; d = b["to"] - b["from"]
x = bedx("fs-728135_6523125.mp3", 20.0, d, -24, 120, 8000) + bedx("fs-438376_2524442.mp3", 22.0, d, -27, 150, 8000) \
    + bedx("fs-625344_3921263.mp3", 8.0, d, -31, 200, 9000)
place(st["their_full"], fades(wet(x, IR_FLAT, 12), 0.003, 0.004), b["from"])
cut = int(CU["S2_cut_to_nani"] * SR); st["their_full"][cut:cut + int(3 * SR)] = 0       # the cracker tail dies on the cut too

# S2 her night
b = BD["s2_night"]; d = b["to"] - b["from"]
x = bedx("fs-130412_2373374.mp3", 20.0, d, -53, 1500, 9000) + bedx("fs-625344_3921263.mp3", 12.0, d, -58, 200, 1500)
place(st["nani_world"], fades(x * drift(len(x), 13, 2), 0.003, 0.004), b["from"])

# S3: cricket, the stir, the platform
b = BD["s3_cricket"]; d = b["to"] - b["from"]
place(st["nani_world"], fades(DR(bedx("fs-467099_1661766.mp3", 30.0, d, -54, 2000, 9000), 14, 3), 0.003, 0.004), b["from"])
b = BD["stir"]; d = b["to"] - b["from"]
x = bedx("fs-772079_2397507.mp3", 1.0, d, -42, 150, 7000); x = wet(x, IR_YARD, 18)[:len(x)]
duck = 1 - 0.5 * mseg(b["from"], len(x))
place(st["foley"], fades(x * duck, 0.3, 0.25), b["from"])
b = BD["platform"]; d = b["to"] - b["from"]
plat = bedx("fs-566506_753542.mp3", 2.0, d, -26, 100, 8000) + bedx("fs-684835_4627405.mp3", 1.0, d, -33, 200, 6000)
horn = one("fs-539923_8192401.mp3", 0.0, 3.0, -27, 150, 6000, 0.05, 0.6); place(plat, horn, E["horn"][0]["t"] - b["from"])
sw_a, sw_b = (v - b["from"] for v in BD["platform"]["swell"])
pf = phone(plat, 2.5)
g_tiny = env([(0, -21), (sw_a, -21), (sw_b, 0), (d, 0)], len(pf))                       # tiny, then the flood
lvl = at(pf, -27)                                                                         # flood level under Mama (-22)
lvl[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))                              # the drop: dead
place(st["leak"], lvl * g_tiny, b["from"])

# S4: cricket, Beta's world (only in her earpiece; behind Beta while he talks), the hum
b = BD["s4_cricket"]; d = b["to"] - b["from"]
place(st["nani_world"], fades(DR(bedx("fs-467099_1661766.mp3", 95.0, d, -55, 2000, 9000), 15, 3), 0.003, 0.004), b["from"])
b = BD["beta_world"]; d = b["to"] - b["from"]
w = bedx("fs-835520_14222808.mp3", 104.0, d, -30, 100, 8000) + bedx("fs-728135_6523125.mp3", 28.0, d, -33, 150, 7000)
boys = E["boys"][0]; place(w, one("fs-627214_3784464.mp3", 0.4, 1.3, -27, 200, 7000, 0.02, 0.2), boys["t"] - b["from"])
place(w, one("fs-636540_13523213.mp3", 0.36, 0.5, -30, 500, 9000, 0.002, 0.05), E["shutter_tiny"][0]["t"] - b["from"])
place(w, one("fs-414515_2247456.mp3", 0.25, 1.4, -22, 60, 8000, 0.002, 0.2), E["cracker_tiny"][0]["t"] - b["from"])
v7 = VO["07-pakka"]; ra, rb = v7["start"] - b["from"], v7["end"] - b["from"]
g = env([(0, -18), (ra - 0.15, -18), (ra, -12), (rb, -12), (rb + 0.15, -16), (d, -16)], len(w))
x = at(earpiece(w), -30) * g; x[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))
place(st["leak"], x, b["from"])
b = BD["hum"]; d = b["to"] - b["from"]; tt = np.arange(int(d * SR)) / SR
hum = band(pink(len(tt), 77), 900, 4000, 2) * (1 + 0.25 * np.sin(2 * np.pi * 0.7 * tt)) + 0.15 * np.sin(2 * np.pi * 2093 * tt) * drift(len(tt), 16, 2)
hum = at(hum, -57) * drift(len(tt), 17, 1.5); hum = fades(hum, 0.25, 0.004)               # fades up on the cut in, stops dead
place(st["foley"], hum, b["from"])

# S5: breeze (runs to the flame), Papa's world
b = BD["breeze"]; d = b["to"] - b["from"]
x = DR(bedx("fs-864398_15375955.mp3", 26.0, d, -49, 120, 7000), 18, 3, 0.25)
gu = E["gust"][0]["t"] - b["from"]; go = E["gust_out"][0]["t"] - b["from"]; fo = E["flame_out"][0]["t"] - b["from"]
g = env([(0, -60), (0.5, 0), (gu - 0.5, 0), (gu, 5), (gu + 1.0, 0), (go - 0.3, 0), (go + 0.3, 6), (fo, 6)], len(x))
x = x * g; x[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))
place(st["nani_world"], x, b["from"])
b = BD["papa_world"]; d = b["to"] - b["from"]
w = bedx("fs-451445_612689.mp3", 3.0, d, -28, 100, 8000)
v8 = VO["08-pranaam"]; ra, rb = v8["start"] - b["from"], v8["end"] - b["from"]
g = env([(0, -60), (0.15, -18), (ra - 0.1, -18), (ra, -13), (rb, -13), (rb + 0.4, -19), (d, -19)], len(w))
x = at(earpiece(w), -30) * g; x[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))
place(st["leak"], x, b["from"])

# S6: the flame flutter (shaped noise, soft) and the tanpura
b = BD["flutter"]; d = b["to"] - b["from"]; n = int(d * SR)
rng = np.random.default_rng(31); k = int(d * 7) + 3
am = np.interp(np.linspace(0, k - 1, n), np.arange(k), rng.uniform(0.25, 1.0, k)) ** 2
fl = band(pink(n, 32), 70, 700, 2) * am
gu = E["gust"][0]["t"] - b["from"]; go = E["gust_out"][0]["t"] - b["from"]
fl = at(fl, -52) * env([(0, -40), (0.4, 0), (gu, 0), (gu + 0.2, 6), (gu + 0.9, 0), (go, 0), (go + 0.25, 8), (d, 3)], n)
fl[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))
place(st["foley"], fl, b["from"])
b = BD["tanpura"]; d = b["to"] - b["from"]
tan = rd(f("fs-35476_111012.mp3"), 0.3, d / 4 + 0.3, rate_mul=0.25)[:int(d * SR)]
tan8 = rd(f("fs-35476_111012.mp3"), 0.3, d / 2 + 0.3, rate_mul=0.5)[:len(tan)]   # the same Sa one and two octaves up,
tan2 = rd(f("fs-35476_111012.mp3"), 0.3, d)[:len(tan)]                               # quieter: what a phone speaker plays
tan2 = np.concatenate([tan2, np.zeros(len(tan) - len(tan2))])
tan = band(tan, 60, 3500) + 0.6 * at(band(tan8, 150, 4000), lufs(tan)) + 0.45 * at(band(tan2, 300, 5000), lufs(tan))
tan = at(tan, -37) * env([(0, -40), (1.0, 0), (d, 1)], len(tan))
tan[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))                               # stops with the flame
place(st["tanpura"], tan, b["from"])

# ---------------- MUSIC C (cue list)
mask = vo_mask.copy(); h = int(0.9 * SR)
mk = (np.convolve(mask, np.ones(h), "same") > 0).astype(float)
shift = int(0.20 * SR); mk = np.maximum(mk, np.concatenate([mk[shift:], np.zeros(shift)]))
REFM = -24.0
def section(off, d):                                   # one file section, levelled by itself (two slow compressors, pre-roll)
    pre_t = min(10.0, off); fn = TMP / f"hwy_{off:.2f}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(off - pre_t), "-t", str(d + pre_t), "-i", str(MUSIC), "-af",
                    "acompressor=threshold=-30dB:ratio=2.5:attack=200:release=1500:makeup=1,acompressor=threshold=-26dB:ratio=2:attack=400:release=3000",
                    "-ar", str(SR), "-ac", "2", str(fn)], check=True)
    x = rd(fn, pre_t, d, ch=2); x = band(x, 90, 9000)  # 90 Hz: keeps the low layer from booming under her voice
    return x
music = np.zeros((N, 2)); tt = np.arange(N) / SR
for c in TL["music_C"]["cues"]:
    end = c.get("hard_out") or c["out"][1]
    d = end - c["in"] + 0.05
    x = section(c["offset"], d)
    a = int(round(c["in"] * SR)); x = x[:N - a]
    # slow auto-level: 3 s K-weighted loudness of the section pulled to REFM (at most 12 dB either way, 2 s smoothing),
    # so the quiet opening piano and the louder low layer that enters at file 19.5 s sit at the same level before the ride
    k = lfilter(_B2, _A2, lfilter(_B1, _A1, x.mean(1))); en = uniform_filter1d(k ** 2, int(3 * SR), mode="nearest")
    lst = -0.691 + 10 * np.log10(2 * en + 1e-12)
    gl = np.clip(REFM - lst, -12, 12); gl = uniform_filter1d(gl, int(2 * SR), mode="nearest")
    x = x * db(gl + 3.0)[:, None]                     # +3: measured 3 dB short of the plan's levels with the ride's slow rises
    seg_t = tt[a:a + len(x)]; m = mk[a:a + len(x)]
    tgt = np.where(m > 0, c["under_speech"], c["wordless"]).astype(float)
    fast = []
    if "duck" in c:
        da, dbb, dl, _ = c["duck"]; dbb = c["back"][0] if "back" in c else dbb; w = (seg_t >= da) & (seg_t < dbb); tgt[w] = dl   # stays drowned until the bowl
    if "back" in c:
        ba, bd, bl = c["back"]; w = (seg_t >= ba) & (seg_t < ba + 3.0); tgt[w] = np.where(m[w] > 0, c["under_speech"], bl); fast.append((ba, ba + bd, 20.0))
    if "waiting" in c:
        wa, wl = c["waiting"]; w = seg_t >= wa; tgt[w] = wl; fast.append((wa, wa + 2.0, 5.0))
    if "push" in c:
        pa, pl = c["push"]; w = seg_t >= pa; tgt[w] = np.where(m[w] > 0, c["under_speech"], pl)
    tg = tgt + SP - REFM; g = np.empty(len(tg)); cur = tg[0]; dn = 30.0 / SR
    fz = np.full(len(tg), 4.0)
    for f0, f1, rt in fast: fz[(seg_t >= f0) & (seg_t < f1)] = rt
    for i in range(len(tg)):
        if tg[i] < cur: cur = max(tg[i], cur - dn)
        else: cur = min(tg[i], cur + fz[i] / SR)
        g[i] = cur
    e = np.ones(len(x)); fi = int(c["fade_in"] * SR); e[:fi] = np.sin(np.linspace(0, np.pi / 2, fi)) ** 2
    if "out" in c:
        o0, o1 = c["out"]; w = (seg_t >= o0) & (seg_t < o1); e[w] *= np.cos((seg_t[w] - o0) / (o1 - o0) * np.pi / 2) ** 2; e[seg_t >= o1] = 0
    if "hard_out" in c:
        ho = c["hard_out"]; w = (seg_t >= ho - 0.02) & (seg_t < ho); e[w] *= np.linspace(1, 0, w.sum()); e[seg_t >= ho] = 0
    music[a:a + len(x)] += x * (db(g) * e)[:, None]
st_music = music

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
np.save(TMP / "C-nomusic-pre.npy", bus(False).astype(np.float32))    # for media/music/audition (track auditions on C's clock)
for name, wm in (("C", True),):
    y, pk_pre = limit_and_level(bus(wm), name)
    for a, b2 in TL["digital_zero"]:                 # true digital silence, after the limiter
        y[int(round(a * SR)):int(round(b2 * SR))] = 0.0
    wr(OUT / f"radio-{name}.wav", y)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(OUT / f"radio-{name}.wav"), "-c:a", "libmp3lame", "-b:a", "192k",
                    str(OUT / f"radio-{name}.mp3")], check=True)
    lv[name] = {"pre_limiter_peak_dbfs": round(pk_pre, 2)}
    print(name, "pre-limiter peak", round(pk_pre, 2))
# stems for checks
for k, x in st.items(): wr(TMP / f"C-stem-{k}.wav", x)
wr(TMP / "C-stem-music.wav", st_music); wr(TMP / "C-vo_mask.wav", vo_mask * 0.5)
(OUT / "levels-C.json").write_text(json.dumps(lv, indent=1))
print("done", T)
