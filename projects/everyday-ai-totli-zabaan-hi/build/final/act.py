import soundfile as sf, numpy as np, sys
SR=48000; T0=49.9; D='audio-s4-s5/stems-S4S5v9/'
st={n:sf.read(D+n+'.wav',dtype='float32',always_2d=True)[0].mean(1) for n in ['voices','foley','club','music','room']}
def rms(x): return 20*np.log10(np.sqrt((x.astype(np.float64)**2).mean())+1e-9)
a,b,step=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]) if len(sys.argv)>3 else 0.05
t=a
print('film   '+' '.join(f'{n:>6}' for n in st))
while t<b:
    i=int((t-T0)*SR); w=int(step*SR)
    print(f'{t:6.2f} '+' '.join(f'{rms(st[n][i:i+w]):6.0f}' for n in st))
    t+=step
