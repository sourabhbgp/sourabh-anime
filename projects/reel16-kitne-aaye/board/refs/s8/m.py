import sys
from PIL import Image
h=int(sys.argv[2]); i=[Image.open(f).convert('RGB') for f in sys.argv[3:]]; i=[x.resize((x.width*h//x.height,h)) for x in i]
o=Image.new('RGB',(sum(x.width+8 for x in i),h),'white'); X=0
for x in i: o.paste(x,(X,0)); X+=x.width+8
o.save(sys.argv[1])
