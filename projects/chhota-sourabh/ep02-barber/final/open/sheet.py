import sys
from PIL import Image
fr=[int(x) for x in sys.argv[2].split(',')]; cols=int(sys.argv[3]); w=int(sys.argv[4])
src=sys.argv[5] if len(sys.argv)>5 else 'frames'
crop=tuple(int(v) for v in sys.argv[6].split(',')) if len(sys.argv)>6 else None
ims=[]
for f in fr:
    im=Image.open(f'{src}/f{f:04d}.png').convert('RGB')
    if crop: im=im.crop(crop)
    ims.append(im.resize((w,int(im.height*w/im.width)),Image.LANCZOS))
h=ims[0].height; rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*w,rows*h))
for i,im in enumerate(ims): S.paste(im,((i%cols)*w,(i//cols)*h))
S.save(sys.argv[1],quality=88)
