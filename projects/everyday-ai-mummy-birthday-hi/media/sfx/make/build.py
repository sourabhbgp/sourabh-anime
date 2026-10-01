"""Build this reel's sound effects into ../ (media/sfx). Run from anywhere:
    ../../../../../.venv-voice/bin/python build.py [name ...]
Needs the sources beside it (not kept in git; URLs in ../CREDITS.md):
  commons/Knock_on_door.wav, commons/Wooden_desk_drawer.ogg, commons/Garage_door_closing.ogg,
  commons/Book_paper_pages_assorted.ogg, and kenney/kenney_rpg-audio, kenney_impact-sounds,
  kenney_interface-sounds, kenney_digital-audio (unzipped).
Files from earlier reels are copied, not rebuilt: see copy_earlier()."""
import sys, shutil
from lib import *
import lib

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
OUT = os.path.dirname(HERE)
FRIDGE = os.path.join(HERE, "../../../../everyday-ai-fridge-dinner-v2-hi/media/sfx")
REEL2 = os.path.join(HERE, "../../../../everyday-ai-ac-16-hi/media/sfx")
only = sys.argv[1:]
T_REEL = 69.783


def trim2(x, below=45):
    e = 20*np.log10(env(x, 0.002)); on = np.where(e > e.max()-below)[0]
    s = int(SR*0.002)
    return x[max(0, on[0]-1)*s:min(len(x), (on[-1]+3)*s)]
lib.trim = trim2


def S(name, fn, **kw):
    if only and name not in only: return
    save(name, fn(), outdir=OUT, **kw)


def nrm(x): return (x/np.abs(x).max()).astype(np.float32)


def C(name, ss, d): return load(f"commons/{name}", ss, d)


# ---------------- copied from earlier reels ----------------
def copy_earlier():
    for src, names in [(FRIDGE, ["marker-squeak", "typing-short", "gulp", "water-drop", "stamp-thud",
                                 "swish-soft", "pop-soft", "riser"]),
                       (REEL2, [])]:
        for n in names:
            if not only or n in only:
                shutil.copy(os.path.join(src, f"{n}.mp3"), os.path.join(OUT, f"{n}.mp3")); print(f"{n:18} copied")
    if not only or "paper-open" in only:   # reel two's paper-flap, renamed
        shutil.copy(os.path.join(REEL2, "paper-flap.mp3"), os.path.join(OUT, "paper-open.mp3")); print("paper-open         copied (paper-flap)")
    # cut to this reel's windows (a file plays once to its end)
    for n, d, fo in [("clock-tick", 1.75, 0.15), ("clock-tick-fast", 0.32, 0.04)]:
        if not only or n in only:
            x = load(os.path.join(REEL2, f"{n}.mp3"))[:int(SR*d)]
            save(n, x, outdir=OUT, bed=True, fi=0.002, fo=fo)
copy_earlier()


def tick_sample():
    """one tick of reel two's clock (LA2 kitchen clock, Commons, PD)"""
    return trim2(load(os.path.join(REEL2, "clock-tick.mp3"))[:int(SR*0.12)])


# ---------------- beds ----------------
def room_tone(d, lp=400):
    return nrm(ff(noise(d), f"lowpass=f={lp},lowpass=f={lp},highpass=f=50"))


def crickets_bed(d):
    # two far crickets (three-pulse chirps), slightly irregular, band-limited so they sit outside
    out = np.zeros(int(SR*d), np.float32)
    for f0, period, off, g in [(4600, 0.62, 0.0, 1.0), (4150, 0.71, 0.27, 0.6)]:
        tt = t(0.13)
        pulses = np.clip(np.sin(2*np.pi*30*tt), 0, 1)**2
        chirp = (np.sin(2*np.pi*f0*tt)*pulses*(tt < 0.1)).astype(np.float32)
        s = off
        while s < d-0.15:
            i = int(SR*s); out[i:i+len(chirp)] += g*chirp
            s += period*float(rng.uniform(0.9, 1.1))
            if rng.random() < 0.08: s += float(rng.uniform(1.5, 3.0))   # pauses, like real ones
    return out


def fan_hum(d):
    # ceiling fan: low-passed air with a slow blade swish (about 4 Hz) and a faint 100 Hz motor hum
    tt = t(d)
    air = nrm(ff(noise(d), "lowpass=f=700,highpass=f=80"))
    sw = 1 + 0.25*np.sin(2*np.pi*4.1*tt)
    motor = 0.05*np.sin(2*np.pi*100*tt) + 0.02*np.sin(2*np.pi*200*tt)
    return (air*sw + motor).astype(np.float32)


