"""Build this reel's sound effects into ../ (media/sfx). Run from this folder:
    ../../../../../.venv-voice/bin/python build.py [name ...]
Needs the sources beside it (not kept in git; URLs in ../CREDITS.md):
  commons/Frying_fries_going_in_and_out_of_oil.ogg, commons/Sunday_in_the_city_street_noise1.ogg,
  kenney/kenney_rpg-audio, kenney/kenney_impact-sounds, kenney/kenney_interface-sounds (unzipped).
Reel two's files (paper-slap, record-scratch, ...) are copied, not rebuilt: see copy_reel_two()."""
import sys, shutil
from lib import *
import lib

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
OUT = os.path.dirname(HERE)
REEL2 = os.path.join(HERE, "../../../../everyday-ai-ac-16-hi/media/sfx")
only = sys.argv[1:]


def trim2(x, below=45):
    e = 20*np.log10(env(x, 0.002)); on = np.where(e > e.max()-below)[0]
    s = int(SR*0.002)
    return x[max(0, on[0]-1)*s:min(len(x), (on[-1]+3)*s)]
lib.trim = trim2


def S(name, fn, **kw):
    if only and name not in only: return
    save(name, fn(), outdir=OUT, **kw)


def nrm(x): return (x/np.abs(x).max()).astype(np.float32)


def level_smooth(x, win=1.5, strength=0.85):
    e = env(x, 0.05); k = int(win/0.05)
    sm = np.convolve(e, np.ones(k)/k, mode="same")
    g = np.clip((np.median(sm)/np.maximum(sm, 1e-6))**strength, 0.1, 10)
    g = np.interp(np.arange(len(x)), np.arange(len(g))*int(SR*0.05)+int(SR*0.025), g)
    return (x*g).astype(np.float32)


def xfade_cat(parts, xf=1.0):
    out = parts[0]; n = int(SR*xf)
    for p in parts[1:]:
        r = np.linspace(0, 1, n)
        out = np.concatenate([out[:-n], out[-n:]*np.sqrt(1-r) + p[:n]*np.sqrt(r), p[n:]])
    return out.astype(np.float32)


# ---------------- copied from reel two ----------------
def copy_reel_two():
    for n in ["paper-slap", "record-scratch", "gulp", "water-drop", "swish-soft", "cushion-puff",
              "sizzle", "stamp-thud"]:
        if not only or n in only:
            shutil.copy(os.path.join(REEL2, f"{n}.mp3"), os.path.join(OUT, f"{n}.mp3")); print(f"{n:18} copied")
    # shortened to this reel's windows (a file plays once to its end)
    for n, d, fo in [("crickets", 1.6, 0.2), ("clock-tick", 0.95, 0.15)]:
        if not only or n in only:
            x = load(os.path.join(REEL2, f"{n}.mp3"))[:int(SR*d)]
            save(n, x, outdir=OUT, bed=True, fi=0.002, fo=fo)
copy_reel_two()


# ---------------- beds ----------------
FRY = "commons/Frying_fries_going_in_and_out_of_oil.ogg"
STREET = "commons/Sunday_in_the_city_street_noise1.ogg"


def room_tone(d, lp=400, seed_gain=1.0):
    x = ff(noise(d), f"lowpass=f={lp},lowpass=f={lp},highpass=f=50")
    return nrm(x)


def amb_evening():
    # living room, evening: low room tone and a faint far street. No pressure-cooker whistle:
    # none on Commons under CC0 or public domain (all kettles are CC BY-SA or CC BY), so skipped
    # as the storyboard says.
    d = 17.0
    street = xfade_cat([load(STREET, 60, 9.5), load(STREET, 120, 9.5)], 1.5)
    street = ff(street, "highpass=f=120,lowpass=f=2500,lowpass=f=2500")
    street = nrm(level_smooth(street, 3, 0.6))
    return mix(d, (room_tone(d), 0, 0), (street, 0, -9))
S("amb-evening", amb_evening, bed=True, fi=0.3, fo=1.0)


