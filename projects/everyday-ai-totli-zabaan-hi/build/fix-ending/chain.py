import subprocess, numpy as np, cv2, os
W,H=1080,1920; OFF=3569; f=1170
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../..')
def ff(inp_args, vf):
    p=subprocess.run(['ffmpeg','-v','error']+inp_args+['-vf',vf,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True); return np.frombuffer(p.stdout,np.uint8).reshape(H,W,3).astype(float)
T=ff(['-i','render/film-FINAL5.mp4'],'select=eq(n\\,%d)'%(f+OFF))
png=['-i','build/s78n2/f%04d.png'%f]
C={'none':'format=rgb24',
 'A 709->601':'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,scale=in_color_matrix=bt601:in_range=tv:out_range=full,format=rgb24',
 'B 709->709':'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,scale=in_color_matrix=bt709:in_range=tv:out_range=full,format=rgb24',
 'C 601->601':'scale=out_color_matrix=bt601:out_range=tv,format=yuv420p,scale=in_color_matrix=bt601:in_range=tv:out_range=full,format=rgb24',
}
for k,v in C.items():
    X=ff(png,v); print(k, np.abs(X-T).mean((0,1)).round(2))
print('--- blurred fits')
Tb=cv2.GaussianBlur(T,(0,0),3); 
for k in ('none','A 709->601'):
    X=cv2.GaussianBlur(ff(png,C[k]),(0,0),3)
    x=X[::3,::3].reshape(-1,3); y=Tb[::3,::3].reshape(-1,3); Xa=np.hstack([x,np.ones((len(x),1))])
    M=np.linalg.lstsq(Xa,y,rcond=None)[0]; print(k,'affine', np.abs(Xa@M-y).mean(0).round(2))
    # 3D LUT 16 bins
    idx=np.clip((x//16).astype(int),0,15); key=idx[:,0]*256+idx[:,1]*16+idx[:,2]
    s=np.zeros((4096,3)); n=np.zeros(4096); np.add.at(s,key,y-x); np.add.at(n,key,1)
    pred=x+s[key]/n[key][:,None]; print(k,'lut16', np.abs(pred-y).mean(0).round(2))
