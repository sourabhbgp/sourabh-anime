"""mouth.py OUT f0 f1 crop(w:h:x:y) wav wav_offset_s [cols]"""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
F="/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi/render/film-NEW1.mp4"
out,f0,f1,crop,wav,off=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5],float(sys.argv[6])
cols=int(sys.argv[7]) if len(sys.argv)>7 else 15
cw,ch,cx,cy=map(int,crop.split(":")); W=150; H=round(W*ch/cw)
n=f1-f0+1
raw=subprocess.run(["ffmpeg","-v","error","-ss",f"{f0/30:.4f}","-i",F,"-frames:v",str(n),"-vf",f"crop={crop},scale={W}:{H}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
k=len(raw)//(W*H*3); arr=np.frombuffer(raw[:k*W*H*3],np.uint8).reshape(k,H,W,3)
a=subprocess.run(["ffmpeg","-v","error","-i",wav,"-ac","1","-ar","48000","-f","s16le","-"],capture_output=True).stdout
a=np.frombuffer(a,np.int16).astype(float)/32768
def rms(fr):
    t=fr/30-off; s=int(t*48000); seg=a[max(0,s):max(0,s+1600)]
    return 20*np.log10(np.sqrt((seg**2).mean())+1e-9) if len(seg) else -99
rows=(k+cols-1)//cols; LH=26
sheet=Image.new("RGB",(cols*W,rows*(H+LH)),(20,20,20)); d=ImageDraw.Draw(sheet); font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc",13)
for i in range(k):
    x,y=(i%cols)*W,(i//cols)*(H+LH); fr=f0+i; r=rms(fr)
    sheet.paste(Image.fromarray(arr[i]),(x,y+LH))
    bw=int(max(0,min(1,(r+60)/50))*W); d.rectangle([x,y+16,x+bw,y+LH-2],fill=(0,200,0) if r>-40 else (90,90,90))
    d.text((x+2,y),f"{fr} {fr/30:.2f} {r:.0f}dB",fill=(255,255,0),font=font)
sheet.save(out,quality=88); print(out,sheet.size)