def amb_night():
    # the hall at night, the whole reel: room tone, the ceiling fan, crickets outside the window.
    # It dips 6 dB while we are in her room (17.15 to 19.88, 53.10 to 58.80; amb-bedroom plays there)
    d = T_REEL
    x = mix(d, (room_tone(d), 0, 0), (fan_hum(d), 0, -6), (nrm(crickets_bed(d)), 0, -26))
    tt = t(d); g = np.ones_like(tt)
    for a, b in [(17.15, 19.88), (53.10, 58.80)]:
        g = np.minimum(g, 1 - 0.5*np.clip(np.minimum((tt-a+0.3)/0.3, (b+0.3-tt)/0.3), 0, 1))
    return (x*g).astype(np.float32)
S("amb-night", amb_night, bed=True, fi=0.05, fo=1.0)


def amb_bedroom(d, first):
    # her room: quieter, darker room tone and a far clock ticking once a second
    tk = nrm(ff(tick_sample(), "lowpass=f=3000"))
    ticks = [(tk, s, -20) for s in np.arange(first, d-0.05, 1.0)]
    return mix(d, (room_tone(d, 250), 0, 0), *ticks)
S("amb-bedroom", lambda: amb_bedroom(2.75, 0.30), bed=True, fi=0.15, fo=0.2)
S("amb-bedroom-dark", lambda: amb_bedroom(5.75, 0.20), bed=True, fi=0.15, fo=0.4)


def game_blips():
    # an 8-bit mobile game heard from his phone: square-wave blips on a pentatonic loop, 17 s
    d = 17.0; parts = []
    notes = [523, 587, 659, 784, 880, 1047, 1175, 1319]
    s, k = 0.0, 0
    while s < d-0.2:
        f = notes[int(rng.integers(len(notes)))]
        nd = float(rng.choice([0.06, 0.08, 0.12]))
        tt = t(nd); sq = np.sign(np.sin(2*np.pi*f*tt))*adsr(len(tt), 0.002, nd/2)
        parts.append((ff(sq.astype(np.float32), "lowpass=f=3500"), s, -float(rng.uniform(0, 6))))
        s += float(rng.choice([0.12, 0.12, 0.24, 0.36])); k += 1
        if k % 24 == 0: s += 0.5        # a breath between runs
    return mix(d, *parts)
S("game-blips", game_blips, bed=True, fi=0.1, fo=0.3)


# ---------------- game one-shots ----------------
def game_coin():
    # the classic coin: B5 then E6, square wave
    a = np.sign(np.sin(2*np.pi*988*t(0.07)))
    b = np.sign(np.sin(2*np.pi*1319*t(0.30)))*adsr(int(SR*0.30), 0.001, 0.09)
    return ff(np.concatenate([a, b]).astype(np.float32), "lowpass=f=5000")
S("game-coin", game_coin, peak_db=-6)


def game_hit():
    return kn("phaserDown2")     # Kenney Digital Audio: a short downward zap
S("game-hit", game_hit, peak_db=-5)


# ---------------- foley ----------------
def saree_swish():
    # silk swish: a sweeping band-passed noise with Kenney cloth under it
    d = 0.45; tt = t(d); u = tt/d
    lo = ff(noise(d), "bandpass=f=1200:width_type=q:w=1"); hi = ff(noise(d), "bandpass=f=4500:width_type=q:w=1")
    sw = (nrm(lo)*(1-u) + nrm(hi)*u)*np.sin(np.pi*u)**1.5
    return mix(0.5, (sw.astype(np.float32), 0, 0), (nrm(trim2(kn("cloth2"))), 0.03, -6))
S("saree-swish", saree_swish, peak_db=-5)


def door_close_soft():
    return ff(trim2(kn("doorClose_2")), "lowpass=f=1800")
S("door-close-soft", door_close_soft)


def earring_tink():
    a = pitch(trim2(kn("impactMetal_light_001")), 1.5)
    b = pitch(trim2(kn("impactGlass_light_000")), 1.2)
    return mix(0.35, (nrm(a), 0, 0), (nrm(b), 0.0, -8))
S("earring-tink", earring_tink, peak_db=-6)


def soft_drip():
    # a tear on glass: a small round drop gliding up, softer and lower than water-drop
    d = 0.22; tt = t(d)
    f = 520 + 600*(1 - np.exp(-tt/0.03))
    x = np.sin(2*np.pi*np.cumsum(f)/SR)*adsr(len(tt), 0.003, 0.05)
    return ff(x.astype(np.float32), "lowpass=f=2500,aecho=0.6:0.4:40:0.25")
S("soft-drip", soft_drip, peak_db=-6)


