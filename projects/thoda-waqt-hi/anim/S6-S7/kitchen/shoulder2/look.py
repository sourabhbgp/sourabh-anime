import sys
from PIL import Image, ImageDraw
# usage: look.py out.png box(x0,y0,x1,y1) scale label=path ...
out=sys.argv[1]; box=tuple(int(v) for v in sys.argv[2].split(",")); sc=float(sys.argv[3])
items=[a.split("=",1) for a in sys.argv[4:]]
cols=int(next((v for k,v in items if k=="cols"),len(items))); items=[i for i in items if i[0]!="cols"]
w=int((box[2]-box[0])*sc); h=int((box[3]-box[1])*sc)
rows=(len(items)+cols-1)//cols
sh=Image.new("RGB",(w*cols,h*rows),(40,40,40))
for i,(k,p) in enumerate(items):
    im=Image.open(p).convert("RGB")
    if im.size!=(941,1672): im=im.resize((941,1672),Image.LANCZOS)
    c=im.crop(box).resize((w,h),Image.LANCZOS)
    d=ImageDraw.Draw(c); d.rectangle((0,0,8+7*len(k),14),fill=(0,0,0)); d.text((4,2),k,fill=(255,255,0))
    sh.paste(c,((i%cols)*w,(i//cols)*h))
sh.save(out); print(sh.size)
