"""Frame sheets and loudness of the packet. Run from the reel folder: ../../.venv-parler/bin/python qa/blind-film-r6/build_packet.py"""
import subprocess,os,sys,tempfile
from PIL import Image,ImageDraw
import numpy as np
F="video/film/film-r6.mp4"; O="qa/blind-film-r6/packet"
def seq(a,b,s):
    r=[];t=a
    while t<b-1e-6: r.append(round(t,2)); t+=s
    return r
# 0.3 s in the hook, 71.4 to 73.5, the push of scene 5 and the rice (87 to 97.8) and from 117 to the end; one a second elsewhere
T=seq(0,5.4,.3)+seq(6,71.1,1)+seq(71.4,73.6,.3)+seq(74,87,1)+seq(87,97.9,.3)+seq(98,117,1)+seq(117,141.65,.3)
N=sorted({min(4252,round(t*30)) for t in T}); W,H=216,384
p=subprocess.Popen(["ffmpeg","-v","error","-threads","2","-i",F,"-vf",f"select='not(mod(n,3))',scale={W}:{H}:flags=lanczos","-fps_mode","passthrough","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
im=[]; k=0; assert all(n%3==0 for n in N); S=set(N)
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    if k in S: im.append(Image.frombytes("RGB",(W,H),b))
    k+=3
assert len(im)==len(N)==len(T),(len(im),len(N),len(T))
for i in range(0,len(im),12):
    s=Image.new("RGB",(W*6,(H+16)*2),"white"); d=ImageDraw.Draw(s); t=T[i:i+12]
    for k,(a,x) in enumerate(zip(im[i:i+12],t)):
        c=(k%6*W,k//6*(H+16)); s.paste(a,(c[0],c[1]+16)); d.text((c[0]+3,c[1]+2),f"t={x:.2f}",fill="black")
    q=lambda x:f"{x:07.2f}".replace(".","_"); s.save(f"{O}/frames/sheet-{q(t[0])}-to-{q(t[-1])}.jpg",quality=90)
r=subprocess.run(["ffmpeg","-v","error","-i",F,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout
y=np.frombuffer(r,"<f4").astype(float)
with open(f"{O}/loudness.txt","w") as f:
    f.write("LOUDNESS: second the 0.5 s window ends, then dB (0 = loudest possible, about -60 or lower = nearly silent)\n")
    for k in range(0,len(y)-12000,24000): f.write(f"{(k+24000)/48000:.1f} {20*np.log10(np.sqrt(np.mean(y[k:k+24000]**2))+1e-9):.1f}\n")
print(len(T),"pictures")
