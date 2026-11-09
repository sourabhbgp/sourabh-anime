import cv2, json, numpy as np, sys
g=json.load(open('build/fix-ending/grid.json'))
def ov(path,G,box,out,k):
    im=cv2.imread(path); x0,y0,x1,y1=box; c=cv2.resize(im[y0:y1,x0:x1],None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); h,w=c.shape[:2]
    for n,v in G.items():
        if n in ('L','m1a','m1b','ca','cb','R'):
            X=int(round((v-x0)*k))
            if 0<=X<w: c[:,X]=(255,255,0)
        else:
            Y=int(round((v-y0)*k))
            if not 0<=Y<h: continue
            a,b=((0,(G['ca']-x0)*k) if n.endswith('_L') else ((G['cb']-x0)*k,w)); a=int(max(a,0)); b=int(min(max(b,0),w))
            c[Y,a:b]=(255,255,0)
    cv2.imwrite(out,c)
key='S9-window_2x' if sys.argv[1]=='w' else 'S9-house_2x'
ov('build/up-s78/%s.png'%key[:-3],g[key],tuple(map(int,sys.argv[2:6])),'build/fix-ending/ov.png',float(sys.argv[6]))
