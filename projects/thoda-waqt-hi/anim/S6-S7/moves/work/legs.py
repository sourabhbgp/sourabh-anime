import sys, subprocess, numpy as np
from PIL import Image, ImageDraw
clip=sys.argv[1]; out=sys.argv[2]
raw=subprocess.run(["ffmpeg","-v","error","-i",clip,"-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True,check=True).stdout
v=np.frombuffer(raw,np.uint8).reshape(-1,1152,768,3)
# lower body box per frame from model frames (crop px): legs region y 420..1000
tiles=[]
for i in range(0,len(v),2):
    f=Image.fromarray(v[i][380:1000, 0:768]).resize((256,207))
    ImageDraw.Draw(f).text((4,4),str(i),fill=(255,60,60)); tiles.append(f)
cols=7; rows=(len(tiles)+cols-1)//cols
s=Image.new("RGB",(256*cols,207*rows))
for k,t in enumerate(tiles): s.paste(t,((k%cols)*256,(k//cols)*207))
s.save(out)
