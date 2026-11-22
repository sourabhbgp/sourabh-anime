"""List transient events in files: onset s, peak dBFS, length above -30 dB rel, centroid Hz. python onsets.py files..."""
import sys, subprocess, numpy as np
SR = 48000
def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
for p in sys.argv[1:]:
    x = load(p); H = 240
    e = np.array([np.sqrt(np.mean(x[i:i+H]**2)) for i in range(0, len(x)-H, H)]) + 1e-9
    db = 20*np.log10(e); floor = np.percentile(db, 20)
    ev = []; i = 1
    while i < len(db):
        if db[i] > floor + 15 and db[i] - db[max(0,i-4)] > 8:
            pk = i + int(np.argmax(db[i:i+20])); j = pk
            while j < len(db)-1 and db[j] > db[pk]-30 and db[j] > floor+6: j += 1
            seg = x[pk*H:pk*H+4800]; sp = np.abs(np.fft.rfft(seg*np.hanning(len(seg)))); f = np.fft.rfftfreq(len(seg), 1/SR)
            ev.append(f"{i*H/SR:6.2f}s pk{db[pk]:5.0f} len{(j-i)*H/SR:4.2f} c{int(np.sum(f*sp)/np.sum(sp)):5d}")
            i = j
        i += 1
    print(f"== {p} dur {len(x)/SR:.1f} floor {floor:.0f} dB, {len(ev)} events")
    for s in ev[:25]: print("  ", s)
