"""Pictures of rough/r1 and r2 on the sound, no subtitles. video.py r1 out.mp4 . Rendered in 4 parallel parts, then joined."""
import json,os,subprocess,sys,tempfile
from multiprocessing import Pool
import numpy as np
from PIL import Image
V,OUT=sys.argv[1],sys.argv[2];R="../../";W,H,FPS=1080,1920,30;J=json.load(open(f"timing-{V}.json"));END=J["length"];st=[a for a,_ in J["cuts"].values()]+[END]
P=["rough/r2/A1-step.png","rough/r2/A2-step.png","rough/r2/A3-door.png","rough/r2/A4-caught.png","rough/r1/C-boys.png","rough/r1/B2-hurt.png","rough/r1/D-hide.png","rough/r1/E-silent.png"]
Z=[(1,1.006),(1.006,1.01),(1.01,1.018),(1.018,1.027),(1,1.015),(1,1.06),(1,1),(1.06,1)];JOIN=[0,3,3,0,0,3,6,12]  # frames; 0 = hard
def part(a):
    n0,n1,p=a;im=[]
    for q in P:
        x=Image.open(R+q).convert("RGB");s=1.06*max(W/x.width,H/x.height);im.append(x.resize((round(x.width*s),round(x.height*s)),Image.LANCZOS))
    def shot(i,t):
        u=np.clip((t-st[i])/(st[i+1]-st[i]),-.2,1.2);z=min(1.06,max(1,Z[i][0]+(Z[i][1]-Z[i][0])*u))/1.06;w,h=im[i].size
        return np.asarray(im[i].transform((W,H),Image.AFFINE,(1/z,0,w/2-W/2/z,0,1/z,h/2-H/2/z),Image.BICUBIC)).astype(np.float32)
    f=subprocess.Popen(["ffmpeg","-v","error","-n","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-vf","scale=out_color_matrix=bt709","-c:v","libx264","-crf","17","-preset","fast","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",p],stdin=subprocess.PIPE)
    for n in range(n0,n1):
        t=n/FPS;i=max(k for k in range(8) if n>=round(st[k]*FPS));y=shot(i,t)
        for k in range(1,8):
            j=n-round(st[k]*FPS);m=JOIN[k];h=m//2
            if -h<=j<m-h:c=(j+h+1)/(m+1);y=shot(k-1,t)*(1-c)+shot(k,t)*c
        f.stdin.write(np.clip(y+.5,0,255).astype(np.uint8).tobytes())
    f.stdin.close();return f.wait()
if __name__=="__main__":
    if os.path.exists(OUT):sys.exit(OUT+" exists")
    N=round(END*FPS)
    with tempfile.TemporaryDirectory() as d:
        c=[round(N*k/4) for k in range(5)];ps=[f"{d}/{k}.mp4" for k in range(4)]
        with Pool(4) as p:assert not any(p.map(part,[(c[k],c[k+1],ps[k]) for k in range(4)]))
        open(d+"/l.txt","w").write("".join(f"file '{q}'\n" for q in ps))
        subprocess.run(["ffmpeg","-v","error","-n","-f","concat","-safe","0","-i",d+"/l.txt","-i",J["file"],"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","256k","-t",str(END),"-movflags","+faststart",OUT],check=True)
