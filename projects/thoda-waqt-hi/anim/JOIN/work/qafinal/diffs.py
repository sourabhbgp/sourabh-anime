import subprocess, numpy as np, json, sys
f = sys.argv[1]; fps = float(sys.argv[2]); W, H = 135, 240
p = subprocess.Popen(['ffmpeg','-v','error','-i',f,'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','gray','-'], stdout=subprocess.PIPE)
prev=None; d=[]
while True:
    b = p.stdout.read(W*H)
    if len(b)<W*H: break
    a = np.frombuffer(b,np.uint8).astype(np.float32)
    d.append(0.0 if prev is None else float(np.abs(a-prev).mean())); prev=a
json.dump(d, open(sys.argv[3],'w'))
d=np.array(d); med=np.median(d)
print('frames',len(d),'median',round(med,2))
for i in np.where(d>max(6, 4*med))[0]:
    t=i/fps; print(f"{i}\t{int(t//60)}:{t%60:06.3f}\t{d[i]:.1f}\tprev {d[i-1]:.1f} next {d[i+1] if i+1<len(d) else 0:.1f}")
