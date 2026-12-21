"""Scene 4 and 5 heads: bring the skin half way back toward scene 3's (a LITTLE paler, not another complexion). Colour only, no line moves."""
import sys,numpy as np; from PIL import Image
k=0.45
s3=np.asarray(Image.open('headS3-t1.png').convert('RGB')).astype(float)
def med(a): return np.median(a[770:830,600:700].reshape(-1,3),0)
for src,out in [a.split(':') for a in sys.argv[1:]]:
    a=np.asarray(Image.open(src).convert('RGB')).astype(float); m=med(a); print(src,'skin',m,'S3',med(s3))
    r=(med(s3)-m)/m*k
    hue=(a[...,0]-a[...,2]); w=np.clip((hue-28)/20,0,1)*np.clip((a[...,0]-90)/40,0,1)
    w*=np.clip((a[...,2]-70)/25,0,1)            # collar yellow and gold iris (low blue) stay
    b=a*(1+w[...,None]*r); Image.fromarray(b.clip(0,255).round().astype('uint8')).save(out)
