import sys; from PIL import Image, ImageDraw, ImageFilter; import numpy as np
orig,edit,out,poly,bike=sys.argv[1],sys.argv[2],sys.argv[3],eval(sys.argv[4]),eval(sys.argv[5])
A=Image.open(orig).convert('RGB'); B=Image.open(edit).convert('RGB').resize(A.size,Image.LANCZOS)
a=np.asarray(A).astype(int); b=np.asarray(B).astype(int)
d=np.abs(a-b).mean(2)
g=Image.new('L',A.size,0); ImageDraw.Draw(g).polygon(poly,fill=255)
m=Image.fromarray(((d>28)*255).astype('uint8')).filter(ImageFilter.MaxFilter(11))
m=Image.fromarray(np.minimum(np.asarray(m),np.asarray(g)))
ImageDraw.Draw(m).rectangle(bike,fill=255)
m=m.filter(ImageFilter.GaussianBlur(3))
mm=np.asarray(m).astype(float)[...,None]/255
r=(a*(1-mm)+b*mm).round().astype('uint8')
Image.fromarray(r).save(out); m.save(out.replace('.png','-mask.png'))
outside=np.asarray(m)==0
print('max diff outside mask:',np.abs(r.astype(int)-a)[outside].max(),'mask %:',round((np.asarray(m)>0).mean()*100,1))