def phone_buzz():
    # two vibration pulses (19.60 and 19.75 when cued once at 19.60): 170 Hz motor with a table rattle
    def pulse(d):
        tt = t(d)
        motor = np.sign(np.sin(2*np.pi*170*tt))*0.6 + np.sin(2*np.pi*170*tt)
        rattle = ff(noise(d), "bandpass=f=900:width_type=q:w=1.5")*(np.sin(2*np.pi*170*tt) > 0.6)
        e = np.minimum(np.minimum(tt/0.01, 1), np.minimum((d-tt)/0.015, 1))
        return ff(((nrm(motor) + 0.5*nrm(rattle))*e).astype(np.float32), "lowpass=f=2500,highpass=f=90")
    return mix(0.30, (pulse(0.12), 0, 0), (pulse(0.13), 0.15, 0))
S("phone-buzz", phone_buzz, do_trim=False, fi=0.002, fo=0.01)


def shutter_rattle():
    # a rolling shutter across the lane: the rattle of a roll-up garage door, distant
    x = C("Garage_door_closing.ogg", 3.9, 0.75)
    return ff(x, "highpass=f=150,lowpass=f=1500,aecho=0.7:0.5:60:0.3")
S("shutter-rattle", shutter_rattle, do_trim=False, fi=0.08, fo=0.2)


def drawer_open():
    x = C("Wooden_desk_drawer.ogg", 1.9, 1.0)   # wood slide, then the stop
    return ff(x, "highpass=f=60")
S("drawer-open", drawer_open)


def paper_rustle():
    return ff(C("Book_paper_pages_assorted.ogg", 4.25, 0.6), "highpass=f=300")
S("paper-rustle", paper_rustle, fi=0.02, fo=0.1)


def paper_fold_crease():
    # a crisp crease: a short paper scrape, then the thumb pressing the fold down
    scr = ff(C("Book_paper_pages_assorted.ogg", 5.6, 0.3), "highpass=f=800")
    th = ff(trim2(kn("bookPlace2")), "lowpass=f=2500")
    return mix(0.45, (nrm(scr), 0, -2), (nrm(th), 0.18, -6))
S("paper-fold-crease", paper_fold_crease)


def glue_squelch():
    # a wet click and a short pitch drop (the glue stick pressed down)
    d = 0.16; tt = t(d)
    f = 700*np.exp(-tt/0.05) + 140
    tone = np.sin(2*np.pi*np.cumsum(f)/SR)*adsr(len(tt), 0.002, 0.04)
    wet = ff(noise(0.05), "bandpass=f=1500:width_type=q:w=2")*adsr(int(SR*0.05), 0.001, 0.012)
    return mix(0.2, (nrm(tone.astype(np.float32)), 0, 0), (nrm(wet), 0.0, -4))
S("glue-squelch", glue_squelch, peak_db=-5)


def paper_peel():
    # sticky paper peeled off a finger: a short crackly tear, band falling 4 to 1.5 kHz
    d = 0.32; tt = t(d); u = tt/d
    crack = ((rng.random(len(tt)) > 0.97)*rng.standard_normal(len(tt))).astype(np.float32)
    hi = ff(crack + 0.3*noise(d), "bandpass=f=4000:width_type=q:w=1")
    lo = ff(crack + 0.3*noise(d), "bandpass=f=1500:width_type=q:w=1")
    x = (nrm(hi)*(1-u) + nrm(lo)*u)*np.sin(np.pi*u)**0.7
    return x.astype(np.float32)
S("paper-peel", paper_peel, peak_db=-5)


def knock():
    # one soft knuckle knock; cue twice (53.60, 53.85). The source is quiet (peak -39 dBFS), so its
    # hiss is cut: low-passed 2.5 kHz (knuckles on wood have nothing above) and a decay after the hit
    x = ff(C("Knock_on_door.wav", 1.28, 0.22), "lowpass=f=2500,lowpass=f=2500")
    p = int(np.argmax(np.abs(x)))
    e = np.ones_like(x); e[p:] = np.exp(-np.arange(len(x)-p)/SR/0.03)
    return (x*e).astype(np.float32)
S("knock", knock)


def marker_strokes(n, d_stroke, gap):
    # long felt-pen strokes (the fridge's squeak recipe, stretched): squeaky tone and paper friction
    parts = []
    for k in range(n):
        d = d_stroke*float(rng.uniform(0.85, 1.1)); tt = t(d)
        f = 1700 + 500*np.sin(np.pi*tt/d) + 120*np.sin(2*np.pi*45*tt)
        tone = np.sin(2*np.pi*np.cumsum(f)/SR)
        fr = ff(noise(d), "bandpass=f=3500:width_type=q:w=1")
        w = np.sin(np.pi*tt/d)**0.6
        parts.append((((0.5*tone + 0.6*nrm(fr))*w).astype(np.float32), k*(d_stroke+gap), -float(rng.uniform(0, 2))))
    return mix(n*(d_stroke+gap), *parts)
