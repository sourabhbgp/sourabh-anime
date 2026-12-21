import sys; sys.path[:0]=['../work-s2r3b','../work-s2v5']; from lib import *
K=load('2-K-t2.png'); R={}
for n,b in {'N':[[0,0,.52,.76]],'P2':[[0,0,.52,.76]],'P4':[[0,0,.62,.76]],'A':[[0,0,1,.76],[.2,.7,.6,.9]]}.items():
    E=load(f'2-{n}-t1.png'); A,w=align(K,E,b); save(A,f'al/{n}.png'); d=np.abs(A-K).max(2)
    big=cv2.morphologyEx((d>40).astype(np.uint8),cv2.MORPH_OPEN,np.ones((4,4),np.uint8))
    save(np.repeat(big[...,None]*255.,3,2),f'al/{n}-diff.png'); print(n,E.shape,np.round(w,4).tolist(),'boy face diff',round(float(d[540:700,560:740].mean()),2),'desk',round(float(d[1500:].mean()),2),'wall colour',A[200:300,700:800].mean((0,1)).round(1),K[200:300,700:800].mean((0,1)).round(1))
