"""Scene audio gates: clicks, dropouts, digital silence, voice edges, mono fold-down, phone-band voice margin."""
import json, subprocess, numpy as np
SR = 48000
def load(p, ch=2):
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac",str(ch),"-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
    return x.reshape(-1, ch) if ch > 1 else x
T = json.load(open("timing.json"))
import sys
NAME = sys.argv[1] if len(sys.argv) > 1 else "S1-mix"
mix = load(f"{NAME}.wav"); m = mix.mean(1)
# 1. clicks: a sample step far larger than the local signal (2nd difference vs local RMS)
d2 = np.abs(np.diff(m, 2)); loc = np.sqrt(np.convolve(m**2, np.ones(480)/480, "same"))[1:-1] + 1e-4
clk = np.flatnonzero(d2 > 40 * loc)
print("clicks:", len(clk), np.unique(np.round(clk/SR, 2))[:10])
# 2. edges: first and last 10 ms of the mix
print("edge rms dB  start %.1f  end %.1f" % (20*np.log10(np.sqrt(np.mean(m[:480]**2))+1e-12), 20*np.log10(np.sqrt(np.mean(m[-480:]**2))+1e-12)))
# 3. dropouts: 10 ms frames more than 18 dB under both neighbours 50 ms away (outside the designed muffle)
f = 480; e = 20*np.log10(np.sqrt(np.mean(m[:len(m)//f*f].reshape(-1, f)**2, 1)) + 1e-12)
mu = (T["beats"].get("stunned_muffle_in", -9), T["beats"].get("snap_back", -9))  # round 6: no muffle
drop = [i*f/SR for i in range(5, len(e)-5) if e[i] < e[i-5]-18 and e[i] < e[i+5]-18 and not (mu[0]-0.7 < i*f/SR < mu[1]+0.1)]
print("dropouts:", len(drop), [round(x, 2) for x in drop[:10]])
print("digital silence frames (< -90 dB):", int(np.sum(e < -90)))
# 4. voice files: start and end quiet
for l in T["lines"]:
    v = load(l["file"], 1)
    print(f'  {l["id"]:8} edge dB start {20*np.log10(np.abs(v[:240]).max()+1e-9):6.1f}  end {20*np.log10(np.abs(v[-240:]).max()+1e-9):6.1f}')
# 5. mono fold-down: loss vs stereo per section (cancellation shows as > 3 dB)
for a, b in [(0, 10), (10, 20), (20, 30), (30, len(mix)/SR)]:
    s = mix[int(a*SR):int(b*SR)]; st = 10*np.log10(np.mean(s**2)); mo = 10*np.log10(np.mean(s.mean(1)**2))
    print(f"mono {a:4}-{b:4}s  stereo {st:6.1f}  mono {mo:6.1f}  loss {st-mo:4.1f} dB")
# 6. phone band: voice margin over rain inside 500 Hz to 8 kHz (phone sim chain), mono
def band(p):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-af","pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
SD = "stems" if NAME == "S1-mix" else f"stems-{NAME}"
v, r = band(f"{SD}/voice.wav"), band(f"{SD}/rain.wav")
rms = lambda x: 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
for l in T["lines"]:
    a, b = int(l["voice_on"]*SR), int(l["end"]*SR)
    print(f'phone {l["id"]:8} voice-over-rain {rms(v[a:b])-rms(r[a:b]):5.1f} dB')