def amb_kitchen():
    # fridge hum (100 Hz mains hum with harmonics, slow compressor wobble) plus soft room tone
    d = 42.0; tt = t(d)
    hum = (np.sin(2*np.pi*100*tt) + 0.5*np.sin(2*np.pi*200*tt) + 0.25*np.sin(2*np.pi*300*tt)
           + 0.1*np.sin(2*np.pi*50*tt))
    hum = hum*(1 + 0.08*np.sin(2*np.pi*0.23*tt)) / 1.8
    buzz = ff(noise(d), "bandpass=f=180:width_type=q:w=2")
    return mix(d, (room_tone(d, 350), 0, 0), (hum.astype(np.float32), 0, -12), (nrm(buzz), 0, -22))
S("amb-kitchen", amb_kitchen, bed=True, fi=0.3, fo=1.5)


def fry_bed(d):
    # the steadier low stretch of the frying source (17 to 28.5 s), crossfaded and repeated
    seg = load(FRY, 17.0, 11.5)
    x = xfade_cat([seg, seg[::-1].copy(), seg], 1.0)
    x = ff(x, "highpass=f=400")
    return level_smooth(x, 1.0, 0.8)[:int(SR*d)]
S("sizzle-bed", lambda: fry_bed(6.5), bed=True, fi=0.15, fo=0.5)
S("sizzle-bed-end", lambda: fry_bed(11.3), bed=True, fi=0.3, fo=1.0)


# ---------------- foley ----------------
def marker_squeak():
    # felt marker stroke: squeaky tone with fast wobble over paper friction, 0.09 s (two cues 0.1 apart)
    d = 0.09; tt = t(d)
    f = 1900 + 350*tt/d + 120*np.sin(2*np.pi*45*tt)
    tone = np.sin(2*np.pi*np.cumsum(f)/SR)
    fr = ff(noise(d), "bandpass=f=3500:width_type=q:w=1")
    w = np.sin(np.pi*tt/d)**0.6
    return ((0.6*tone + 0.5*nrm(fr))*w).astype(np.float32)
S("marker-squeak", marker_squeak, peak_db=-8)


def fridge_open():
    # the seal lets go (a soft suction pop), then the door swings on a short creak pitched up
    pop = ff(noise(0.08), "bandpass=f=600:width_type=q:w=1.5")*adsr(int(SR*0.08), 0.002, 0.018)
    thump = np.sin(2*np.pi*110*t(0.1))*adsr(int(SR*0.1), 0.002, 0.03)
    cr = pitch(trim2(kn("creak1")), 1.3)
    return mix(0.9, (nrm(pop), 0, 0), (thump.astype(np.float32), 0, -6), (nrm(cr)[:int(SR*0.75)], 0.06, -5))
S("fridge-open", fridge_open)


def camera_shutter():
    a = trim2(kn("click_002")); b = trim2(kn("click_004"))
    burst = ff(noise(0.035), "highpass=f=2500")*adsr(int(SR*0.035), 0.001, 0.01)
    return mix(0.12, (nrm(a), 0, 0), (nrm(burst), 0.004, -6), (nrm(b), 0.07, -3))
S("camera-shutter", camera_shutter, do_trim=False, fo=0.01)


def gas_lighter():
    # piezo click, then the burner catching: a soft low whoosh of flame
    click = ff(noise(0.006), "highpass=f=3000")*adsr(int(SR*0.006), 0.0005, 0.0015)
    d = 0.75; tt = t(d)
    flame = ff(noise(d), "lowpass=f=900,highpass=f=80")
    e = np.minimum(tt/0.08, 1)*np.exp(-np.maximum(tt-0.08, 0)/0.25)
    return mix(0.85, (nrm(click), 0, 0), (nrm(flame*e), 0.05, -4))
S("gas-lighter", gas_lighter)


def spatula_clank():
    return kn("impactMetal_light_002")
S("spatula-clank", spatula_clank)


def egg_crack():
    # shell tap and crackle, then the wet drop into the pan
    tap = kn("impactSoft_medium_002")
    n = int(SR*0.06)
    crack = ff(((rng.random(n) > 0.994)*rng.standard_normal(n)).astype(np.float32), "highpass=f=2500")
    wet = ff(noise(0.09), "bandpass=f=900:width_type=q:w=2")*adsr(int(SR*0.09), 0.004, 0.025)
    return mix(0.4, (nrm(tap), 0, -3), (nrm(crack), 0.01, -2), (nrm(wet), 0.09, -6))
