"""enlarge only what changed; everything else is the approved 2x still, byte for byte"""
import cv2,numpy as np,subprocess,os,sys
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board'); W='work-s4k/'
J={'S4-'+k:('work-s4/out/film/S4-3a.png','frames/S4-3a.png') for k in ('3m','3n','3o','3p','3q','3s','3t')}
J.update({'S4-6a':None,'S4-6b':(W+'out/S4-6a.png','6a'),'S4-6d':(W+'out/S4-6a.png','6a'),'S4-4k':('work-s4/out/film/S4-4f.png','frames/S4-4f.png'),'S4-4l':('work-s4/out/film/S4-4a.png','frames/S4-4a.png')})
if len(sys.argv)>1:
    os.makedirs(W+'up2/in',exist_ok=True); os.makedirs(W+'up2/x4',exist_ok=True); box={}
    for k,b in J.items():
        a=cv2.imread(W+f'out/{k}.png')
        if b: d=np.abs(a.astype(int)-cv2.imread(b[0]).astype(int)).max(2)>1; ys,xs=np.where(d); x0,y0,x1,y1=max(xs.min()-40,0),max(ys.min()-40,0),min(xs.max()+40,941),min(ys.max()+40,1672)
        else: x0,y0,x1,y1=0,0,941,1672
        box[k]=[int(v) for v in (x0,y0,x1,y1)]; cv2.imwrite(W+f'up/in/{k}.png',a[y0:y1,x0:x1])
    import json; json.dump(box,open(W+'up2/box.json','w')); print(box)
else:
    import json; box=json.load(open(W+'up2/box.json')); os.makedirs(W+'out/x2',exist_ok=True); ref={}
    for k in ['S4-6a']+[k for k in J if k!='S4-6a']:
        b=J[k]; x0,y0,x1,y1=box[k]; u=cv2.imread(W+f'up/x4/{k}.png'); a=cv2.imread(W+f'out/{k}.png')
        if not b: o=cv2.resize(u,(1882,3344),interpolation=cv2.INTER_AREA); ref['6a']=o
        else:
            u=cv2.resize(u,((x1-x0)*2,(y1-y0)*2),interpolation=cv2.INTER_AREA).astype(np.float32); B2=(ref['6a'] if b[1]=='6a' else cv2.imread(b[1])).astype(np.float32); d=(np.abs(a.astype(int)-cv2.imread(b[0]).astype(int)).max(2)>1).astype(np.uint8)
            m=cv2.resize(cv2.dilate(d,np.ones((7,7),np.uint8)),(1882,3344),interpolation=cv2.INTER_NEAREST).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),2)[2*y0:2*y1,2*x0:2*x1,None]; o=B2.copy(); o[2*y0:2*y1,2*x0:2*x1]=o[2*y0:2*y1,2*x0:2*x1]*(1-m)+u*m
            print(k,'changed share %.1f %%'%(100*(np.abs(o-B2).max(2)>1).mean())); o=np.clip(o,0,255).astype(np.uint8)
        cv2.imwrite(W+f'out/x2/{k}.png',o)
