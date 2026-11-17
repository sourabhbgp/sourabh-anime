import sys
from PIL import Image, ImageDraw, ImageFont
# usage: sheet.py out.jpg cols width frame1 frame2 ... (or start:end:step) [--crop x0,y0,x1,y1] [--gamma g]
D='/Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/anim/JOIN/work/qa15/S3b/f/'
args=sys.argv[1:]
crop=None; gamma=None
if '--crop' in args:
    i=args.index('--crop'); crop=tuple(int(v) for v in args[i+1].split(',')); del args[i:i+2]
if '--gamma' in args:
    i=args.index('--gamma'); gamma=float(args[i+1]); del args[i:i+2]
out,cols,w=args[0],int(args[1]),int(args[2])
frames=[]
for a in args[3:]:
    if ':' in a:
        s,e,st=(int(x) for x in a.split(':')); frames+=list(range(s,e+1,st))
    else: frames.append(int(a))
ims=[]
for n in frames:
    im=Image.open(D+'%04d.jpg'%n).convert('RGB')
    if crop: im=im.crop(crop)
    if gamma:
        lut=[min(255,int(255*((v/255)**(1/gamma)))) for v in range(256)]*3
        im=im.point(lut)
    h=int(im.height*w/im.width); im=im.resize((w,h),Image.LANCZOS)
    d=ImageDraw.Draw(im)
    lab='%d  %.3f'%(n,n/24)
    d.rectangle([0,0,len(lab)*7+6,14],fill=(0,0,0)); d.text((3,1),lab,fill=(255,255,0))
    ims.append(im)
rows=(len(ims)+cols-1)//cols
H=ims[0].height
S=Image.new('RGB',(cols*w,rows*H),(40,40,40))
for i,im in enumerate(ims): S.paste(im,((i%cols)*w,(i//cols)*H))
S.save(out,quality=88)
print(out,len(ims))
