"""Colour chain fit: raw builder RGB (as make_s78n2 renders) -> FINAL5 as decoded by ffmpeg default rgb24.
FINAL5's tail went through several encode/decode steps with mixed matrices; on blurred frames a global 3x4 affine fits it to ~0.8 level.
Pairs: build/s78n2/f1150-1188 (raw PNGs) and render/s78n-F.mp4 1290-1370 decoded as bt709 (house shot, sky colours)."""
import subprocess, numpy as np, cv2, json, os
W,H=1080,1920; OFF=3569
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../..')
def dec(path, a, b, vf=''):
    p=subprocess.run(['ffmpeg','-v','error','-i',path,'-vf','select=between(n\\,%d\\,%d)'%(a,b)+vf,'-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
    return np.frombuffer(p.stdout,np.uint8).reshape(-1,H,W,3).astype(np.float32)
xs=[];ys=[]
def add(A,B):
    for a,b in zip(A,B):
        a=cv2.GaussianBlur(a,(0,0),3)[::6,::6]; b=cv2.GaussianBlur(b,(0,0),3)[::6,::6]; xs.append(a.reshape(-1,3)); ys.append(b.reshape(-1,3))
fr=range(1150,1189,2)
add([cv2.imread('build/s78n2/f%04d.png'%f)[...,::-1].astype(np.float32) for f in fr], dec('render/film-FINAL5.mp4',1150+OFF,1188+OFF)[::2])
add(dec('render/s78n-F.mp4',1290,1370,',scale=in_color_matrix=bt709:in_range=tv:out_range=full')[::4], dec('render/film-FINAL5.mp4',1290+OFF,1370+OFF)[::4])
x=np.concatenate(xs); y=np.concatenate(ys); X=np.hstack([x,np.ones((len(x),1))])
M=np.linalg.lstsq(X,y,rcond=None)[0]; r=np.abs(X@M-y)
print('n',len(x),'resid mean',r.mean(0).round(2),'p99',np.percentile(r,99,axis=0).round(2)); print(np.round(M,4))
json.dump(dict(M_rgb=M.tolist(), note='out_rgb = [r,g,b,1] @ M ; raw render RGB -> FINAL5 default-decoded RGB'), open('build/fix-ending/colfit.json','w'), indent=1)
