"""Pictures 2, 4, 5 of scene 5 r3 from the stills S5-push-*: same stills, plus half mouth, lids, breath steps and walk steps. Writes work/mid/. (r1/r2 code reused.)"""
import sys,os; sys.path[:0]=['video/s5r1/work']
import face as fc, cv2, numpy as np
O=os.environ.get('S5MID','video/s5r3/work/mid')+'/'; F='board/frames/S5-'; H,W=fc.H,fc.W; f32=fc.f32
def src(n):
    for p in (O+n+'.png',F+'push-'+n+'.png',F+n+'.png','video/s5r2/work/mid/'+n+'.png','video/s5r1/work/mid/'+n+'.png'):
        if os.path.exists(p): return cv2.imread(p)
    raise SystemExit('missing '+n)
def wr(n,im): cv2.imwrite(O+n+'.png',np.clip(im,0,255).round().astype(np.uint8),[16,1])
fc.rd=src; fc.wr=wr
P=lambda n:src('push-'+n) if 0 else cv2.imread(F+'push-'+n+'.png')
def box(a,b,x0,y0,x1,y1,s=2): m=np.zeros((H,W),np.float32); m[y0:y1,x0:x1]=1; m=cv2.GaussianBlur(m,(0,0),s)[...,None]; return a*(1-m)+b*m
BALL={'4':(1293,1943,30),'4b':(1365,1939,31),'5':(1453,1871,30)}
def disc(x,y,r): yy,xx=np.mgrid[0:H,0:W]; return np.clip(r-np.hypot(xx-x,yy-y)+.5,0,1).astype(np.float32)[...,None]
def half():                               # his open mouth made flatter (upper lip stays) on the shut-mouth still, so jaw and chin stay
    A,B=f32(P('2-1')),f32(P('2-2')); k=.45; t=1052; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); q=cv2.remap(A,xx,t+(yy-t)/k,cv2.INTER_AREA if 0 else cv2.INTER_CUBIC); z=yy<t; q[z]=A[z]
    l=np.zeros((H,W),np.uint8); l[1074:1096,560:642]=255; B=f32(cv2.inpaint(P('2-2'),l,9,cv2.INPAINT_TELEA))
    m=np.zeros((H,W),np.float32); cv2.ellipse(m,(606,1064),(64,19),0,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),2)[...,None]; wr('n1-half',B*(1-m)+q*m)
if __name__=='__main__':
    # 2: he hears it
    wr('n1',P('2-1')); wr("n1-shut",P("2-2")); wr("n1-wide",P("2-3")); half()
    # 4: he does not turn. D = what the new stills changed under the old ones (bare desk, food on the floor)
    new,old=f32(P('4-6')),f32(src('S5-1b-6') if 0 else cv2.imread(F+'1b-6.png')); d=cv2.dilate((np.abs(cv2.GaussianBlur(new-old,(0,0),3)).max(2)>5).astype(np.uint8),fc.ell(10)); d[:2700]=0; m=cv2.GaussianBlur(f32(d),(0,0),4)[...,None]; q=np.zeros((H,W),np.uint8); cv2.fillPoly(q,[np.int32([(-99,2800),(250,2800),(500,2990),(500,3500),(-99,3500)])],1); m=np.maximum(m,cv2.GaussianBlur(f32(q),(0,0),22,borderType=cv2.BORDER_REPLICATE)[...,None]); print('patch rows from',np.nonzero(d.any(1))[0].min())
    lay=lambda n: f32(src(n))*(1-m)+new*m
    for k in ('k10','k30','k50','k70','k85','k95','li30','li60','li85'): wr('d-'+k,lay(k))
    O6,h=lay('S5-1b-6'.replace('S5-','')),slice(0,1206)
    for k in ('6','7','9'): wr('d-'+k,lay('1b-'+k))
    G={'n2':[(617,860),(850,860),(850,1120),(900,1160),(905,1226),(560,1238),(575,1180),(612,1090),(617,1000)],'n3':[(614,780),(890,780),(890,1230),(563,1230),(575,1180),(612,1090),(617,1000)]}   # the art agent's own outline (comp4.py)
    def her(n): m2=np.zeros((H,W),np.uint8); cv2.fillPoly(m2,[np.int32(G['n2'] if n=='4-1' else ([(614,700),(890,700)]+G['n3'][2:] if n=='4-3b' else G['n3']))*2],255); return f32(P(n)),cv2.GaussianBlur(f32(m2)/255,(0,0),7)[...,None]
    def two(face,n):
        o=O6.copy(); o[:,h]=lay(face)[:,h]; a,m2=her(n); w=cv2.dilate(np.clip((np.abs(cv2.GaussianBlur(a-O6,(0,0),3)).max(2)-7)/6,0,1),fc.ell(7)); w=cv2.GaussianBlur(w,(0,0),4); w[:,:1640]=1; m2=m2*w[...,None]; return o*(1-m2)+a*m2
    wr('d-n2',two('1b-1','4-1')); wr('d-n2e',two('1b-1-1b-2-50','4-1')); wr('d-n2u',two('1b-2','4-1')); wr('d-n3',two('1b-2','4-3'))
    if os.path.exists(F+'push-4-3b.png'): wr('d-n3b',two('1b-2','4-3b'))
    lips=(500,1120,680,1180)
    # her steps: the r2 walk (moved whole drawings) with the ball in the hook's green
    for k,s,dx,dy in (('w2','4b',0,0),('w3','5',22,28),('w4','4b',205,4),('4s','4',0,0)):
        g=f32(P('4-'+s))-f32(cv2.imread(F+f'1b-{s}.png')); g*=disc(*BALL[s]); g=cv2.warpAffine(g,np.float32([[1,0,dx],[0,1,dy]]),(W,H)); g[:,1628:]=0; wr('d-'+k,lay(k if k!='4s' else '1b-4')+g)
    wr('d-4',box(f32(src('d-4s')),lay('1b-2'),*lips))
    # 5: 5-0 fingers open, 5-1b closed on the grain, 5-1e eyes to the door
    for a,b in (('5-0','e-open'),('5-1b','e-shut'),('5-1e','e-up')): wr(b,P(a))
    E5=[([(612,1197),(664,1179),(709,1182)],[(608,1205),(660,1222),(698,1218)],1171,(1.5,8,4)),([(768,1184),(794,1171),(821,1173)],[(766,1222),(792,1227),(819,1217)],1166,(3,8,3))]
    fc.lids('e-up','e-shut',E5,.22,'e-half')
