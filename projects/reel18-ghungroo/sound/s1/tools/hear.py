"""Words with times + pitch/loudness per word. python hear.py file..."""
import sys,subprocess,numpy as np,mlx_whisper
def load(f,sr=16000): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True).stdout,np.float32)
def f0(x,sr=16000):
    o=[]
    for i in range(0,len(x)-640,160):
        w=x[i:i+640]
        if np.sqrt((w**2).mean())<.01: continue
        w=(w-w.mean())*np.hanning(640); a=np.fft.irfft(abs(np.fft.rfft(w,2048))**2); a=a/a[0]
        k=np.argmax(a[32:200])+32
        if a[k]>.35:o.append(sr/k)
    return np.median(o) if len(o)>2 else 0
if __name__=="__main__":
    for f in sys.argv[1:]:
        x=load(f); r=mlx_whisper.transcribe(x,language="hi",path_or_hf_repo="mlx-community/whisper-large-v3-turbo",word_timestamps=True,condition_on_previous_text=False,temperature=0.0)
        print("==",f,round(len(x)/16000,2))
        for s in r["segments"]:
            for w in s["words"]:
                y=x[int(w["start"]*16000):int(w["end"]*16000)]
                print(f'  {w["start"]:.2f}-{w["end"]:.2f} {w["word"]} {w["probability"]:.2f} f0={f0(y):.0f} dB={20*np.log10(np.sqrt((y**2).mean())+1e-9):.1f}')
        # energy islands
        n=160*2; e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)]); on=e>.012; t=[]; s=None; last=0
        for i,v in enumerate(on):
            if v:
                if s is None: s=i
                last=i
            elif s is not None and i-last>7: t.append((round(s*.02,2),round((last+1)*.02,2))); s=None
        if s is not None: t.append((round(s*.02,2),round((last+1)*.02,2)))
        print("  islands",t)