S("marker-strokes", lambda: marker_strokes(3, 0.32, 0.08), do_trim=False, peak_db=-8, fo=0.02)
S("marker-strokes-soft", lambda: marker_strokes(3, 0.2, 0.05), do_trim=False, peak_db=-12, fo=0.02)


def highlighter_swipe():
    # a soft chisel highlighter across paper: Kenney scratch, low-passed, with a felt hiss
    d = 0.3; tt = t(d)
    hiss = ff(noise(d), "bandpass=f=2500:width_type=q:w=0.8")*np.sin(np.pi*tt/d)
    sc = ff(trim2(kn("scratch_002")), "lowpass=f=5000")
    return mix(0.35, (nrm(hiss.astype(np.float32)), 0, -2), (nrm(sc), 0.02, -6))
S("highlighter-swipe", highlighter_swipe, peak_db=-7)


def typing():
    # phone taps (Kenney interface clicks), about 11 a second, 1.3 s for 35.0 to 36.3
    keys = [nrm(ff(trim2(kn(k)), "lowpass=f=6000")) for k in ("click_001", "click_003", "click_005")]
    parts, s, i = [], 0.0, 0
    while s < 1.25:
        parts.append((keys[i % 3], s, -float(rng.uniform(0, 4)))); s += float(rng.uniform(0.07, 0.11)); i += 1
    return mix(1.3, *parts)
S("typing", typing, do_trim=False, peak_db=-5)


def clock_whir():
    # time skipping: the clock tick repeated faster and faster with the pitch rising, 0.5 s
    tk = tick_sample(); parts = []; s = 0.0; k = 0
    while s < 0.46:
        u = s/0.5
        parts.append((nrm(pitch(tk, 1.0 + 1.0*u)), s, -6 + 6*u)); s += 0.07*(1 - 0.75*u); k += 1
    return mix(0.5, *parts)
S("clock-whir", clock_whir, do_trim=False, fi=0.002, fo=0.03)


# ---------------- stings ----------------
def brass(f, d):
    tt = t(d)
    saw = sum(np.sin(2*np.pi*f*h*tt)/h for h in range(1, 12))
    vib = 1 + 0.004*np.sin(2*np.pi*6*tt)
    e = np.minimum(tt/0.02, 1)*np.exp(-np.maximum(tt-0.05, 0)/max(d/2, 0.05))
    return ff((saw*vib*e).astype(np.float32), "lowpass=f=2500")


def tada_sting():
    # "ta-daa": a short G4 then a held C5, brass-like (low-passed saw)
    return mix(0.45, (nrm(brass(392, 0.10)), 0, -2), (nrm(brass(523, 0.33)), 0.11, 0))
S("tada-sting", tada_sting, do_trim=False, fi=0.002, fo=0.05)


def deflate():
    # slide whistle down: sine 1400 to 380 Hz with vibrato and a little breath, 0.5 s
    d = 0.5; tt = t(d); u = tt/d
    f = 1400*(380/1400)**u * (1 + 0.02*np.sin(2*np.pi*7*tt))
    tone = np.sin(2*np.pi*np.cumsum(f)/SR)
    br = ff(noise(d), "bandpass=f=1500:width_type=q:w=1")
    e = np.minimum(tt/0.03, 1)*(1 - 0.6*u)
    return ((tone + 0.12*nrm(br))*e).astype(np.float32)
S("deflate", deflate, do_trim=False, fi=0.005, fo=0.06, peak_db=-6)


def boing_small():
    # a small cartoon spring: 220 Hz with a fast decaying pitch wobble
    d = 0.35; tt = t(d)
    f = 220*(1 + 0.35*np.exp(-tt/0.08)*np.sin(2*np.pi*14*tt)) + 120*np.exp(-tt/0.03)
    x = np.sin(2*np.pi*np.cumsum(f)/SR)*adsr(len(tt), 0.002, 0.12)
    return x.astype(np.float32)
S("boing-small", boing_small, do_trim=False, fi=0.002, fo=0.04, peak_db=-6)


def soft_chime():
    # two soft bell tones (E6, B6) for the crayon-card callback; sine partials, gentle decay
    def bell(f, d):
        tt = t(d)
        x = sum(a*np.sin(2*np.pi*f*r*tt)*np.exp(-tt/(0.5/r)) for r, a in [(1, 1), (2.76, 0.3), (5.4, 0.1)])
        return (x*np.minimum(tt/0.004, 1)).astype(np.float32)
    return mix(0.9, (nrm(bell(1319, 0.9)), 0, 0), (nrm(bell(1976, 0.75)), 0.12, -4))
S("soft-chime", soft_chime, do_trim=False, fi=0.002, fo=0.1, peak_db=-8)
