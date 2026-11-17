import sys,json; from PIL import Image, ImageDraw, ImageFilter; import numpy as np
orig,edit,out,boxes=sys.argv[1],sys.argv[2],sys.argv[3],json.loads(sys.argv[4])
A=Image.open(orig).convert('RGB'); E=Image.open(edit).convert('RGB').resize(A.size,Image.LANCZOS)
a=np.asarray(A).astype(float); e=np.asarray(E).astype(float)
ba=np.asarray(A.filter(ImageFilter.GaussianBlur(18))).astype(float); be=np.asarray(E.filter(ImageFilter.GaussianBlur(18))).astype(float)
src=np.clip(a*(be+4)/(ba+4),0,255)
m=Image.new('L',A.size,0); d=ImageDraw.Draw(m)
for b in boxes: d.rounded_rectangle(b,radius=20,fill=255)
m=m.filter(ImageFilter.GaussianBlur(10)); mm=np.asarray(m).astype(float)[...,None]/255
r=e*(1-mm)+src*mm
Image.fromarray(r.round().astype('uint8')).save(out)
inside=np.asarray(m)>250
print(out,'drawing kept: mean abs diff orig-vs-result inside boxes (tone only)',round(np.abs(r-a)[inside].mean(),1))
