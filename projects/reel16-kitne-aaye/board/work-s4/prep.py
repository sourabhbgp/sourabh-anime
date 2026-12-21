# masters -> bases at the plan's framing: crop, Real-ESRGAN, wool grade to S2-knitting-r3b, paste-up leftovers out
import sys,os,subprocess,cv2,numpy as np
sys.path.insert(0,'refs/s4'); sys.argv=['x']
import importlib.util
E=os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan'); MO=os.path.expanduser('~/tools/realesrgan/models')
import wool
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board')
def grade(a,keep=()):
    f=a.astype(np.float32); w=wool.weight(f)
    for x0,y0,x1,y1 in keep: w[y0:y1,x0:x1]=0
    m,mm,k=wool.stats(f,w); o=np.clip(f*(1-w[...,None])+f*(wool.TM/mm)*w[...,None],0,255); print('   wool mean',mm[::-1].round(),'->',wool.stats(o,w)[1][::-1].round(),k); return o.astype(np.uint8)
def esr(a,w,h):
    cv2.imwrite('work-s4/_in.png',a); subprocess.run([E,'-i','work-s4/_in.png','-o','work-s4/_out.png','-m',MO,'-n','realesr-animevideov3','-s','4'],check=True,capture_output=True); o=cv2.imread('work-s4/_out.png'); return cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA)
def crop(a,x0,y0,w): h=round(w*1672/941); assert x0>=0 and y0>=0 and x0+w<=a.shape[1] and y0+h<=a.shape[0],(h,); return a[y0:y0+h,x0:x0+w]
if __name__=='__main__':
    m1=cv2.imread('work-s4/m1-t1.png'); r=m1[1450:1610,750:941].astype(int); g=((r.max(2)-r.min(2)<22)&(r.min(2)>170)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(g); print('m1 light patches',[tuple(s) for s in st[1:] if s[4]>80])
    k=np.isin(l,[i for i in range(1,n) if st[i,4]>200]).astype(np.uint8); k=cv2.dilate(k,np.ones((5,5),np.uint8)).astype(np.float32); k=cv2.GaussianBlur(k,(3,3),0)[...,None]
    # only the light patch and its edge blend, ink kept
    ink=(r.max(2)<70); k[ink]=0; m1[1450:1610,750:941]=(r*(1-k)+np.array([16,118,160])*k).astype(np.uint8)
    cv2.imwrite('work-s4/B1.png',grade(m1)); cv2.imwrite('work-s4/B3.png',grade(cv2.imread('work-s4/m3-t1.png')))
    if '--b1' in os.environ.get('A',''): cv2.imwrite('/private/tmp/claude-501/s/297108560245/scratchpad/b1c.png',cv2.resize(cv2.imread('work-s4/B1.png')[1420:1672,700:941],None,fx=3,fy=3)); sys.exit()
    m2=cv2.imread('work-s4/m2-t1.png'); cv2.imwrite('work-s4/B2.png',grade(esr(crop(m2,139,28,697),941,1672),keep=[(400,350,860,760)]))
    m5=cv2.imread('work-s4/m5-t1.png'); cv2.imwrite('work-s4/B5.png',grade(esr(crop(m5,110,190,753),941,1672),keep=[(450,280,800,640)]))
    v2=cv2.imread('work-s4/v2.png'); cv2.imwrite('work-s4/v2c.png',esr(crop(v2,150,45,607),941,1672)); cv2.imwrite('work-s4/v2b.png',esr(crop(v2,139,28,697),941,1672))
    v3=cv2.imread('work-s4/v3.png'); cv2.imwrite('work-s4/v3b.png',esr(crop(v3,110,190,753),941,1672))
    cv2.imwrite('/private/tmp/claude-501/s/297108560245/scratchpad/b.png',cv2.hconcat([cv2.resize(cv2.imread(f'work-s4/{n}.png'),(470,836),interpolation=cv2.INTER_AREA) for n in ('B1','B2','B5','v2c')]))
    cv2.imwrite('/private/tmp/claude-501/s/297108560245/scratchpad/b1c.png',cv2.resize(cv2.imread('work-s4/B1.png')[1220:1672,480:941],None,fx=2,fy=2))
