import sys,json; from PIL import Image, ImageDraw, ImageFilter; import numpy as np
orig,edit,out,boxes=sys.argv[1],sys.argv[2],sys.argv[3],json.loads(sys.argv[4])
A=Image.open(orig).convert('RGB'); E=Image.open(edit).convert('RGB').resize(A.size,Image.LANCZOS)
a=np.asarray(A).astype(float); e=np.asarray(E).astype(float); r=e.copy()
m=Image.new('L',A.size,0); d=ImageDraw.Draw(m)
for b in boxes: d.rounded_rectangle(b,radius=20,fill=255)
m=m.filter(ImageFilter.GaussianBlur(8)); mm=np.asarray(m).astype(float)[...,None]/255
src=a.copy()
for b in boxes:
    x0,y0,x1,y1=b; ab=a[y0:y1,x0:x1]; eb=e[y0:y1,x0:x1]
    print('box',b,'mean abs diff before',round(np.abs(ab-eb).mean(),1))
    g=(eb.reshape(-1,3).mean(0)+1)/(ab.reshape(-1,3).mean(0)+1)
    src[y0:y1,x0:x1]=np.clip(ab*g,0,255)
r=r*(1-mm)+src*mm
Image.fromarray(r.round().astype('uint8')).save(out)
