import numpy as np, soundfile as sf
x,SR=sf.read("../words-r2/cuts/w3-1.wav",always_2d=True); v=x.mean(1); d=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9); e=np.array([d(v[i:i+240]) for i in range(0,len(v)-240,240)]); on=np.flatnonzero(e>e.max()-28); g=np.split(on,np.flatnonzero(np.diff(on)>8)+1); print(len(v)/SR,[(q[0]/200,(q[-1]+1)/200) for q in g if len(q)>3])
o,_=sf.read("../s3/stems-r2/line-agar.wav",always_2d=True); print("old line from sample", np.flatnonzero(abs(o).max(1)>1e-5)[[0,-1]]/SR); y=np.flatnonzero(abs(x).max(1)>1e-5)[[0,-1]]/SR; print("cut",y)
