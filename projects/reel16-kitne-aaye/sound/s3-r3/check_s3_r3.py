"""Measure s3-r3 -> cues-s3-r3.json. bash ../s6/run.sh check_s3_r3.py"""
import json, numpy as np, soundfile as sf
SR=48000; S=.6; rd=lambda n: sf.read(f"stems/{n}.wav",always_2d=True)[0]; d=lambda y:20*np.log10(np.sqrt(np.mean(y**2))+1e-9); O=json.load(open("../s3/cues-s3-r2.json"))
def spans(x,rel,gap):
    v=x.mean(1); e=np.array([d(v[i:i+240]) for i in range(0,len(v)-240,240)]); on=np.flatnonzero(e>e.max()-rel); return [(round(float(g[0]/200),2),round(float((g[-1]+1)/200),2)) for g in np.split(on,np.flatnonzero(np.diff(on)>gap)+1) if len(g)>3]
q=spans(rd("line-agar"),28,8); print("his line",q); W={}
for k,(a,b) in O["word_groups"].items():
    if k.startswith("BETA"): continue
    m=S if a>7.5 else 0; W[k]=[round(a+m,2),round(b+m,2)]
    if k=="PAPA (yawn)": W["BETA Papa..."]=list(q[0]); W["BETA agar entrance mein fail ho gaya toh?"]=[q[1][0],q[-1][1]]
F={k:[{n:round(z+(S if x["start"]>7.5 else 0),2) for n,z in x.items()} for x in v] for k,v in O["sounds"].items()}
for n,x in (("aisa","PAPA Aisa sochte bhi nahi."),("tum","PAPA Tum kar loge.")): r=spans(rd("line-"+n),28,60); assert abs(r[0][0]-W[x][0])<.02 and abs(r[-1][1]-W[x][1])<.02,(r,W[x])
for k,v in F.items(): assert len(spans(rd("fx-"+k),26,16))==len(v); assert all(abs(a[0]-b["start"])<.02 for a,b in zip(spans(rd("fx-"+k),26,16),v)),(k,v)
json.dump({"_":"Scene 3 round 3, MEASURED from stems/. SCENE seconds, 0.00 = the cut in; frame = round(s * 30). Word groups: 28 dB under the line's loudest.","length_s":14.2,"cuts":{"was 2.80":2.80,"was 11.00":11.60},"word_groups":W,"sounds":F,"music":None,"moved":"everything after his question 0.60 s (18 frames) later than in s3-r2"},open("cues-s3-r3.json","w"),indent=1,ensure_ascii=False)
for k,v in W.items(): print("  %-45s %5.2f %5.2f"%(k,*v))
e=list(W.values()); print("wait after Papa... %.2f | question hangs %.2f"%(W["BETA agar entrance mein fail ho gaya toh?"][0]-W["BETA Papa..."][1],W["PAPA Aisa sochte bhi nahi."][0]-W["BETA agar entrance mein fail ho gaya toh?"][1]))
r=rd("room"); print("room, 0.1 s levels: over the change 6.3 to 7.1:"," ".join("%.0f"%d(r[int(t*SR):int((t+.1)*SR)]) for t in np.arange(6.1,7.4,.1)),"| elsewhere %.0f"%d(r)); o=sf.read("../s3/stems-r2/room.wav")[0]; print("end of the room as before: %.0f dB"%d(r[-2*SR:]-o[-2*SR:]))
y=sf.read("s3-r3.wav")[0]; print("clipped",int((abs(y)>.99).sum()))
