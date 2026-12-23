"""Real sound of the film's stems as bars for the timeline and the level lights. Writes data.js"""
import json,subprocess,numpy as np
A='../../audio/src/'
def load(n):
    r=subprocess.run(['ffmpeg','-v','error','-i',A+n,'-ac','1','-ar','12000','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32)
o={}
for k,n in dict(voice='voice-mummy.wav',fx='fx.wav',beds='beds.wav').items():
    x=load(n); s=12000/100; p=np.array([np.abs(x[int(i*s):int((i+1)*s)]).max(initial=0) for i in range(int(len(x)/s))]); o[k]=[round(float(v),3) for v in (p/p.max())**.6]
o['voice'][:150]=[0]*150  # her first words are cut from the reel's sound (REPORT-R2.md)
open('data.js','w').write('window.WAVE='+json.dumps(o))
print({k:len(v) for k,v in o.items()})
