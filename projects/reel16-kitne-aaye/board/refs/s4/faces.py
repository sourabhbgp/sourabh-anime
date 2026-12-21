# the five expressions: only brows, eyes and mouth are pasted onto the approved scene 4 head (S3-lead-states column 2), so head, hair and skin stay as approved
import os,cv2,numpy as np
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board/refs/s4')
src=cv2.imread('src-lead-head4.png').astype(np.float32); H,W=src.shape[:2]
hair=(src.max(2)<75)
def poly(p,f): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array(p)],255); return cv2.GaussianBlur(m,(0,0),f).astype(np.float32)/255
M=np.maximum(poly([(520,585),(700,585),(700,765),(535,765)],3),np.maximum(poly([(775,565),(905,575),(900,765),(770,765)],3),poly([(680,825),(815,825),(800,925),(690,925)],4)))
def skin(a): return a[790:830,560:680].reshape(-1,3).mean(0)
def run(i,f):
    a=cv2.imread(f).astype(np.float32); a=cv2.resize(a,(W,H)); g=cv2.phaseCorrelate(src[60:560,180:1040].mean(2),a[60:560,180:1040].mean(2))[0]
    a=cv2.warpAffine(a,np.float32([[1,0,-g[0]],[0,1,-g[1]]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    gain=skin(src)/skin(a); w=np.clip((a[...,2]-a[...,0]-20)/40,0,1)[...,None]; b=a*(1-w)+a*gain*w
    o=src*(1-M[...,None])+b*M[...,None]; cv2.imwrite(f'S4-lead-face{i}.png',np.clip(o,0,255).astype(np.uint8)); print(i,'shift',np.round(g,2),'gain',np.round(gain,3))
if __name__=='__main__':
    import sys
    for x in sys.argv[1:]: i,f=x.split('='); run(i,f)
