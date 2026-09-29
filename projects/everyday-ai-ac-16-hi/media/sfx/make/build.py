import sys
from lib import *
import lib

OUT = "/Users/sourabh/Desktop/instagram-brand/projects/everyday-ai-ac-16-hi/media/sfx"
os.makedirs(OUT, exist_ok=True)
only = sys.argv[1:]

def trim2(x, below=45):
    e = 20*np.log10(env(x, 0.002)); on = np.where(e > e.max()-below)[0]
    s = int(SR*0.002)
    return x[max(0, on[0]-1)*s:min(len(x), (on[-1]+3)*s)]
lib.trim = trim2

def S(name, fn, **kw):
    if only and name not in only: return
    save(name, fn(), outdir=OUT, **kw)

def level_smooth(x, win=1.5, strength=0.85):
    """ride the level of a bed so it stays steady (slow gain, not a compressor)"""
    e = env(x, 0.05); k = int(win/0.05)
    sm = np.convolve(e, np.ones(k)/k, mode="same")
    g = (np.median(sm)/np.maximum(sm, 1e-6))**strength
    g = np.clip(g, 0.1, 10)
    g = np.interp(np.arange(len(x)), np.arange(len(g))*int(SR*0.05)+int(SR*0.025), g)
    return (x*g).astype(np.float32)

def xfade_cat(parts, xf=1.0):
    out = parts[0]; n = int(SR*xf)
    for p in parts[1:]:
        r = np.linspace(0, 1, n)
        out = np.concatenate([out[:-n], out[-n:]*np.sqrt(1-r) + p[:n]*np.sqrt(r), p[n:]])
    return out.astype(np.float32)

def loopable(x, xf=1.0):
    """crossfade the tail into the head so the file loops without a click"""
    n = int(SR*xf); r = np.linspace(0, 1, n)
    head = x[:n]*np.sqrt(r) + x[-n:]*np.sqrt(1-r)
    return np.concatenate([head, x[n:-n]]).astype(np.float32)

# ---------------- ambience beds ----------------
def amb_cicadas():
    src = "commons/Cicada_20200619.wav"
    segs = [load(src, 0, 6.8), load(src, 22.5, 13), load(src, 46.5, 13.5)]
    x = xfade_cat(segs + segs[::-1] + segs[:2], 1.0)
    x = ff(x, "highpass=f=180,highpass=f=180")
    x = level_smooth(x)
    return x[:int(SR*52)]
S("amb-cicadas-bed", lambda: amb_cicadas()[:int(SR*42)], bed=True)
S("amb-cicadas", lambda: amb_cicadas()[int(SR*1.0):int(SR*7.5)], bed=True, fi=0.0, fo=1.5)

def amb_street():
    src = "commons/Sunday_in_the_city_street_noise1.ogg"
    x = xfade_cat([load(src, 0, 21), load(src, 40, 22)], 1.5)
    x = ff(x, "highpass=f=90,lowpass=f=3500,lowpass=f=3500")   # distant
    x = level_smooth(x, 3, 0.6)
    horn = ff(load("commons/Car_Horn.wav"), "lowpass=f=2200,highpass=f=300,aecho=0.8:0.6:120|260:0.35|0.2")
    horn = fade(trim2(horn)[:int(SR*0.9)], 0.02, 0.3)
    x = x/np.abs(x).max()
    x = x[:int(SR*6.5)]
    return mix(6.5, (x, 0, 0), (horn/np.abs(horn).max(), 2.2, -16))
S("amb-street-heat", amb_street, bed=True, fi=0.02, fo=1.5)

