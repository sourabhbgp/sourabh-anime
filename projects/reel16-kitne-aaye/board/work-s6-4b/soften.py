"""soften.py: the extra folds of steps 5 and 6 come down to D's level (orchestrator 20:3x): crow's feet, chin dimples, second cheek line out; D's own soft cheek line in its place. Nothing else changes. c/r5,r6 -> c/s5,s6 (1254 px)"""
import cv2,numpy as np
d=cv2.imread('c/rD.png').astype(np.float32); S=d.shape[:2]
CROW=[(480,469),(529,469),(532,490),(536,512),(532,540),(480,540)]
P={'5':[CROW,[(560,568),(582,568),(573,600),(564,640),(562,680),(567,716),(545,716),(536,680),(536,620)],[(557,698),(568,698),(583,724),(574,728)],[(618,694),(722,694),(716,722),(706,738),(690,745),(640,745),(612,730)],[(660,694),(702,694),(702,704),(660,704)]],
   '6':[CROW,[(506,546),(524,546),(546,588),(554,630),(568,678),(550,678),(534,620),(506,570)],[(645,669),(726,669),(726,718),(700,724),(645,714)],[(670,720),(698,720),(698,735),(670,735)]]}
def mask(polys): m=np.zeros(S,np.uint8); [cv2.fillPoly(m,[np.int32(p)],1) for p in polys]; return m
for k,polys in P.items():
    a=cv2.imread(f'c/r{k}.png'); f=a.astype(np.float32); m=mask(polys); ink=cv2.dilate(cv2.morphologyEx((f.max(2)<95).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3))),np.ones((5,5)))
    skin=np.median(f[560:660,480:520].reshape(-1,3),0); dark=((np.abs(cv2.GaussianBlur(f,(0,0),.8)-skin).max(2)>5)).astype(np.uint8); h=cv2.dilate(dark*m,np.ones((5,5)))*(1-ink)*cv2.dilate(m,np.ones((3,3)))
    ok=((np.abs(f-skin).max(2)<9)).astype(np.float32); g=lambda v:cv2.GaussianBlur(v,(0,0),9); o=g(f*ok[...,None])/np.maximum(g(ok),1e-3)[...,None]+(f-cv2.GaussianBlur(f,(0,0),2))[560:660,480:520].std()*np.random.default_rng(1).normal(0,.6,S+(1,)).astype(np.float32); w=np.clip(cv2.GaussianBlur(h.astype(np.float32),(0,0),.8)*1.3,0,1)[...,None]*(1-ink[...,None]); o=f*(1-w)+o*w
    z=cv2.GaussianBlur(mask([[(508,556),(534,556),(534,676),(508,676)]]).astype(np.float32),(0,0),3)[...,None]; q=np.clip(d/np.median(d[560:660,480:512].reshape(-1,3),0),0,1); q=np.where(q>.985,1,q); o=o*(1-z)+o*q*z
    cv2.imwrite(f'c/s{k}.png',o.clip(0,255).round().astype(np.uint8)); print(k,int(h.sum()),'px')
cv2.imwrite('c/look-soft.png',np.hstack([cv2.resize(cv2.imread(f'c/{n}.png')[230:830,440:850],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC) for n in('s5','s6','rD')]))
