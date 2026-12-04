import cv2,numpy as np,sys,subprocess
base,ed,out=sys.argv[1:4]
subprocess.run([sys.executable,'comp_onto.py',base,ed,out,'sil','0','700','941','1600'],check=True,capture_output=True)
B=cv2.imread(base).astype(np.float32); w=cv2.imread(out.replace('.png','-warp.png')).astype(np.float32); a=cv2.imread(out.replace('.png','-alpha.png'),0).astype(np.float32)/255
lockb=np.load('ringer_lock.npy'); lock=cv2.GaussianBlur(lockb.astype(np.float32),(0,0),0.7); lock[lockb>0]=1
a=a*(1-lock)
o=(w*a[...,None]+B*(1-a[...,None])).round().astype(np.uint8); cv2.imwrite(out,o); cv2.imwrite(out.replace('.png','-alpha.png'),(a*255).astype(np.uint8))
d=np.abs(o.astype(int)-B.astype(int)).max(axis=2)
print(out,'ringer lock max diff',int(d[lockb>0].max()),'outside matte',int(d[a==0].max()))