def fan_hum():
    d = 62
    tt = t(d)
    air = ff(noise(d), "lowpass=f=500,lowpass=f=500,highpass=f=60")
    air = air/np.abs(air).max()
    # three blades at about 4.8 rev/s: a soft 14.4 Hz swish, periodic so it loops
    am = 1 + 0.25*np.sin(2*np.pi*14.4*tt)
    motor = 0.05*np.sin(2*np.pi*100*tt) + 0.02*np.sin(2*np.pi*200*tt)
    x = air*am*0.6 + motor
    # slow creak every 7.5 s, pitched down, low
    cr = [pitch(kn(c), 0.7) for c in ("creak1", "creak2", "creak3")]
    parts = [(x, 0, 0)]
    for i, s in enumerate(np.arange(3.0, d-2, 7.5)):
        c = cr[i % 3]; parts.append((c/np.abs(c).max()*0.6, s, -15))
    y = mix(d, *parts)
    return loopable(y, 1.0)[:int(SR*60)]
S("amb-fan-hum", fan_hum, bed=True)

def ac_hum():
    d = 22; tt = t(d)
    air = ff(noise(d), "highpass=f=180,lowpass=f=2200,lowpass=f=2200")
    air = air/np.abs(air).max()
    drift = 1 + 0.06*np.sin(2*np.pi*0.1*tt)
    tone = 0.035*np.sin(2*np.pi*100*tt) + 0.012*np.sin(2*np.pi*300*tt)
    return loopable(air*drift*0.5 + tone, 1.0)[:int(SR*20)]
S("ac-hum", ac_hum, bed=True)
S("ac-hum-short", lambda: ac_hum()[:int(SR*4)], bed=True, fi=0.3, fo=0.8)

# ---------------- foley ----------------
def door_bang():
    a = kn("doorClose_4"); b = kn("impactWood_heavy_000")
    thump = np.sin(2*np.pi*55*t(0.35))*adsr(int(SR*0.35), 0.003, 0.08)
    return mix(1.0, (a/np.abs(a).max(), 0, 0), (b/np.abs(b).max(), 0.005, -3), (thump, 0.0, -4))
S("door-bang", door_bang)

def bag_drop():
    a = kn("dropLeather"); b = kn("impactSoft_heavy_000")
    return mix(0.7, (a/np.abs(a).max(), 0, 0), (b/np.abs(b).max(), 0.0, -4))
S("bag-drop", bag_drop)

def footsteps_scuff():
    step = kn("footstep_concrete_001")
    drag = ff(noise(0.3), "bandpass=f=1800:width_type=q:w=0.8,bandpass=f=1800:width_type=q:w=0.8")
    drag = drag*adsr(len(drag), 0.03, 0.09)
    return mix(0.45, (step/np.abs(step).max(), 0, 0), (drag/np.abs(drag).max(), 0.04, -8))
S("footsteps-scuff", footsteps_scuff)

def water_drop():
    d = 0.18; tt = t(d)
    f = 700 + 1300*(1-np.exp(-tt/0.025))          # the upward "plink"
    ph = 2*np.pi*np.cumsum(f)/SR
    x = np.sin(ph)*adsr(len(tt), 0.001, 0.045)
    splat = ff(noise(0.05), "bandpass=f=3000:width_type=q:w=1")*adsr(int(SR*0.05), 0.001, 0.01)
    return mix(0.25, (splat/np.abs(splat).max(), 0, -10), (x, 0.004, 0))
S("water-drop", water_drop)

def paper_flap():
    a = kn("bookFlip1"); return a
S("paper-flap", paper_flap)

def sofa_squeak():
    # cartoon sofa spring: a short rising-falling squeak plus a creak
    d = 0.32; tt = t(d)
    f = 820 + 380*np.sin(np.pi*tt/d) + 25*np.sin(2*np.pi*38*tt)
    ph = 2*np.pi*np.cumsum(f)/SR
    sq = (np.sin(ph) + 0.35*np.sin(2*ph) + 0.15*np.sin(3*ph))*np.sin(np.pi*tt/d)**0.6
    cr = pitch(kn("creak3"), 1.25)
    return mix(0.45, (sq/np.abs(sq).max(), 0, -3), (cr/np.abs(cr).max(), 0.0, -5))
