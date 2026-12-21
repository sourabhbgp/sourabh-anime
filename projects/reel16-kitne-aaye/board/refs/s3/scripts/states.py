"""S3-lead-states sheet: python states.py h3 h4 h5 f3 f4 f5 out"""
import sys; sys.path.insert(0,'scripts'); from lib import *
h=sys.argv[1:4]; f=sys.argv[4:7]; W,H=3072,1728
s=Image.new('RGB',(W,H),BG)
def bbox(im):
    a=np.abs(np.asarray(im).astype(int)-np.array(BG)).max(2)>10; y=np.where(a.any(1))[0]; x=np.where(a.any(0))[0]; return x[0],y[0],x[-1]+1,y[-1]+1
for i in range(3):
    a=flat_bg(Image.open(h[i])); a=a.crop((120,20,1140,1250)); r=790/a.height; a=a.resize((round(a.width*r),790),Image.LANCZOS)
    s.paste(a,(i*1024+512-a.width//2,30))
    b=flat_bg(Image.open(f[i])); b=b.crop(bbox(b)); r=min(860/b.height,960/b.width); b=b.resize((round(b.width*r),round(b.height*r)),Image.LANCZOS)
    s.paste(b,(i*1024+512-b.width//2,H-20-b.height))
save(s,sys.argv[7])
