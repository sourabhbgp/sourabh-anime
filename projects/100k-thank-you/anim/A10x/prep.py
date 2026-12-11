"""model frames -> raw uint8 file; lane registration, grade curve, clear-sky search for the text."""
import sys; sys.path.insert(0,'anim')
from figlib import *
S='/private/tmp/claude-501/s/795538347887/scratchpad/'
subprocess.run(['ffmpeg','-y','-v','error','-i','out/clips2/model-A10w.mp4','-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=pc','-f','rawvideo','-pix_fmt','rgb24',S+'w.raw'],check=True)
M=np.memmap(S+'w.raw',np.uint8,'r').reshape(-1,H,W,3); print(M.shape)
m0=np.asarray(M[0]).astype(np.float32)
key=fitkey(load(up('anim/A10/key.png'))); gr=fitkey(load(up('anim/A10/raw/green.png'))); Ag=matte2(affine_to(key,gr,None))[...,3]
pl=fitkey(load(up('anim/A10/raw/plate.png'))); pl=affine_to(key,pl,(~nd.binary_dilation(Ag>40,iterations=10)).astype(np.float32))
p0=cv2.resize(pl,(W,H),interpolation=cv2.INTER_AREA)
# only far scenery away from him: left third and the sky
msk=np.zeros((H,W),np.float32); msk[60:1000,0:330]=1; msk[60:640,0:400]=1
g=lambda i: cv2.GaussianBlur(cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY),(0,0),3).astype(np.float32)
T=np.eye(2,3,dtype=np.float32)
cc,T=cv2.findTransformECC(g(m0),g(p0),T,cv2.MOTION_AFFINE,(3,300,1e-6),(msk*255).astype(np.uint8),5); print('plate->model map (model xy -> plate xy)',cc,T)
# grade: quantile match of the same scenery (left part, sky, road corner)
pa=cv2.warpAffine(p0,T,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
for n,(x0,y0,x1,y1) in {'skytop':(60,20,420,180),'skymid':(300,250,700,400),'skylow':(330,500,420,620),'trees':(0,560,130,760),'grass':(0,920,90,1150),'road':(640,1300,900,1500),'house':(850,800,950,1000)}.items(): print(n,'plate',pa[y0:y1,x0:x1].mean((0,1)).round(0),'model',m0[y0:y1,x0:x1].mean((0,1)).round(0))
lap=lambda a: cv2.Laplacian(cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY),cv2.CV_32F)
print('sharp: plate house',lap(pa)[700:1000,700:1000].std(),'model',[round(float(lap(M[i])[700:1000,700:1000].std()),1) for i in (0,40,90,145)])
# clear sky over model frames 29..145 : where is anything that is not smooth sky?
bad=np.zeros((H,W),np.float32)
for i in range(25,146,4):
    a=np.asarray(M[i]).astype(np.float32); gx=cv2.morphologyEx(cv2.cvtColor(M[i],cv2.COLOR_RGB2GRAY),cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)); b=(gx>24).astype(np.float32); bad=np.maximum(bad,b)
np.save(S+'bad.npy',bad); v=m0*.6; v[bad>0]=[255,0,0]; Image.fromarray(v.astype(np.uint8)[:800]).save(S+'bad.png')
cb=np.cumsum(np.cumsum(nd.maximum_filter(bad,9),0),1)
for hw,hh in ((310,44),(280,40),(255,37)):
    r=[]
    for cy in range(230,480,6):
        for cx in range(hw+65,940-hw,6):
            y0,y1,x0,x1=cy-hh,cy+hh,cx-hw,cx+hw; t=cb[y1,x1]-cb[y0,x1]-cb[y1,x0]+cb[y0,x0]; r.append((t,abs(cx-497)+abs(cy-326),cx,cy))
    print(hw,sorted(r)[:4])
