"""python papa.py a b c heads out"""
import sys; sys.path.insert(0,'scripts'); from lib import *
W,H=3344,1882; s=Image.new('RGB',(W,H),BG)
def bbox(im):
    a=np.abs(np.asarray(im).astype(int)-np.array(BG)).max(2)>10; y=np.where(a.any(1))[0]; x=np.where(a.any(0))[0]; return x[0],y[0],x[-1]+1,y[-1]+1
h=flat_bg(Image.open(sys.argv[4])); h=h.crop(bbox(h)); r=2560/h.width; h=h.resize((2560,round(h.height*r)),Image.LANCZOS); s.paste(h,((W-2560)//2,30)); y=30+h.height+50
bs=[]
for p in sys.argv[1:4]:
    b=flat_bg(Image.open(p)); b=b.crop(bbox(b)); r=(H-y-30)/b.height; bs.append(b.resize((round(b.width*r),H-y-30),Image.LANCZOS))
g=(W-sum(b.width for b in bs))//4; x=g
for b in bs: s.paste(b,(x,y)); x+=b.width+g
print(h.height,[b.size for b in bs]); save(s,sys.argv[5])
