"""07: the new film against the old one before compression; run from the project root"""
import sys; sys.argv=['x','none']; sys.path.insert(0,'video/s1r6/workB'); import shot07 as s, numpy as np, cv2
keep=s.o.SOFT0; tot=np.zeros((1920,1080)); rest=0
for f in (760,765,772,778,783,790,800,815,830,838,841,844,848,853,858,880,899):
    n=s.fn7(f).astype(float); s.o.L['soft']=keep; m=s.o.fn(f).astype(float); d=np.abs(n-m).max(2); tot=np.maximum(tot,d); rest=max(rest,d.mean() if f<769-0 or f>=849 else 0)
ys,xs=np.where(tot>.6); print('changed area x %d-%d y %d-%d of 1080x1920'%(xs.min(),xs.max(),ys.min(),ys.max())); print('boy (x>720,y>1050 and y>1300 everywhere): biggest change',tot[1050:,720:].max(),tot[1300:].max()); print('hand up frames, mean change %.4f'%rest); cv2.imwrite(sys.path[0]+'/in/d07.png',(tot*8).clip(0,255).astype(np.uint8))
