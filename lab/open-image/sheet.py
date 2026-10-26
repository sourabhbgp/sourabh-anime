import sys
from PIL import Image
out=sys.argv[1]; fs=sys.argv[2:]; H=640
ims=[Image.open(f).convert('RGB') for f in fs]; ims=[i.resize((int(i.width*H/i.height),H)) for i in ims]
c=Image.new('RGB',(sum(i.width for i in ims)+8*(len(ims)-1),H),'white');x=0
for i in ims:c.paste(i,(x,0));x+=i.width+8
c.save(out,quality=85)
