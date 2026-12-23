import sys; sys.path.insert(0,'projects/reel17-website/board/work/src')
from key import *
from PIL import ImageDraw,ImageFilter
S='/private/tmp/claude-501/s/606503624752/scratchpad/'
rd=lambda n:np.asarray(Image.open(W+n+'.png').convert('RGB')).astype(float)
def skin(x): 
    R,G,Bl=x[...,0],x[...,1],x[...,2]; return (R>205)&(G>120)&(G<R*.74)&(Bl<G*.8)&(Bl>60)
def feat(base,edit,out,c,r,tidy=()):
    b=rd(base); e=rd(edit); y0,y1,x0,x1=c[1]-r[1],c[1]+r[1],c[0]-r[0],c[0]+r[0]; Y0,Y1,X0,X1=560,780,550,770
    mb=np.median(b[Y0:Y1,X0:X1][skin(b[Y0:Y1,X0:X1])],0); me=np.median(e[Y0:Y1,X0:X1][skin(e[Y0:Y1,X0:X1])],0); print(out,mb,me)
    L=e.max(2,keepdims=True)/255; g=1+(mb/me-1)*np.clip(L*1.1,0,1)
    sat=((e.max(2)-e.min(2))/np.maximum(e.max(2),1))[...,None]; g=1+(g-1)*np.clip((sat-.2)/.3,0,1); e=np.clip(e*g,0,255)
    for (a0,b0,a1,b1) in tidy:                                     # lines under the eyes -> skin
        p=e[b0:b1,a0:a1]; m=Image.fromarray(((np.abs(p-mb).max(2)>8)*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1))
        m=np.asarray(m)[...,None]/255; e[b0:b1,a0:a1]=p*(1-m)+mb*m
    k=Image.new('L',(941,1672),0); ImageDraw.Draw(k).ellipse((x0,y0,x1,y1),fill=255); k=np.asarray(k.filter(ImageFilter.GaussianBlur(5)))[...,None]/255.
    if r[0]<999: k=k*(e[...,1]-np.maximum(e[...,0],e[...,2])<60)[...,None]
    Image.fromarray((b*(1-k)+e*k).clip(0,255).astype('uint8')).save(W+out+'.png')
T=[(574,681,636,698),(714,680,792,698)]
feat('S1-05-raw','S1-05b-raw','S1-05b-fin',(659,660),(142,132))
feat('S1-06-v1','S1-06b-raw','S1-06-fin',(678,680),(128,140),T)
feat('S1-07-v1','S1-07b-raw','S1-07-fin',(657,900),(1400,1800))
s=Image.new('RGB',(1950,900))
for n,i in enumerate(['S1-05b','S1-06','S1-07']):
    s.paste(Image.open(W+i+'-fin.png').crop((470,480,860,840)).resize((650,600),3),(n*650,0))
s.paste(Image.open(W+'S1-06-fin.png').crop((560,640,800,710)).resize((1029,300),3),(0,600)); a=Image.open(W+'g-press.png').resize((450,450),3); c=Image.open(W+'press-raw.png').convert('RGB').resize((450,450),3); s=s.crop((0,0,1950,1060)); s.paste(a,(1040,605)); s.paste(c,(1495,605)); s.save(S+'fin.jpg',quality=93)
