# paste.py cell frame_in frame_out s X0 Y0 ellipse(x0,y0,x1,y1) feather preview.png [polygon json instead of ellipse]
import sys, json
from PIL import Image, ImageDraw, ImageFilter
cell=Image.open(sys.argv[1]).convert('RGB'); fr=Image.open(sys.argv[2]).convert('RGB')
s,X0,Y0=float(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6])
E=sys.argv[7]; fe=float(sys.argv[8])
c=cell.resize((round(cell.width*s),round(cell.height*s)),Image.LANCZOS)
layer=fr.copy(); layer.paste(c,(round(X0),round(Y0)))
m=Image.new('L',fr.size,0); D=ImageDraw.Draw(m)
if E.startswith('['):
    for poly in json.loads(E): D.polygon([tuple(p) for p in poly],fill=255)
else: D.ellipse(list(map(int,E.split(','))),fill=255)
m=m.filter(ImageFilter.GaussianBlur(fe))
out=Image.composite(layer,fr,m); out.save(sys.argv[3])
bb=m.getbbox(); pad=30; bb=(max(0,bb[0]-pad),max(0,bb[1]-pad),min(fr.width,bb[2]+pad),min(fr.height,bb[3]+pad))
k=max(1,int(500/(bb[3]-bb[1])+0.5))
A=fr.crop(bb).resize(((bb[2]-bb[0])*k,(bb[3]-bb[1])*k)); Bm=out.crop(bb).resize(A.size)
P=Image.new('RGB',(A.width*2+6,A.height),'white'); P.paste(A,(0,0)); P.paste(Bm,(A.width+6,0)); P.save(sys.argv[9])
