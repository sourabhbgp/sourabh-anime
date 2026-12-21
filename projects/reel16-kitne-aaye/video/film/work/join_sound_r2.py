"""join_sound_r2.py OUT.wav : the whole film's sound, 96.20 s + the length in cues-s6-r5.json. Same sum as video/join/join-r3.sh (hook to scene 2 from hook-s1-s2-r3d.mp4, scenes 3 to 5 from their wavs), scene 5's faded last 2 ms rebuilt from its stems (as sound/s6/join_s6.py), then s6-r5.wav.
Then ONE gain for the whole film and a 4x oversampled limiter: about -14 LUFS, balance untouched. Run from the reel folder with uv (numpy, scipy, soundfile, pyloudnorm)"""
import json,sys,subprocess,os,numpy as np,soundfile as sf,pyloudnorm as pl
SR=48000; out=sys.argv[1]; assert not os.path.exists(out); db=lambda x:10**(x/20); I=lambda x:pl.Meter(SR).integrated_loudness(x); N=round(96.2*SR); C=json.load(open("sound/s6/cues-s6-r5.json")); T=round((96.2+C["length_s"])*SR)
dec=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-vn","-ac","2","-ar",str(SR),"-f","f64le","-"],capture_output=True,check=True).stdout,"<f8").reshape(-1,2)
def st(f): x=sf.read(f,always_2d=True)[0]; return np.repeat(x,2,1) if x.shape[1]==1 else x
y=np.zeros((T,2)); a=dec("video/s2r3d/hook-s1-s2-r3d.mp4")[:round(48.866667*SR)]; y[:len(a)]+=a
for f,t in (("sound/s3/s3-lead-in.wav",48.566667),("sound/s3/s3-r2.wav",48.866667),("sound/s4/s4-r4.wav",62.466667),("sound/s5/s5-r3.wav",79.3)):
    x=st(f).copy(); i=round(t*SR)
    if "s5-r3" in f:
        r=sum(st(f"sound/s5/stems-r3/{k}.wav") for k in ("voice","effects","room","music"))[:len(x)]; k=960; print("stems vs s5-r3 before its fade %.6f"%abs(r[-4800:-200]-x[-4800:-200]).max(),"scene 5 ends at",(i+len(x))/SR)
        m=np.linspace(0,1,k//2)[:,None]; x[-k:-k//2]=x[-k:-k//2]*(1-m)+r[-k:-k//2]*m; x[-k//2:]=r[-k//2:]
    e=min(i+len(x),N if "s5" in f else T); y[i:e]+=x[:e-i]
old=dec("video/join/hook-to-s5-r3.mp4"); d=min(len(old),N)-SR; print("against hook-to-s5-r3: difference %.1f dB, film %.1f dB"%tuple(20*np.log10(np.sqrt(np.mean(v**2))) for v in (y[:d]-old[:d],y[:d])))
s=st("sound/s6/s6-r5.wav"); y[N:N+len(s)]+=s[:T-N]; q=np.abs(np.diff(y[N-2400:N+2400],axis=0)).max(1); print("join 96.20: step %.6f, usual %.6f"%(q[2399],np.percentile(q,99)))
def lim(x,c):
    p=subprocess.run(["ffmpeg","-v","error","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-af",f"aresample=192000,alimiter=limit={db(c)}:attack=1:release=150:asc=1:level=0:latency=1,aresample={SR}","-f","f64le","-"],input=x.astype("<f8").tobytes(),capture_output=True,check=True).stdout; z=np.frombuffer(p,"<f8").reshape(-1,2); return np.vstack([z,np.zeros((max(0,len(x)-len(z)),2))])[:len(x)]
i0=I(y); g=-14-i0
for _ in range(3): z=lim(y*db(g),-1.3); g+=-14.2-I(z)
z=lim(y*db(g),-1.3); w=round(.05*SR); red=[20*np.log10((np.sqrt(np.mean(z[k:k+w]**2))+1e-9)/(np.sqrt(np.mean((y[k:k+w]*db(g))**2))+1e-9)) for k in range(0,T-w,w)]
red=np.array(red); print("before %.1f LUFS, gain %+.2f dB, after %.2f LUFS, peak %.2f | limiter: %d of %d windows held by more than 0.5 dB, deepest %.1f dB at %.2f s"%(i0,g,I(z),20*np.log10(abs(z).max()),(red<-.5).sum(),len(red),red.min(),red.argmin()*.05))
for n,t0,t1 in [(k,96.2+a,96.2+b) for k,a,b in json.loads(sys.argv[2])] if len(sys.argv)>2 else []: v=z[round(t0*SR):round(t1*SR)]; print(n,"rms %.1f dB, peak %.1f"%(20*np.log10(np.sqrt(np.mean(v**2))+1e-9),20*np.log10(abs(v).max()+1e-9)))
sf.write(out,z,SR,subtype="PCM_24"); print(out,len(z)/SR)
