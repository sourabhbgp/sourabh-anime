from PIL import Image,ImageDraw,ImageFilter,ImageChops
import numpy as np
B='projects/reel17-website/board/'; W=B+'work/src/'
o=Image.open(B+'frames/S0-room.png').convert('RGB'); r=Image.open(W+'plate-raw.png').convert('RGB')
A=np.asarray(o).astype(int); R=np.asarray(r).astype(int); d=np.abs(A-R).max(2)
for n,(x0,y0,x1,y1) in {'top':(0,0,941,850),'desk left':(0,870,300,1050),'tablet':(440,880,700,975),'under left':(0,1070,160,1672),'right leg':(895,1100,941,1200)}.items(): print(n,'mean',d[y0:y1,x0:x1].mean().round(1),'p99',np.percentile(d[y0:y1,x0:x1],99))
X=np.arange(941)[None,:]; Y=np.arange(1672)[:,None]; ramp=lambda v,a,b:np.clip((v-a)/(b-a),0,1)
desk=ramp(X,230,315)*ramp(Y,970,979); under=ramp(X,40,43)*ramp(Y,1059,1062); pap=ramp(X,632,640)*ramp(Y,914,922)
m=Image.fromarray((np.maximum(np.maximum(desk,under),pap)*255).astype('uint8')); n=Image.composite(r,o,m)
n.save(W+'plate-native.png'); n.resize((1080,1920),3).save(B+'work/plate-room.png')
n.resize((900,1599),3).save('/private/tmp/claude-501/s/606503624752/scratchpad/platecrop.jpg')
# screen rectangles: find dark flat screen edges by scanning from the centre
def rect(im,cx,cy,t=14):
    a=np.asarray(im.convert('RGB')).astype(int); c=np.median(a[cy-20:cy+20,cx-20:cx+20].reshape(-1,3),0)
    ok=lambda x,y:np.abs(a[y,x]-c).max()<t
    def go(dx,dy):
        x,y=cx,cy
        while 0<=x+dx<a.shape[1] and 0<=y+dy<a.shape[0] and (ok(x+dx,y+dy) or ok(min(max(x+2*dx,0),a.shape[1]-1),min(max(y+2*dy,0),a.shape[0]-1))): x+=dx;y+=dy
        return x,y
    return go(-1,0)[0],go(0,-1)[1],go(1,0)[0]+1,go(0,1)[1]+1
print('room',rect(o,225,680),'plate',rect(n,225,680),'mon',rect(Image.open(W+'mon-raw.png'),480,830))

# S1-01: monitor redraw, chair corner removed, registered on the plate. S1-01 px = (plate1080 x - 0, plate1080 y - 334) * 2.16
raw=Image.open(W+'mon-raw.png').convert('RGB')
pm=raw.crop((490,1500,725,1672)).transpose(Image.FLIP_LEFT_RIGHT); fx=Image.new('RGB',raw.size); fx.paste(pm,(706,1500)); 
mm=Image.new('L',raw.size,0); ImageDraw.Draw(mm).rectangle((720,1510,960,1690),fill=255); raw=Image.composite(fx,raw,mm.filter(ImageFilter.GaussianBlur(6)))
k=941/1080; P=[v/k for v in rect(n,225,680)]; M=rect(raw,480,830); T=[P[0]*2.16,(P[1]-334)*2.16,P[2]*2.16,(P[3]-334)*2.16]
sx=(M[2]-M[0])/(T[2]-T[0]); sy=(M[3]-M[1])/(T[3]-T[1])
pad=Image.fromarray(np.pad(np.asarray(raw),((30,30),(30,30),(0,0)),'edge'))
f=pad.transform((1080,1920),Image.AFFINE,(sx,0,M[0]-T[0]*sx+30,0,sy,M[1]-T[1]*sy+30),Image.BICUBIC)
print('plate screen 1080',[round(v,1) for v in P],'S1-01 screen',[round(v,1) for v in T],'raw scale',sx,sy)
big=n.resize((1080,1920),3).transform((1080,1920),Image.AFFINE,(1/2.16,0,0,0,1/2.16,334),Image.BICUBIC)
f.save(W+'S1-01.png'); Image.blend(f,big,.5).save(W+'S1-01-blend.png')
s2=Image.new('RGB',(1400,1244)); s2.paste(f.resize((700,1244),3),(0,0)); s2.paste(Image.open(W+'S1-01-blend.png').resize((700,1244),3),(700,0)); s2.save('/private/tmp/claude-501/s/606503624752/scratchpad/mon.jpg',quality=90)
