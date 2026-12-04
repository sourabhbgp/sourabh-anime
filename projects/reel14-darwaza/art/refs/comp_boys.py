import cv2,numpy as np,sys,subprocess
base,ed,out=sys.argv[1:4]
subprocess.run([sys.executable,'comp_onto.py',base,ed,out,'sil','0','700','941','1600'],check=True,capture_output=True)
B=cv2.imread(base).astype(np.float32); w=cv2.imread(out.replace('.png','-warp.png')).astype(np.float32); a=cv2.imread(out.replace('.png','-alpha.png'),0).astype(np.float32)/255
lock=np.zeros(a.shape,np.uint8)
cv2.fillPoly(lock,[np.array([(110,360),(470,360),(470,560),(345,620),(330,790),(295,790),(295,985),(280,1000),(278,1042),(130,1042),(110,790)],np.int32)],255)
lock=cv2.GaussianBlur(lock.astype(np.float32)/255,(0,0),3)
a=a*(1-lock)
o=(w*a[...,None]+B*(1-a[...,None])).round().astype(np.uint8); cv2.imwrite(out,o); cv2.imwrite(out.replace('.png','-alpha.png'),(a*255).astype(np.uint8))
d=np.abs(o.astype(int)-B.astype(int)).max(axis=2)
print(out,'ringer lock max diff',int(d[lock>0.999].max()),'outside matte',int(d[a==0].max()))
