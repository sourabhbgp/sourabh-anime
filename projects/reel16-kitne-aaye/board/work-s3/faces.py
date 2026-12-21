"""feature patches: a cell of a face sheet is placed by its locked part (glasses, nose, hair), only the feature ellipses are used. Then every still, then the wide canvas."""
import s32; from s32 import *
def patch(sheet,i,crop,base,anc,feats,far=20,ext=0,name=None):
    S=load(sheet); s=S.shape[0]//2; k=(crop[2]-crop[0])/s; y0,x0=(i//3)*s,(i%3)*s; c=S[y0:y0+s+ext,x0:x0+s]
    c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); a=[round(v*k) for v in anc]
    g=lambda z:cv2.cvtColor(np.clip(z,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY)
    X,Y=crop[0]+a[0],crop[1]+a[1]; sx,sy=max(X-far,0),max(Y-far,0); r=cv2.matchTemplate(g(base[sy:Y+a[3]-a[1]+far,sx:X+a[2]-a[0]+far]),g(c[a[1]:a[3],a[0]:a[2]]),cv2.TM_CCOEFF_NORMED); _,v,_,l=cv2.minMaxLoc(r); ox,oy=sx+l[0]-a[0],sy+l[1]-a[1]
    B=base[Y-a[1]:,:][:1]; b=base[oy+a[1]:oy+a[3],ox+a[0]:ox+a[2]]; e=c[a[1]:a[3],a[0]:a[2]]; sk=(b[...,0]>235)&(b[...,2]<150)&(e[...,0]>235)&(e[...,2]<150)
    c=np.clip(c*(np.median(b[sk],0)/np.median(e[sk],0) if sk.sum()>50 else 1),0,255)
    m=np.zeros(c.shape[:2],np.float32)
    for f in feats:
        q=[v_*k for v_ in f]; cv2.ellipse(m,(round((q[0]+q[2])/2),round((q[1]+q[3])/2)),(round((q[2]-q[0])/2),round((q[3]-q[1])/2)),0,0,360,1,-1)
    m=cv2.GaussianBlur(m,(0,0),1.6); h=min(c.shape[0],H-oy); E=base.copy(); M=np.zeros((H,W),np.float32); lx=max(0,-ox); E[oy:oy+h,ox+lx:ox+c.shape[1]]=c[:h,lx:]; M[oy:oy+h,ox+lx:ox+c.shape[1]]=m[:h,lx:]
    if name and 'yawn2' not in name and 'read' not in name and 'eyes' not in name and 'blink' not in name:      # mouths stay inside the jaw line of the base
        yy,xx=np.where(M>.5); bx=(xx.min(),yy.min(),xx.max(),yy.max()); sk=((base[...,0]>205)&(base[...,2]<165)&(base[...,0]-base[...,2]>70)).astype(np.uint8); sk=cv2.erode(sk,np.ones((3,3),np.uint8))
        n_,lab,stt,_=cv2.connectedComponentsWithStats(sk,connectivity=4); best=max(range(1,n_),key=lambda q:((lab==q)&(M>.5)).sum()) if n_<60 else max(np.unique(lab[M>.5]),key=lambda q:0 if q==0 else ((lab==q)&(M>.5)).sum())
        h_=cv2.convexHull(np.argwhere(lab==best)[:,::-1].astype(np.int32)); hm=np.zeros((H,W),np.uint8); cv2.fillPoly(hm,[h_],1); hm=cv2.erode(hm,np.ones((5,5),np.uint8)); M=M*feather(hm,2)
    print(name,'match',round(v,3),'at',ox-crop[0],oy-crop[1]); 
    if name: rgba(E,M,f'layers/2-{name}.png')
    return lambda im:paste(im,E,M)
st={n:load(f'st/{n}.png') for n in 'cover cover-papa turn turn-papa reach bend lift shawl half shut leave'.split()}
P='2-papafaces-t1.png'; Q='2-pf2-t1.png'; GL=(225,340,440,440); SH=(130,240,560,670); LC=(90,120,500,530)
YE=[(228,338,484,432)]; T=(258,426,420,511)
py1=patch(P,0,KC,st['reach'],(150,150,440,350),YE+[(262,428,420,508)],name='papa-yawn1'); py2=patch(P,1,KC,st['reach'],(150,150,300,270),[(215,275,484,432),(262,428,420,511)],name='papa-yawn2')
bs=patch(P,2,P2C,st['bend'],(220,370,440,450),[(236,440,405,511)],name='papa-bend-smile')
ls=patch(Q,4,LC,st['lift'],(215,350,420,435),[(235,428,410,508)],name='papa-lift-smile')
V='2-pf3-t1.png'; L3=(90,150,520,580); AN=(215,300,425,395); MM=[(222,390,416,480)]
lt=patch(V,4,L3,st['lift'],(200,305,420,385),[(222,384,404,461)],name='papa-lift-talk')
ss=patch(Q,5,KC,st['shawl'],(230,350,440,430),[(238,428,420,508)],name='papa-shawl-smile')
stk=patch(P,3,KC,st['shawl'],(225,335,440,425),[T],name='papa-shawl-talk'); sa=patch(P,4,KC,st['shawl'],(225,335,440,425),[T],name='papa-shawl-aa'); so=patch(P,5,KC,st['shawl'],(225,335,440,425),[T],name='papa-shawl-oo')
hs,ht,ha,ho=[patch(V,i,SH,st['shut'],AN,MM,name='papa-shut-'+n) for i,n in enumerate(['smile','talk','aa','oo'])]
B='2-boyfaces-t1.png'; EYB=(90,195,310,300); HR=(60,40,330,190); MB=[(92,325,176,386)]; EB=[(92,224,164,290),(196,228,292,320)]
b0,b1,b2,b3=[patch(B,i,BC,K,EYB,MB,name='boy-'+n) for i,n in enumerate(['closed','small','aa','oo'])]; bd=patch(B,4,BC,K,HR,EB,name='boy-eyesdown'); bb=patch(B,5,BC,K,HR,EB,name='boy-blink')
AC=(370,350,830,810); NM=(225,410,330,495); EA=[(170,362,258,412),(296,362,376,412)]
ac,ah,ab=[patch('2-af-t1.png',i,AC,st['cover'],NM,EA,name='boy-read-'+n) for i,n in enumerate(['corner','corner-half','blink'])]
f=lambda im,*p:__import__('functools').reduce(lambda a,q:q(a),p,im)
S=st; turnclosed=S['turn-papa']
F_=dict(a_read=S['cover'],b_corner=ac(S['cover']),c_papa=S['cover-papa'],d_yawn1=py1(S['cover-papa']),e_yawn2=py2(S['cover-papa']),f_turn=py1(S['turn-papa']),g_up=b0(S['reach']),h_papa_small=b1(S['reach']),i_papa_aa=b2(S['reach']),
 j_bend=b0(S['bend']),k_agar=b2(S['bend']),k2_oo=b3(S['bend']),k3_small=b1(S['bend']),l_smile=f(S['bend'],b0,bs),m_lift=f(S['lift'],b0,lt),m3_lift=f(S['lift'],b0,ls),
 n_shawl=f(S['shawl'],b0,stk),n2_aa=f(S['shawl'],b0,sa),n3_oo=f(S['shawl'],b0,so),n4_smile=f(S['shawl'],b0,ss),o_half=f(S['half'],b0,bd),p_shut=f(S['shut'],b0,bd,hs),q_up=f(S['shut'],b0,hs),r_talk=f(S['shut'],b0,ht),r3_oo=f(S['shut'],b0,ho),s_lips=f(S['shut'],b1,hs),t_away=b1(S['leave']))
if __name__=='__main__':
    os.makedirs('n',exist_ok=True); [os.remove('n/'+x) for x in os.listdir('n')]
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(6) as ex: list(ex.map(lambda t:save(t[1],f'n/{t[0]}.png'),F_.items()))