S("sofa-squeak", sofa_squeak, peak_db=-7)

def gulp():
    return ff(load("commons/Swallowing_gulp.ogg"), "highpass=f=80")
S("gulp", gulp)

def tick_sample():
    x = load("commons/LA2_kitchen_clock.ogg", 0.40, 0.25)
    e = env(x, 0.001); i = int(np.argmax(e))*48
    return fade(x[max(0, i-96):i+int(SR*0.07)], 0.001, 0.02)

def clock_tick():
    tk = tick_sample(); tock = pitch(tk, 0.8)
    parts = []
    for k in range(20):   # tick-tock, 0.5 s apart, 10 s
        parts.append((tk if k % 2 == 0 else tock, k*0.5, 0 if k % 2 == 0 else -2))
    return mix(2.5, *parts[:5])
S("clock-tick", clock_tick, bed=True, fi=0.002, fo=0.3)

def clock_tick_fast():
    tk = pitch(tick_sample(), 1.15); tock = pitch(tk, 0.8)
    parts = [((tk if k % 2 == 0 else tock), k*0.14, 0 if k % 2 == 0 else -2) for k in range(43)]
    return mix(1.5, *parts[:11])
S("clock-tick-fast", clock_tick_fast, bed=True, fi=0.002, fo=0.15)

def beep(f, d, h=0.3):
    tt = t(d); x = np.sin(2*np.pi*f*tt) + h*np.sin(2*np.pi*3*f*tt)
    return fade(x.astype(np.float32), 0.004, 0.02)

def remote_beep():
    return mix(0.12, (beep(2400, 0.07, 0.15), 0, 0))
S("remote-beep", remote_beep, peak_db=-12)

def ac_start_chirp():
    # the indoor unit's two-note "on" chime, then a soft relay click
    n1 = beep(1568, 0.11, 0.1); n2 = beep(2093, 0.16, 0.1)
    n2 = n2*np.exp(-np.arange(len(n2))/SR/0.09)
    clk = kn("switch_002") if glob.glob("kenney/*/Audio/switch_002.ogg") else np.zeros(10, np.float32)
    return mix(0.5, (n1, 0, 0), (n2, 0.13, 0), (clk/np.abs(clk).max(), 0.33, -12))
S("ac-start-chirp", ac_start_chirp, peak_db=-9)

def ac_flap_motor():
    d = 1.1; tt = t(d)
    saw = 2*((tt*140) % 1) - 1
    buzz = ff(saw.astype(np.float32), "bandpass=f=1200:width_type=q:w=0.9")
    steps = 0.6 + 0.4*(np.sin(2*np.pi*45*tt) > 0)
    e = np.minimum(1, np.minimum(tt/0.08, (d-tt)/0.15))
    return (buzz*steps*e).astype(np.float32)
S("ac-flap-motor", ac_flap_motor)

def ac_strain():
    d = 6.2; tt = t(d)
    f = 72 + 6*np.sin(2*np.pi*0.5*tt) + 3*np.sin(2*np.pi*1.25*tt)   # periods divide 8 s: loops
    ph = 2*np.pi*np.cumsum(f)/SR
    hum = np.sin(ph) + 0.5*np.sin(2*ph) + 0.3*np.sin(3*ph) + 0.2*np.sin(5*ph)
    rattle = ff(noise(d), "bandpass=f=900:width_type=q:w=1.2")
    rattle = rattle/np.abs(rattle).max()*(0.5+0.5*np.sin(2*np.pi*f/2*0+2*np.pi*12*tt))
    wheeze = ff(noise(d), "bandpass=f=2500:width_type=q:w=2")*(0.5+0.5*np.sin(2*np.pi*0.5*tt))
    x = hum/np.abs(hum).max() + 0.25*rattle + 0.12*wheeze/np.abs(wheeze).max()
    return x.astype(np.float32)
S("ac-strain", ac_strain, bed=True, peak_db=-8, fi=0.15, fo=0.4)

