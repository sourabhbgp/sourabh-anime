# shared camera, levels, writer. All scripts run from projects/reel16-kitne-aaye
import cv2,numpy as np,subprocess,os
W='video/s1/workB/'; OW,OH=1080,1920; rd=lambda p:cv2.imread(p).astype(np.float32); ease=lambda t:(lambda t:t*t*(3-2*t))(min(1.,max(0.,t)))
def mat(H,Wd,s,fx,fy,dx=0.,dy=0.):
    b=max(OW/Wd,OH/H)*1.0005; ox,oy=(OW-Wd*b)/2,(OH-H*b)/2; k=b*s; px,py=fx*b+ox,fy*b+oy
    M=np.float32([[k,0,px-fx*k+dx*k],[0,k,py-fy*k+dy*k]])*2; M[:,2]+=.5; return M
def cam(im,s,fx,fy,dx=0.,dy=0.,border=cv2.BORDER_REPLICATE):
    big=cv2.warpAffine(im,mat(*im.shape[:2],s,fx,fy,dx,dy),(OW*2,OH*2),flags=cv2.INTER_CUBIC,borderMode=border); return cv2.resize(big,(OW,OH),interpolation=cv2.INTER_AREA)
sharp=lambda o:o+(o-cv2.GaussianBlur(o,(0,0),1.1))*.35
ROOM=lambda f:(1+.066*np.sin(np.pi/2*min(1.,max(0.,(f-292)/200.))),300.,600.)       # one camera for the room of 06 and 07, so the soft join never doubles
def st(pts,f): return [s for a,s in pts if a<=f][-1]
def write(out,f0,f1,fn):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','6','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for f in range(f0,f1): p.stdin.write(np.clip(fn(f),0,255).round().astype(np.uint8).tobytes())
    p.stdin.close(); assert p.wait()==0; print(out,f1-f0,'frames')
def strip(fn,frames,out,h=640,box=None):
    I=[]
    for f in frames:
        i=np.clip(fn(f),0,255).astype(np.uint8); 
        if box: i=i[box[1]:box[3],box[0]:box[2]]
        i=cv2.resize(i,(int(i.shape[1]*h/i.shape[0]),h),interpolation=cv2.INTER_AREA); cv2.putText(i,f'{f} {f/30:.2f}',(6,22),0,.6,(0,0,0),4); cv2.putText(i,f'{f} {f/30:.2f}',(6,22),0,.6,(255,255,255),1); I.append(i)
    n=max(1,int(1900/I[0].shape[1])); 
    while len(I)%n: I.append(I[0]*0)
    cv2.imwrite(out,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
