"""strips.py OUT cut1 cut2 ... : each row = frames cut-6..cut+12 at width W (env W, default 150)"""
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
F="/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi/render/film-NEW1.mp4"
W=int(os.environ.get("W",150)); H=round(W*1920/1080); B=int(os.environ.get("B",6)); A=int(os.environ.get("A",12))
out=sys.argv[1]; cuts=[int(c) for c in sys.argv[2:]]
n=B+A+1
sheet=Image.new("RGB",(n*W,len(cuts)*H),(30,30,30)); d=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc",max(12,W//9))
for r,c in enumerate(cuts):
    f0=max(0,c-B)
    raw=subprocess.run(["ffmpeg","-v","error","-ss",f"{max(0,f0/30-0.0):.4f}","-i",F,"-frames:v",str(n),"-vf",f"scale={W}:{H}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    k=len(raw)//(W*H*3); arr=np.frombuffer(raw[:k*W*H*3],np.uint8).reshape(k,H,W,3)
    for i in range(k):
        sheet.paste(Image.fromarray(arr[i]),(i*W,r*H))
        fr=f0+i
        d.rectangle([i*W,r*H,i*W+W*0.75,r*H+W//7],fill=(0,0,0))
        d.text((i*W+2,r*H),f"{fr} {fr/30:.2f}",fill=(255,255,0) if fr!=c else (255,80,80),font=font)
sheet.save(out,quality=88); print(out,sheet.size)
