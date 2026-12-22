"""mouths for 'Haan... theek hai.', Mummy asking (6a to 6d), the cover smile (4k) and the sitting up with her listening (4l)"""
from b3 import *
if __name__=='__main__':
    O=allf(); O['3s']=mouth(O['3p'],R('A-t2-3')); O['3t']=mouth(O['3p'],R('D-t2-4'))
    for k,o in O.items(): f=BASE.copy(); f[140:780,130:770]=o; save(f,f'work-s4k/out/S4-{k}.png')
    # Mummy, the close
    M=load('work-s4k/6a-t1.png'); mb=M[440:1040,250:850].copy(); a=load('work-s4k/C-t1.png'); w=a.min(2)>232; C=[]
    for y0,y1 in ((0,627),(627,1254)):
        for x0,x1 in ((0,627),(627,1254)):
            q=w[y0:y1,x0:x1]; r=np.where(q.mean(1)<.8)[0]; c=np.where(q.mean(0)<.8)[0]; e=cv2.resize(a[y0+r[0]:y0+r[-1]+1,x0+c[0]:x0+c[-1]+1],(600,600),interpolation=cv2.INTER_CUBIC)
            C.append(fit(mb,e,(30,60,560,540),[(230,370,370,460),(50,120,400,175)],'C'))
    for i,c in enumerate(C): save(c,f'work-s4k/reg/C-{i+1}.png')
    def pb(o,e,P,f=2.5):
        m=np.zeros((600,600),np.float32); [cv2.fillPoly(m,[np.array(p,np.int32)],1) for p in P]; m=cv2.GaussianBlur(m,(0,0),f); rim=(m>.05)&(m<.6)&(np.abs(o-e).max(2)<30); g=(o[rim].mean(0)+1)/(e[rim].mean(0)+1); return o*(1-m[...,None])+np.clip(e*g,0,255)*m[...,None]
    BRW=[[(52,205),(52,185),(95,155),(150,150),(152,180),(75,205)],[(208,165),(208,130),(300,120),(385,140),(392,170),(300,160)]]; MTH=[[(225,372),(300,360),(372,372),(372,440),(310,478),(240,465)]]
    A=pb(mb,C[0],BRW); G={'6a':A,'6b':pb(A,C[1],MTH),'6c':pb(A,C[2],MTH),'6d':pb(A,C[3],MTH)}
    for k,o in G.items(): f=M.copy(); f[440:1040,250:850]=o; save(f,f'work-s4k/out/S4-{k}.png')
    # the pair
    F4=load('work-s4/out/film/S4-4f.png'); hole=[(480,360,941,860)]
    e=lowmatch(F4,reg(F4,load('work-s4k/4k-t2.png'),hole),hole); mm=np.zeros(F4.shape[:2],np.float32); cv2.fillPoly(mm,[np.array([(585,590),(640,585),(760,590),(800,640),(790,700),(740,755),(690,772),(640,740),(600,690)],np.int32)],1); mm=cv2.GaussianBlur(mm,(0,0),3); H4=paste(F4,e,mm)
    h2=[(140,560,350,790)]; s=reg(F4,load('work-s4k/4k-t1.png'),[(100,350,941,860)]); sm=np.zeros(F4.shape[:2],np.float32); cv2.fillPoly(sm,[np.array([(212,695),(265,700),(318,695),(320,735),(268,756),(212,738)],np.int32)],1); sm=cv2.GaussianBlur(sm,(0,0),3); K4=paste(H4,gain(H4,s,sm),sm); save(K4,'work-s4k/out/S4-4k.png')
    a4=load('work-s4/out/film/S4-4a.png'); x=np.zeros(F4.shape[:2],np.float32); x[:,:]=0; x[330:860,500:]=1; x=cv2.GaussianBlur(x,(0,0),2.5); L4=paste(a4,H4,x); save(L4,'work-s4k/out/S4-4l.png')
    u=lambda o:np.clip(o,0,255).astype(np.uint8)[...,::-1]
    cv2.imwrite(S1+'m1.png',cv2.hconcat([u(G[k]) for k in G])); cv2.imwrite(S1+'m2.png',cv2.hconcat([u(v[400:900,60:941]) for v in (F4,K4,L4)]))
    L=[cv2.resize(u(O[k])[180:540,130:510],(760,720),interpolation=cv2.INTER_CUBIC) for k in ('3m','3s','3t')]; cv2.imwrite(S1+'m3.png',cv2.hconcat(L))