def meter_whir():
    d = 2.6; tt = t(d)
    f = 60*np.exp(np.log(5)*tt/d)                     # 60 to 300 Hz, faster and faster
    ph = 2*np.pi*np.cumsum(f)/SR
    tone = np.sin(ph) + 0.4*np.sin(2*ph) + 0.2*np.sin(3*ph)
    tick = (np.sin(ph/4) > 0.97).astype(np.float32)   # the disc's mark passing
    tick = ff(tick, "bandpass=f=2500:width_type=q:w=2")
    air = ff(noise(d), "bandpass=f=1500:width_type=q:w=1")
    e = np.minimum(1, tt/0.15)*np.minimum(1, (d-tt)/0.2)
    x = tone/np.abs(tone).max()*0.8 + 0.4*tick/np.abs(tick).max() + 0.1*air/np.abs(air).max()*(tt/d)
    return (x*e*(0.6+0.4*tt/d)).astype(np.float32)
S("meter-whir", meter_whir, peak_db=-8)

def paper_unroll():
    d = 1.6; tt = t(d)
    rust = load("commons/Book_paper_pages_assorted.ogg", 58.0, d)
    rust = ff(rust, "highpass=f=400")
    pulse = (np.sin(2*np.pi*55*tt) > 0.6).astype(np.float32)   # receipt-printer feed buzz
    feed = ff(pulse, "bandpass=f=1400:width_type=q:w=1.5")
    e = np.minimum(1, tt/0.05)*np.minimum(1, (d-tt)/0.2)
    x = rust/np.abs(rust).max() + 0.35*feed/np.abs(feed).max()
    return (x*e).astype(np.float32)
S("paper-unroll", paper_unroll)

def paper_slap():
    a = kn("bookPlace1"); b = kn("card-place-1")
    return mix(0.6, (a/np.abs(a).max(), 0, 0), (b/np.abs(b).max(), 0.0, -3))
S("paper-slap", paper_slap)

def shoulder_pat():
    a = ff(kn("impactSoft_medium_000"), "lowpass=f=3000")
    a = a/np.abs(a).max()
    return mix(0.45, (a, 0, 0), (a, 0.2, -4))
S("shoulder-pat", shoulder_pat)

def cushion_puff():
    a = kn("impactSoft_heavy_001"); a = a/np.abs(a).max()
    air = ff(noise(0.4), "lowpass=f=1500,highpass=f=200")*adsr(int(SR*0.4), 0.01, 0.1)
    return mix(0.6, (a, 0, 0), (air/np.abs(air).max(), 0.01, -8))
S("cushion-puff", cushion_puff)

def swish_soft():
    d = 0.35; tt = t(d)
    n = noise(d)
    # a band sweeping up then down, bell-shaped envelope
    lo = ff(n, "bandpass=f=900:width_type=q:w=1.2"); hi = ff(n, "bandpass=f=2600:width_type=q:w=1.2")
    w = np.sin(np.pi*tt/d)
    x = (lo*(1-tt/d) + hi*(tt/d))*w**2
    cl = kn("cloth3")
    return mix(0.5, (x/np.abs(x).max(), 0, 0), (cl/np.abs(cl).max(), 0.02, -9))
S("swish-soft", swish_soft)

def sizzle():
    x = load("commons/Frying_fries_going_in_and_out_of_oil.ogg", 1.9, 1.7)
    x = ff(x, "highpass=f=1500")
    return fade(x, 0.02, 0.5)
S("sizzle", sizzle)

