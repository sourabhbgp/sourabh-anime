import sys,cv2,numpy as np
sys.path.insert(0,'../s1-light'); import reg
exec(open('prep_s4.py').read().split('rep = {}')[0].replace('os.path.dirname(os.path.abspath(__file__))',"'/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi/build/s4-light'"))
exec(open('prep_s4.py').read().split('rep = {}')[1].split('# ------------------------------------------------------------------ N-MASTER')[0])
sa=load('SWL-A'); bgS = 255 - rect_mask([(0, 520, 900, 1360)])
SC = grid_cells("SWL-IB.png", [(3, 452), (455, 905)], [(3, 834), (838, 1669)])
loc = rect_mask([(560,600,941,900),(600,1080,941,1300)])
out=[]
for i in range(4):
    c=cv2.resize(SC[i],(W,HH),interpolation=cv2.INTER_LANCZOS4)
    w,r=to_base(c,sa,bgS)
    M=np.float32(r['M']); M2=reg.ecc_refine(c,sa,M,loc,affine=True); w2=reg.warp(c,M2,(W,HH))
    d1=reg.bg_diff(w,sa,loc); d2=reg.bg_diff(w2,sa,loc); print(i+1,round(d1,2),round(d2,2),np.round(M2,3).tolist())
    out.append(cv2.addWeighted(w2,0.5,sa,0.5,0)[600:1300,200:941])
cv2.imwrite('tmp/swlov.jpg',cv2.resize(np.hstack(out),None,fx=0.45,fy=0.45))
