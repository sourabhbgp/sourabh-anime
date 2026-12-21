"""S3-desk-top: desk plate + sheet layer + book layers (3 states) at the plan's places. python desk.py desk open half shut sheet out"""
import sys,os; sys.path.insert(0,os.path.dirname(__file__)); from lib import *
D,O,Hf,Sh,Pg,out=sys.argv[1:7]; W,H=941,1672
def key(p):
    a=np.asarray(Image.open(p).convert('RGB')).astype(float); m=np.minimum(a[...,0],a[...,2])-a[...,1]
    al=np.clip(1-(m-25)/140,0,1); c=a.copy()
    lim=a[...,1]+18; c[...,2]=np.where(al<1,np.minimum(c[...,2],lim),c[...,2]); c[...,0]=np.where(al<1,np.minimum(c[...,0],lim),c[...,0])
    im=Image.fromarray(np.dstack([c,al*255]).clip(0,255).round().astype('uint8'),'RGBA')
    b=Image.fromarray((al>0.5).astype('uint8')*255).getbbox(); return im,b
def fit(im,b,w,h): return im.crop(b).resize((w,h),Image.LANCZOS)
def light(l,x,y,desk):
    """the lamp's pool on a layer: multiply by the desk's own light there, normalised."""
    d=np.asarray(desk.filter(ImageFilter.GaussianBlur(40))).astype(float).mean(2)/200.
    t=np.clip((d-.38)/.6,0,1)[...,None]; f=(1-t)*np.array([.66,.72,.82])+t*np.array([1.0,.975,.89])
    a=np.asarray(l).astype(float); hh,ww=a.shape[:2]; p=np.ones((hh,ww,3))*0.5
    ys,xs=np.mgrid[0:hh,0:ww]; p=f[np.clip(ys+y,0,H-1),np.clip(xs+x,0,W-1)]; a[...,:3]*=p; return Image.fromarray(a.clip(0,255).round().astype('uint8'),'RGBA')
def put(base,l,x,y,desk,sh=9):
    s=Image.new('L',(W,H),0); s.paste(l.getchannel('A'),(x+sh-4,y+sh)); s=s.filter(ImageFilter.GaussianBlur(5)).point(lambda v:int(v*.42))
    base.paste(Image.new('RGB',(W,H),(24,34,56)),(0,0),s); q=light(l,x,y,desk); base.paste(q,(x,y),q)
if __name__=='__main__':
    # plate is 6 % wider than the frame; frame window keeps the lamp foot at the right
    P=Image.open(D).convert('RGB').resize((round(W*1.06),round(H*1.06)),Image.LANCZOS); px,py=P.width-W,round((P.height-H)*.35)
    save(P,'layer-desk-plate106.png'); desk=P.crop((px,py,px+W,py+H))
    bw,bh=round(.60*W),round(.27*H); y=round(.36*H); xl,xr=round(.10*W),round(.38*W)
    o,b=key(O); ob=fit(o,b,bw,bh); half=round(bw/2)
    h_,b2=key(Hf); sx,sy=bw/(b[2]-b[0]),bh/(b[3]-b[1])            # same scale and same spine as the open book
    H2=h_.resize((round(h_.width*sx),round(h_.height*sy)),Image.LANCZOS); ox,oy=round(b[0]*sx),round(b[1]*sy)
    hb=Image.new('RGBA',(bw,bh+60),(0,0,0,0)); hb.paste(H2.crop((ox,oy-60,ox+bw,oy+bh)),(0,0))
    s_,b3=key(Sh); sb=fit(s_,b3,half,bh)
    pg,b4=key(Pg); pb=fit(pg,b4,round(.28*W),round(.25*H)); sxp,syp=round(.11*W),round(.37*H)
    for n,l in (('open',ob),('half',hb),('shut',sb),('sheet',pb)): save(l,f'layer-{n}.png')
    F=[]
    from PIL import ImageFont
    M=Image.new('L',(W,H),0); d=ImageDraw.Draw(M); cx,cy=.28*W,.41*H; d.ellipse((cx-.08*W,cy-.032*H,cx+.08*W,cy+.032*H),outline=255,width=4)
    ft=lambda s:ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',s)
    d.text((cx,cy-19),'51',font=ft(44),fill=255,anchor='mm'); d.line((cx-38,cy+5,cx+38,cy+5),fill=255,width=3); d.text((cx,cy+25),'100',font=ft(28),fill=255,anchor='mm')
    red=np.asarray(M)>40
    f=desk.copy(); put(f,pb,sxp,syp,desk,4); put(f,ob,xr,y,desk); F.append(f)
    for l,yy in ((ob,y),(hb,y-60),(sb,y)):
        f=desk.copy(); put(f,pb,sxp,syp,desk,4); g=f.copy(); put(f,l,xl,yy,desk); F.append(f)
        # cover check: any sheet pixel not under an opaque book pixel?
        cov=Image.new('L',(W,H),0); cov.paste(l.getchannel('A'),(xl,yy)); pm=Image.new('L',(W,H),0); pm.paste(pb.getchannel('A'),(sxp,syp))
        c=np.asarray(cov); print('red 51/100 pixels showing:',int((red&(c<250)).sum()),'of',int(red.sum()),end=' | '); print('sheet pixels showing:',int(((np.asarray(pm)>20)&(np.asarray(cov)<250)).sum()))
    t=F[0].copy(); t.paste(Image.new('RGB',(W,H),(200,40,42)),(0,0),M); save(t,'desk-test51.png')
    for i,f in enumerate(F): save(f,f'desk-frame{i+1}.png')
    S=Image.new('RGB',(W*2,H*2)); [S.paste(f,((i%2)*W,(i//2)*H)) for i,f in enumerate(F)]; save(S,out)
