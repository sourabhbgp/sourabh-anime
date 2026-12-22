import sys; from PIL import Image
W=Image.new('RGB',(1800,1200))
for k,(n,b) in enumerate([('p5-3',(500,800,620,920)),('p5-2',(280,540,440,680)),('p5-3',(280,540,440,680)),('p5-3',(330,680,580,930)),('p5-3',(600,1090,860,1330)),('p5-3',(370,560,440,640))]):
    c=Image.open(n+'.png').crop(b); r=min(600/c.width,600/c.height); W.paste(c.resize((int(c.width*r),int(c.height*r)),3),(k%3*600,k//3*600))
W.save(sys.argv[1])
