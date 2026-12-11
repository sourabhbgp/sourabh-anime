"""A10x: A10's swing and landing (f 0 to 53), 12-frame dissolve f 42 to 53 (centre 26.7), then the whole model walk: its frame 0 = f 42, its frame 145 = f 187."""
import sys, importlib.util; sys.path.insert(0,'anim')
ARGV=sys.argv[1:]
sp=importlib.util.spec_from_file_location('a10','anim/A10/build.py'); a10=importlib.util.module_from_spec(sp); sp.loader.exec_module(a10)
from figlib import *
from air import *
from PIL import ImageDraw, ImageFont, ImageFilter
D='anim/A10x/'; N=188; D0,DL=42,12; k=a10.k; HIT=29; WIND=-1
RAW='/private/tmp/claude-501/s/795538347887/scratchpad/w.raw'
if not os.path.exists(RAW): subprocess.run(['ffmpeg','-y','-v','error','-i','out/clips2/model-A10w.mp4','-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=pc','-f','rawvideo','-pix_fmt','rgb24',RAW],check=True)
MW=np.memmap(RAW,np.uint8,'r').reshape(-1,H,W,3)
p0=cv2.resize(a10.pl.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA); p0=np.clip(p0+.55*(p0-cv2.GaussianBlur(p0,(0,0),1.4)),0,255)
T=np.float32([[.99889,.00185,-1.15],[.00077,1.00275,-1.74]])
pa=cv2.warpAffine(p0,T,(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
# grade: the walk's lane to A10's lane, same scenery pixel by pixel, one fixed curve per channel
m0=np.asarray(MW[0]).astype(np.float32); z=np.zeros((H,W),bool); z[20:1500,0:110]=1; z[20:620,0:420]=1; z[230:480,300:600]=1; z[300:1500,900:1075]=1; z[1400:1500,650:1000]=1; z[1680:1900,40:1000]=1
bl=lambda a: cv2.GaussianBlur(np.clip(a,0,255),(0,0),5); A_,B_=bl(m0)[z],bl(pa)[z]; LUT=[]
for c in range(3):
    xs,ys=[0],[0]
    for v in range(10,250,12):
        q=(A_[:,c]>v-8)&(A_[:,c]<v+8)
        if q.sum()>1500: xs.append(v); ys.append(float(np.median(B_[q,c])))
    xs.append(255); ys.append(255.); ys=list(np.maximum.accumulate(ys)); l=np.interp(np.arange(256),xs,ys); l=nd.gaussian_filter1d(l,9,mode='nearest'); l=np.clip(l,np.arange(256)*.9-4,np.arange(256)*1.0+46); l[:12]=np.minimum(l[:12],np.arange(12)*1.6); LUT.append(np.maximum.accumulate(l)); print('lut',c,l[[20,60,100,140,180,220,250]].round(0))
def grade(i):
    a=MW[min(i,145)]; return np.stack([LUT[c][a[...,c]] for c in range(3)],-1).astype(np.float32)
FX,FY=.49,.31
def P(f): return 1.0+.026*f/(N-1)       # one constant push, both halves
LF=[('f',.15,1160,985,-215,95,58,4,.3),('f',1.75,1160,1130,-185,105,72,5,2.),('f',1.1,150,-70,-18,150,44,4,.7),('f',3.5,1160,1040,-235,90,56,4,1.1)]
lv=Leaves(a10.leaf,LF)
TS,TX,TY=74,486,366
def text_layer():
    fo=ImageFont.truetype('anim/S2-05/baloo2-latin-800.woff2',TS); s='100K. Thank you.'; b=fo.getbbox(s); x=TX-(b[0]+b[2])/2; y=TY-(b[1]+b[3])/2
    sha=Image.new('RGBA',(W,H),(50,28,20,0)); ImageDraw.Draw(sha).text((x,y+2),s,font=fo,fill=(50,28,20,255),stroke_width=3,stroke_fill=(50,28,20,255)); sha=sha.filter(ImageFilter.GaussianBlur(5))
    im=Image.new('RGBA',(W,H),(0,0,0,0)); im.alpha_composite(sha); ImageDraw.Draw(im).text((x,y),s,font=fo,fill=(244,231,200,255)); t=Image.new('L',(W,H)); ImageDraw.Draw(t).text((x,y),s,font=fo,fill=255); return premul(np.asarray(im).astype(np.float32)),np.asarray(t)
TXT,TM=text_layer()
fol=cv2.warpAffine(cv2.resize(a10.fol.astype(np.float32),(W,H)),T,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP); sway=Sway(pa,fol,7,2.3)
def push(img,f):
    q=P(f); M=np.float32([[q,0,W*FX*(1-q)],[0,q,H*FY*(1-q)]]); return np.clip(cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,255)
A3,rot,put=a10.A3,a10.rot,a10.put
def air_back(bg,t,kc=1.): a10.rays.draw(bg,t); a10.back.draw(bg,t); a10.cur.draw(bg,t,kc)
OFFY,OFFX=-24.,0.
def swing(f):
    """A10's man, no lane growth: same push as the walk"""
    t=f/30; bg=push(sway.at(t,WIND),f); air_back(bg,t)
    s=W/KW*1.045; ax,ay=.47*KW,.30*KH; ph=np.pi*f/a10.ST; bob=-9*(.5-.5*np.cos(2*ph)); swx=5*np.sin(ph); gk=f-HIT
    if gk>=0: bob+=13*np.exp(-gk/5)*np.cos(gk/3.2)*min(1,(gk+1)/2)
    q=P(f); Q=A3([[q,0,W*FX*(1-q)],[0,q,H*FY*(1-q)]])
    C=Q@A3([[s,0,W*.47-ax*s+swx+OFFX],[0,s,H*.30-ay*s+bob+OFFY]])@rot(.35*np.sin(ph),462*k,1500*k)
    L=a10.body(f); dy=(15*k*np.sin(ph))*a10.side*a10.down; L=cv2.remap(L,a10.xx,(a10.yy+dy).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    bg=put(bg,np.clip(L,0,255),C)
    return put(bg,a10.LB,C@rot(1.7*np.sin(ph-.9)+(1.2*np.exp(-gk/14)*np.sin(gk/5) if gk>0 else 0),122*k,1470*k))
def walk(f):
    t=f/30; bg=push(grade(f-D0),f); air_back(bg,t,.55); return bg
def frame(f):
    t=f/30
    if f<D0: o=swing(f)
    elif f>=D0+DL: o=walk(f)
    else: u=float(ease((f-D0+1)/(DL+1))); o=swing(f)*(1-u)+walk(f)*u
    a10.midS.draw(o,t); lv.draw(o,t,'f'); a10.bok.draw(o,t)
    a=float(ease((f-71)/12))
    if a>0: o=over(o,TXT*a)
    return o
if __name__=='__main__':
    bad=np.load('/private/tmp/claude-501/s/795538347887/scratchpad/bad.npy'); print('text on leaf/wire pixels:',int((bad[nd.maximum_filter(TM,7)>60]).sum()),'text box',[int(v) for v in (np.where(TM.max(0)>0)[0][[0,-1]].tolist()+np.where(TM.max(1)>0)[0][[0,-1]].tolist())])
    if ARGV: strip([frame(int(x)) for x in ARGV[0].split(',')],D+'test.png',cols=5,w=520)
    else: encode(N,frame,'out/clips2/A10x-close.mp4',3)
