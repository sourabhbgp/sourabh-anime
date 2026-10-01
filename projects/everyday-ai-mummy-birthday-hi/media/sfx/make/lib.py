import numpy as np, subprocess
SR=48000
def load(path, ss=0, t=None):
    cmd=["ffmpeg","-v","error","-ss",str(ss)]+(["-t",str(t)] if t else [])+["-i",path,"-ac","1","-ar",str(SR),"-f","f32le","-"]
    return np.frombuffer(subprocess.run(cmd,capture_output=True,check=True).stdout,dtype=np.float32).copy()
def env(x, win=0.01):
    n=int(SR*win); m=len(x)//n
    return np.sqrt((x[:m*n].reshape(m,n)**2).mean(1)+1e-12)

import glob, os
rng=np.random.default_rng(16)
def ff(x, af):
    """run a mono float32 array through an ffmpeg audio filter chain"""
    cmd=["ffmpeg","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af",af,"-ac","1","-ar",str(SR),"-f","f32le","-"]
    out=subprocess.run(cmd,input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
    return np.frombuffer(out,dtype=np.float32).copy()
def kn(name):
    p=[q for q in glob.glob(f"kenney/*/Audio/{name}.ogg")]
    assert p, name
    return load(p[0])
def t(d): return np.arange(int(SR*d))/SR
def noise(d): return rng.standard_normal(int(SR*d)).astype(np.float32)
def fade(x, fi=0.005, fo=0.005):
    x=x.copy(); a=int(SR*fi); b=int(SR*fo)
    if a: x[:a]*=np.linspace(0,1,a)
    if b: x[-b:]*=np.linspace(1,0,b)
    return x
def mix(total, *parts):
    """parts: (array, start_s, gain_db)"""
    out=np.zeros(int(SR*total),np.float32)
    for a,s,g in parts:
        i=int(SR*s); a=a[:len(out)-i]; out[i:i+len(a)]+=a*10**(g/20)
    return out
def adsr(n, a, d_tau):
    e=np.exp(-np.arange(n)/SR/d_tau); k=int(SR*a)
    if k: e[:k]*=np.linspace(0,1,k)
    return e
def pitch(x, ratio):
    """resample to change pitch and speed together (cartoon style)"""
    idx=np.arange(0,len(x)-1,ratio); return np.interp(idx,np.arange(len(x)),x).astype(np.float32)
def trim(x, thr_db=-50):
    e=20*np.log10(env(x,0.002)); p=e.max(); on=np.where(e>p+thr_db)[0] if False else np.where(e>max(thr_db, p-45))[0]
    if len(on)==0: return x
    a=max(0,on[0]-1)*int(SR*0.002); b=min(len(x),(on[-1]+3)*int(SR*0.002)); return x[a:b]
def save(name, x, bed=False, outdir=None, peak_db=-3.0, do_trim=True, edge=None, fi=None, fo=None):
    if do_trim and not bed: x=trim(x)
    e=edge if edge is not None else (0.3 if bed else 0.002)
    x=fade(x, fi if fi is not None else e, fo if fo is not None else (edge if edge is not None else (0.3 if bed else 0.02)))
    x=x/np.abs(x).max()*10**(peak_db/20)
    p=os.path.join(outdir,f"{name}.mp3")
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","libmp3lame","-b:a","192k",p],input=x.astype(np.float32).tobytes(),check=True)
    print(f"{name:18} {len(x)/SR:6.2f}s")
