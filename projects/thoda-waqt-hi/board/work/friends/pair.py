import sys
from PIL import Image
photo,drawn,out=sys.argv[1:4]
a=Image.open(photo).convert('RGB'); b=Image.open(drawn).convert('RGB')
H=700
a=a.resize((int(a.width*H/a.height),H)); b=b.resize((int(b.width*H/b.height),H))
o=Image.new('RGB',(a.width+b.width+20,H),'white'); o.paste(a,(0,0)); o.paste(b,(a.width+20,0)); o.save(out)
