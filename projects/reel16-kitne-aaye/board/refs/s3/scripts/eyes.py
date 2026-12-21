"""Bring the approved flat shadow under each eye back: its shape from the first drawing, moved to the redraw's eyes."""
from PIL import Image, ImageFilter; import numpy as np, sys
from numpy.lib.stride_tricks import sliding_window_view as sw
def load(f): return np.asarray(Image.open(f+'.png').convert('RGB')).astype(float)
def best(src,dst,b,r=16):                                       # where this eye sits in the redraw
    x0,y0,x1,y1=b; t=src[y0:y1,x0:x1].mean(2); e=[(np.abs(dst[y0+dy:y1+dy,x0+dx:x1+dx].mean(2)-t).mean(),dx,dy) for dy in range(-r,r+1) for dx in range(-r,r+1)]
    return min(e)
JOBS={'ld-a':('ld-a-t1','ld-a-t2',[(478,402,552,428),(600,398,650,420)]),
      'ld-b':('ld-b-t1','ld-b-t2',[(496,318,560,346),(622,345,692,380)]),
      'ld-c':('ld-b-t1','ld-c-t1',[(496,318,560,346),(622,345,692,380)]),
      'ld-d':('ld-d-t1','ld-d-t2',[(495,315,565,345),(608,302,655,326)])}
for k,(s,d,bs) in JOBS.items():
    S,D=load(s),load(d); O=D.copy()
    for b in bs:
        x0,y0,x1,y1=b; e,dx,dy=best(S,D,(x0,y0-45,x1,y1-6))
        dy-=5 if k in('ld-b','ld-c') else 0
        z=S[y0:y1,x0:x1]; k9=z[(z[...,0]>235)&(z[...,0]-z[...,2]>90)]; skin=np.median(k9,0)
        lum=z.mean(2)/skin.mean(); m=((lum<.9)&(lum>.6)&(z[...,0]>z[...,2]+45)).astype(float)
        m=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(2))).astype(float)/255; m=((m-.35)/.3).clip(0,1)
        T=O[y0+dy:y1+dy,x0+dx:x1+dx]; ok=((T.mean(2)>150)&(T[...,0]>T[...,2]+55))[...,None]
        sh=np.median(z[(lum<.88)&(lum>.7)&(z[...,0]>z[...,2]+45)],0)
        new=np.minimum(T,T*(1-m[...,None])+sh*m[...,None]); O[y0+dy:y1+dy,x0+dx:x1+dx]=np.where(ok,new,T)
        print(k,b,'moved',dx,dy,'err',round(e,1),'shadow',sh.astype(int),'px',int(m.sum()))
    if k=='ld-d':
        z=O[318:334,496:522]; bad=(z[...,2]>150)&(np.arange(318,334)[:,None]>=322); z[bad]=np.median(z[(z[...,0]>235)&(z[...,2]<150)],0)   # stray white mark outside the eye
        h=Image.open('ld-dm-t1.png').convert('RGB').crop((1323,648,1433,738)).resize((60,49),Image.LANCZOS); p=np.asarray(h).astype(float)   # the flat soft mouth
        X,Y=572,354; q=O[Y:Y+49,X:X+60]; p=p*(np.median(q[(q[...,0]>235)],0)/np.median(p[p[...,0]>235],0))
        f=np.zeros((49,60)); f[5:-5,5:-5]=1; f=np.asarray(Image.fromarray((f*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2))).astype(float)[...,None]/255
        O[Y:Y+49,X:X+60]=q*(1-f)+p*f
    Image.fromarray(O.clip(0,255).astype('uint8')).save(k+'-e.png')
w=Image.new('RGB',(1640,820))
for i,(k,(s,d,bs)) in enumerate(JOBS.items()):
    x=min(b[0] for b in bs)-60; y=min(b[1] for b in bs)-110
    for j,f in enumerate((d,k+'-e')): w.paste(Image.open(f+'.png').convert('RGB').crop((x,y,x+300,y+300)).resize((405,405),3),(i*410,j*410))
w.save('/private/tmp/claude-501/s/456546152358/scratchpad/eyes.png')
