import sys
from PIL import Image, ImageDraw
files=sys.argv[1:-1] or ['A.png','B.png','C.png']; out=sys.argv[-1] if len(sys.argv)>1 else 'sheet.jpg'
files=files+['../../reference/ref-face-24s.png']
labels=[f.split('/')[-1].replace('.png','') for f in files[:-1]]+['ref 24s']
ims=[Image.open(f).convert('RGB') for f in files]
ims=[im.resize((360,round(im.height*360/im.width)),Image.LANCZOS) for im in ims]
H=max(i.height for i in ims)+30; s=Image.new('RGB',(360*len(ims)+10*(len(ims)-1),H),'white'); d=ImageDraw.Draw(s)
for k,(im,l) in enumerate(zip(ims,labels)):
    x=k*370; s.paste(im,(x,30)); d.text((x+6,8),l,fill='black')
s.save(out,quality=92)