S("egg-crack", egg_crack)


def plate_clink():
    return kn("impactPlate_light_001")
S("plate-clink", plate_clink)


def sniff():
    # one sniff = two quick nasal inhales (0.08 s each, 0.11 s apart); cued at 44.20 and 44.50
    def inhale(d=0.08):
        tt = t(d); x = ff(noise(d), "highpass=f=1500,lowpass=f=6000,bandpass=f=3000:width_type=q:w=0.8")
        return (x*np.sin(np.pi*tt/d)**1.5).astype(np.float32)
    return mix(0.22, (nrm(inhale()), 0, -1), (nrm(inhale(0.09)), 0.11, 0))
S("sniff", sniff, peak_db=-5)


def phone_grab():
    sw = load(os.path.join(REEL2, "swish-soft.mp3"))
    cl = trim2(kn("click_001"))
    return mix(0.5, (nrm(sw)[:int(SR*0.35)], 0, -2), (nrm(ff(cl, "lowpass=f=4000")), 0.3, -4))
S("phone-grab", phone_grab)


def phone_scroll():
    return ff(kn("scroll_001")[:int(SR*0.045)], "lowpass=f=5000")   # one tick of the scroll
S("phone-scroll", phone_scroll, peak_db=-6, do_trim=False, fo=0.005)


def pop_soft():
    # a rounder, quieter pop than the library's: a sine blip gliding 900 to 380 Hz
    d = 0.07; tt = t(d)
    f = 380 + 520*np.exp(-tt/0.012)
    x = np.sin(2*np.pi*np.cumsum(f)/SR)*adsr(len(tt), 0.001, 0.02)
    return ff(x.astype(np.float32), "lowpass=f=2500")
S("pop-soft", pop_soft, peak_db=-6)


def typing(d):
    # phone keyboard taps (Kenney interface clicks), about 11 taps a second
    keys = [nrm(ff(trim2(kn(k)), "lowpass=f=6000")) for k in ("click_001", "click_003", "click_005")]
    parts, s, i = [], 0.0, 0
    while s < d-0.05:
        parts.append((keys[i % 3], s, -float(rng.uniform(0, 4)))); s += float(rng.uniform(0.07, 0.11)); i += 1
    return mix(d, *parts)
S("typing", lambda: typing(0.7), do_trim=False, peak_db=-5)
S("typing-short", lambda: typing(0.48), do_trim=False, peak_db=-5)


# ---------------- stings ----------------
def drumroll():
    # synthesized snare roll, 1.15 s, faster and louder towards the stamp at 32.05
    d = 1.15; parts = []
    s = 0.0
    while s < d-0.02:
        u = s/d
        hit_d = 0.06
        body = np.sin(2*np.pi*190*t(hit_d))*adsr(int(SR*hit_d), 0.0005, 0.012)
        wires = ff(noise(hit_d), "highpass=f=1800")*adsr(int(SR*hit_d), 0.0005, 0.02)
        hit = 0.5*body + nrm(wires)
        parts.append((hit.astype(np.float32), s, -14 + 14*u**1.3 - float(rng.uniform(0, 1.5))))
        s += 1/(14 + 16*u)
    return mix(d, *parts)
S("drumroll", drumroll, do_trim=False, fi=0.002, fo=0.01)


def riser():
    # a short riser (0.45 s) for the send at 25.85: noise sweep up plus a gliding tone
    d = 0.45; tt = t(d); u = tt/d
    n = noise(d)
    lo = ff(n, "bandpass=f=800:width_type=q:w=1"); hi = ff(n, "bandpass=f=4000:width_type=q:w=1")
    sweep = nrm(lo)*(1-u) + nrm(hi)*u
    f = 300*4**u
    tone = np.sin(2*np.pi*np.cumsum(f)/SR)
    return ((0.8*sweep + 0.3*tone)*u**1.5).astype(np.float32)
S("riser", riser, do_trim=False, fi=0.01, fo=0.03)
