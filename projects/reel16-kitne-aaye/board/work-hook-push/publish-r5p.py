import json, os, shutil, numpy as np
from PIL import Image
a,o=[np.asarray(Image.open(f).convert('RGB')).astype(int) for f in('f2-r4.png','f2p.png')]
leg=(a[...,0]>225)&(a[...,1]>185)&(a[...,2]<170); leg[:1000]=False; leg[:,:528]=False; print('her trouser pixels changed:',int((np.abs(a-o).max(-1)[leg]>12).sum()))
t='../frames/S0-push-2p.png'; assert not os.path.exists(t) and not os.path.exists('konte-before-r5p.json')
Image.open('f2p.png').convert('RGB').resize((1882,3344),Image.LANCZOS).save('../frames/.push.tmp.png'); os.replace('../frames/.push.tmp.png',t)
x,y=[np.asarray(Image.open(f).convert('RGB')).astype(int) for f in('../frames/S0-push-2.png',t)]; c=np.abs(x-y).max(-1)>0; ys,xs=np.where(c); print('big frame: changed box x',xs.min(),xs.max(),'y',ys.min(),ys.max(),'of 1882x3344')
shutil.copy2('../konte.json','konte-before-r5p.json'); raw=open('../konte.json').read(); k=json.loads(raw); P=next(c for c in k['cuts'] if c['id']=='S0-push')['panels']
P.insert([p['img'] for p in P].index('frames/S0-push-2.png'),{"img":"frames/S0-push-2p.png","name":"2p. The push, plate still standing","note":"Picture 2 pixel for pixel; only the plate still stands flat and full on the desk corner, as in picture 1. She pulls it down in 2c."})
l=raw.split('\n')[1]; ind=len(l)-len(l.lstrip()); open('../konte.tmp','w').write(json.dumps(k,ensure_ascii=False,indent=ind)+('\n' if raw.endswith('\n') else '')); os.replace('../konte.tmp','../konte.json')
m='../FRAMES-HOOK-PUSH-FINAL.md'; old=open(m).read()
open(m+'.tmp','w').write('''# r5p, 2026-12-22: `frames/S0-push-2p.png` = picture 2 with the plate standing flat and full as in 1, nothing in the air. In Studio to review, before 2; the approved 2 stays as it was.
Only the plate area differs (x 262 to 566, y 908 to 1221 at 941x1672); he, she, the ball and the rest are the pixels of 2. Order for the build: 1, 2p, 2c, 4, 5, 6. No motion checked.

'''+old); os.replace(m+'.tmp',m)
