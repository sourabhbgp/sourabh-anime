import os,sys
from PIL import Image,ImageDraw,ImageFilter
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board/refs/s4'); W,H=3344,1882; G=(219,217,218); L=Image.LANCZOS
o=lambda f,b=None:(lambda i:i.crop(b) if b else i)(Image.open(f).convert('RGB'))
def fit(i,w=None,h=None): s=min((w or 1e9)/i.width,(h or 1e9)/i.height); return i.resize((round(i.width*s),round(i.height*s)),L)
def out(c,n): c.save(n+'.png'); c.resize((1672,941),L).save(f'/private/tmp/claude-501/s/297108560245/scratchpad/{n}.png')
def mummy():
    c=Image.new('RGB',(W,H),G); c.paste(fit(o('mum-sit-t3-g.png'),h=H),(0,0)); x=1274; w=W-x
    c.paste(fit(o('mum-heads-t2b.png'),w=w),(x,0)); 
    for i,f in enumerate(('mum-hands-a-t2-g.png','mum-hands-b-t2-g.png','mum-hands-c-t1-g.png')): c.paste(o(f).resize((680,680),L),(x+i*695,H-680))
    out(c,'S4-mummy')
def knit():
    c=Image.new('RGB',(W,H),G); c.paste(o('knit-cross-t2-g.png').resize((H,H),L),(0,0)); x=H+20; w=W-x
    a=fit(o('knit-apart-t2-g.png',(40,60,1214,560)),w=w); b=fit(o('knit-through-t2-g.png',(40,60,1214,560)),w=w); k=fit(o('knit-back-t1-g.png',(110,150,1269,1000)),h=H-2*a.height-40)
    c.paste(a,(x,0)); c.paste(b,(x,a.height+20)); y=2*a.height+40; c.paste(k,(x+(w-k.width)//2,y)); out(c,'S4-knitting')
def wet():
    # expression 3: a thin wet highlight lying on each lower lid, just inside the lower lash line (line found per column)
    import numpy as np
    i=o('S4-lead-face3.png'); g=np.asarray(i.convert('L')).astype(int); s=4; m=Image.new('L',(i.width*s,i.height*s),0); d=ImageDraw.Draw(m)
    for x0,x1,y0,y1 in ((590,672,702,724),(796,862,700,722)):
        xs=np.arange(x0,x1); ys=[]
        for x in xs:
            col=g[y0:y1,x]; k=[j for j in range(len(col)) if col[j]<90]; ys.append(y0+max(k) if k else np.nan)
        ys=np.array(ys,float); ok=~np.isnan(ys); f=np.polyfit(xs[ok],ys[ok],2); r=np.polyval(f,xs)-5.2; n=len(xs)
        for j,(x,y) in enumerate(zip(xs,r)):
            t=j/(n-1); w=1.15*min(1,4*t,4*(1-t))+.25; d.ellipse([(x-w)*s,(y-w)*s,(x+w)*s,(y+w)*s],fill=230)
        print('lid',x0,x1,r.round(1)[[0,n//2,-1]])
    m=m.resize(i.size,L); i.paste(Image.new('RGB',i.size,(255,255,255)),(0,0),m); i.save('S4-lead-face3w.png')
def lead():
    c=Image.new('RGB',(W,H),G); a=fit(o('lead-ask-t2.png',(130,0,870,1505)),h=H); b=fit(o('lead-go-t1.png',(130,0,790,1536)),h=H); c.paste(a,(0,0)); c.paste(b,(a.width+16,0)); x=a.width+b.width+32; w=(W-x-16)//2; h=(H-32)//3
    for i,f in enumerate(('S4-lead-face1.png','S4-lead-face2.png','S4-lead-face3w.png','S4-lead-face4.png','S4-lead-face5.png')):
        t=o(f); ww=round(1254*w/h) if w<h else 1254; cw=min(1254,round(1010*w/h)); k=t.crop((627-cw//2,30,627-cw//2+cw,1040)).resize((w,h),L); c.paste(k,(x+(i%2)*(w+16),(i//2)*(h+16)))
    out(c,'S4-lead')
def lean():
    c=Image.new('RGB',(W,H),G); k=o('lean-close-t1b-s-g.png'); k=fit(k,h=H); c.paste(k,(W-k.width,0)); w=(W-k.width-3*16)//3; h=(H-16)//2
    for i,(f,y0) in enumerate((('lean1-t1-s-g.png',30),('lean2-t1-s-g.png',20),('lean3-t4-s-g.png',20),('lean4-t1b-s-g.png',20),('lean5-t1b-s-g.png',20))):
        t=o(f); hh=round(t.width*h/w); c.paste(t.crop((0,y0,t.width,y0+hh)).resize((w,h),L),((i%3)*(w+16),(i//3)*(h+16)))
    out(c,'S4-lean')
if __name__=='__main__':
    for f in sys.argv[1:]: globals()[f]()