# ---------------- comic stings ----------------
def record_scratch():
    # a bright chord plus noise, read back and forth at a changing speed (a DJ scratch)
    d = 1.0; tt = t(d)
    src = sum(np.sin(2*np.pi*f*tt)*(0.6**i) for i, f in enumerate([220, 277, 330, 440, 554, 660]))
    saw = sum(np.sin(2*np.pi*k*330*tt)/k for k in range(1, 12))
    src = src/np.abs(src).max() + 0.5*saw/np.abs(saw).max() + 0.06*ff(noise(d), "highpass=f=1500")
    n = int(SR*0.55); u = np.arange(n)/n
    speed = np.where(u < 0.35, 1.6*np.sin(np.pi*u/0.35), -1.2*np.sin(np.pi*(u-0.35)/0.65))
    pos = int(SR*0.3) + np.cumsum(speed)
    y = np.interp(pos, np.arange(len(src)), src)*np.abs(speed)**0.7
    y = ff(y.astype(np.float32), "highpass=f=250,lowpass=f=7000")
    crackle = ff((rng.random(n) > 0.9985).astype(np.float32)*rng.standard_normal(n).astype(np.float32), "highpass=f=2000")
    return (y/np.abs(y).max() + 0.15*crackle).astype(np.float32)
S("record-scratch", record_scratch)

def gavel():
    a = kn("impactWood_heavy_001"); b = kn("impactPlank_medium_001")
    hit = mix(0.5, (a/np.abs(a).max(), 0, 0), (b/np.abs(b).max(), 0, -4))
    return mix(0.8, (hit, 0, 0), (hit, 0.22, -5))
S("gavel", gavel)

def stamp_thud():
    a = kn("impactPlank_medium_000"); b = kn("impactSoft_heavy_002")
    thump = np.sin(2*np.pi*70*t(0.3))*adsr(int(SR*0.3), 0.002, 0.06)
    return mix(0.8, (a/np.abs(a).max(), 0, -2), (b/np.abs(b).max(), 0, -1), (thump, 0, -3))
S("stamp-thud", stamp_thud)

def bell(f0, d):
    tt = t(d); x = np.zeros_like(tt)
    for r, g, tau in [(1, 1, 0.5), (2.76, 0.5, 0.25), (5.4, 0.3, 0.12), (8.9, 0.15, 0.06)]:
        x += g*np.sin(2*np.pi*f0*r*tt)*np.exp(-tt/tau)
    return fade(x.astype(np.float32), 0.001, 0.05)

def cash_register():
    ka = kn("impactMetal_light_000"); ka = ka/np.abs(ka).max()
    coins = kn("handleCoins"); coins = coins/np.abs(coins).max()
    ch = bell(1760, 1.0)
    return mix(1.3, (ka, 0, -2), (ch/np.abs(ch).max(), 0.10, 0), (bell(2350, 0.8)/1.9, 0.10, -6), (coins, 0.2, -10))
S("cash-register", cash_register)

def crickets():
    d = 4.0; out = np.zeros(int(SR*d), np.float32)
    for f0, period, off, g in [(4600, 0.62, 0.0, 1.0), (4150, 0.71, 0.27, 0.6)]:
        tt = t(0.13); chirp = np.zeros_like(tt)
        car = np.sin(2*np.pi*f0*tt)
        pulses = np.clip(np.sin(2*np.pi*30*tt), 0, 1)**2      # three pulses per chirp
        chirp = (car*pulses*(tt < 0.1)).astype(np.float32)
        s = off
        while s < d-0.15:
            i = int(SR*s); out[i:i+len(chirp)] += g*chirp; s += period
    return out[:int(SR*2.0)]
S("crickets", crickets, bed=True, fi=0.01, fo=0.2)

def gate_creak():
    # an iron gate: the door creak pitched down, a latch clank at the start
    c = pitch(kn("creak2"), 0.8); l = kn("metalLatch")
    return mix(1.2, (l/np.abs(l).max(), 0, -6), (c/np.abs(c).max(), 0.06, 0))
S("gate-creak", gate_creak)

def belan_tap():
    # wood on palm: a light wood knock, low-passed so it lands soft
    a = ff(kn("impactWood_light_002"), "lowpass=f=2500")
    return a
S("belan-tap", belan_tap)
