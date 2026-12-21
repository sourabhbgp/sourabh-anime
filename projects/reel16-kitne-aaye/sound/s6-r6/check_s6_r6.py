"""Measure s6-r6 -> cues-s6-r6.json (r5's cues, new line, new last note). bash ../s6/run.sh check_s6_r6.py"""
import json, numpy as np, soundfile as sf
SR=48000; C=json.load(open("../s6/cues-s6-r5.json")); x=sf.read("stems/line-exam.wav")[0]; o=sf.read("../s6/stems-r5/line-exam.wav")[0]; d=lambda y:20*np.log10(np.sqrt(np.mean(y**2))+1e-9)
v=x.mean(1); e=np.array([d(v[i:i+240]) for i in range(0,len(v)-240,240)]); on=np.flatnonzero(e>e.max()-28); g=[(q[0]/200,(q[-1]+1)/200) for q in np.split(on,np.flatnonzero(np.diff(on)>8)+1) if len(q)>3]; print("pieces",g)
a=[q for q in g if q[0]<8.3]; b=[q for q in g if q[0]>=8.3]; W={}
for k,z in C["word_groups"].items():
    if k=="PAPA Exam hi toh hai.": W["PAPA Entrance hi toh hai."]=[round(float(a[0][0]),2),round(float(a[-1][1]),2)]
    else: W[k]=z
C["word_groups"]=W; C["_"]=C["_"].replace("round 5","round 6").replace("s6-r5","s6-r6"); C["S6-6 in its own seconds"]["last note has rung out"]=8.8; C["music"]["theme"]="back at 29.10: file 8.38 to 12.50, the notes that open scene 1; the last note (32.39) dies steadily from 32.80, under -60 dB at 33.6, silent at 33.97"
json.dump(C,open("cues-s6-r6.json","w"),indent=1,ensure_ascii=False); print({k:W[k] for k in list(W)[2:5]}, "subah starts", b[0])
L=lambda x:" ".join("%.0f"%d(x[int(t*SR):int((t+.05)*SR)]) for t in np.arange(8.0,8.55,.05)); print("pause, 50 ms from 8.00: new",L(x)); print("                        old",L(o)); q=abs(np.diff(x[int(8.2*SR):int(8.4*SR)],axis=0)).max(); print("biggest step at the seam %.5f"%q)
m=lambda x,a,b:d(x[int(a*SR):int(b*SR)]); print("first half %.1f dB (old %.1f), second %.1f"%(m(x,6.8,8.1),m(o,6.8,8.1),m(x,8.4,9.4))); y=sf.read("s6-r6.wav")[0]; print("clipped",int((abs(y)>.99).sum()),"last 0.1 s %.0f, 32.8 to 33.9 biggest step %.4f"%(d(y[-4800:]),abs(np.diff(sf.read('stems/music-theme.wav')[0][int(32.7*SR):],axis=0)).max()))
