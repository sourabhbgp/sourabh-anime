"""b1 with the fringe, nose and face edge locked to S4-3a: skin zone from the edit, base strands on top, slivers of the edit's own fringe painted out"""
from b1 import *
S1='/private/tmp/claude-501/s/867099455342/scratchpad/'
N=lambda p:np.array([p],np.int32)
def pm(polys,f=.7,g=0):
    m=np.zeros((640*4,640*4),np.uint8)
    for p in polys: cv2.fillPoly(m,[np.round((np.array(p,np.float32)+.5)*4).astype(np.int32)],1)
    if g: m=cv2.dilate(m,np.ones((g*8+1,)*2,np.uint8))
    m=cv2.resize(m.astype(np.float32),(640,640),interpolation=cv2.INTER_AREA); return cv2.GaussianBlur(m,(0,0),f) if f else m
STR=[[(120,120),(255,120),(251,182),(243,186),(225,205),(210,225),(203,238),(196,250),(181,279),(177,288),(175,262),(178,232),(160,268),(155,300),(160,339),(145,318),(138,300),(120,260)],
 [(251,182),(238,212),(230,235),(224,250),(219,264),(216,280),(226,268),(241,253),(257,240),(270,229),(300,217),(330,200),(364,175),(364,120),(255,120)],
 [(364,175),(354,205),(344,235),(331,272),(324,288),(312,316),(300,346),(326,325),(352,298),(374,270),(389,248),(378,280),(362,311),(349,332),(371,308),(397,274),(421,238),(436,205),(444,170),(444,120),(364,120)],
 [(446,172),(462,178),(478,196),(490,222),(495,250),(494,275),(488,300),(478,335),(468,356),(457,373),(447,395),(520,395),(520,120),(446,120)]]
dark=(b.max(2)<100); HP=pm(STR,0,1)>.5; core=dark&HP; core[276:290,179:190]=False; core[364:378,440:459]=False; hair=cv2.GaussianBlur(cv2.dilate(core.astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32),(3,3),.6)
pa=pm(STR,.5,0); cz=np.zeros((640,640),bool); cz[224:262,192:268]=True; cz[256:302,314:340]=True; cz[322:345,470:486]=True; hair=np.where(cz,pa,hair)
PROT=np.zeros((640,640),bool); PROT[262:352,186:313]=True; PROT[335:402,366:459]=True
ZONE=pm([[(168,222),(200,214),(476,214),(484,300),(474,338),(456,370),(446,392),(430,428),(364,428),(362,362),(318,362),(300,380),(300,428),(172,428)]],2.2)
near=cv2.dilate(core.astype(np.uint8),np.ones((33,33),np.uint8))>0
def lock(e):
    rim=(ZONE>.05)&(ZONE<.6)&(np.abs(b-e).max(2)<30); g=(b[rim].mean(0)+1)/(e[rim].mean(0)+1); e=np.clip(e*g,0,255)
    d=(e.max(2)<135).astype(np.uint8); d[hair>.3]=1
    thick=cv2.morphologyEx(((e.max(2)<100)&(hair<.3)).astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    keep=cv2.dilate(thick,np.ones((5,5),np.uint8))>0
    sl=((e.max(2)<175)&near&(hair<.5)&~keep); sl&=~PROT; sl[346:,:330]=False; sl[330:,330:366]=False; sl=cv2.dilate(sl.astype(np.uint8),np.ones((3,3),np.uint8)); sl[keep|(hair>.5)]=0
    # inpaint from skin only: the hair next to it must not bleed in
    t=e.copy(); hole=(sl>0)|(hair>.02); hole&=~keep; hole=hole.astype(np.uint8)
    t=cv2.inpaint(np.clip(t,0,255).astype(np.uint8),hole,4,cv2.INPAINT_TELEA).astype(np.float32); t=np.where((hole>0)[...,None],t,e)
    o=b*(1-ZONE[...,None])+t*ZONE[...,None]; return o*(1-hair[...,None])+b*hair[...,None]
def mouth(o,e,bx=(232,466,322,528)):
    m=np.zeros(b.shape[:2],np.float32); x0,y0,x1,y1=bx; m[y0:y1,x0:x1]=1; m=cv2.GaussianBlur(m,(0,0),3); rim=(m>.05)&(m<.6)&(np.abs(b-e).max(2)<30); g=(b[rim].mean(0)+1)/(e[rim].mean(0)+1); return o*(1-m[...,None])+np.clip(e*g,0,255)*m[...,None]
def wet(o):
    u=8; c=cv2.resize(np.clip(o,0,255).astype(np.uint8),(640*u,640*u),interpolation=cv2.INTER_CUBIC) if False else None
    m=np.zeros((640*4,640*4),np.float32); s=m.copy(); hl=m.copy(); q=lambda P:np.round((np.array(P,np.float32)+.5)*4).astype(np.int32)
    for P in ([(202,309),(214,317),(232,324),(252,328),(276,330)],[(376,361),(386,368),(400,373),(414,376),(432,376)]):
        cv2.polylines(m,[q(P)],False,1,13,cv2.LINE_AA); cv2.polylines(s,[q([(x,y-2.6) for x,y in P])],False,1,4,cv2.LINE_AA)
    for x,y,rx,ry in ((222,319,5,2),(262,327.5,7,1.8),(394,369.5,4,1.8),(422,374.5,6,1.8)): cv2.ellipse(hl,tuple(int(v*4) for v in (x,y)),(int(rx*4),int(ry*4)),12,0,360,1,-1,cv2.LINE_AA)
    dn=lambda a:cv2.resize(a,(640,640),interpolation=cv2.INTER_AREA)[...,None]
    for a,col,k in ((dn(m),(214,232,244),.8),(dn(s),(150,168,188),.55),(dn(hl),(255,255,255),1)): o=o*(1-a*k)+np.array(col,np.float32)*a*k
    return o
if __name__=='__main__':
    q3=R('B-t1-3'); O={'3m':mouth(lock(up('D-t2-1')),R('D-t2-1')),'3n':mouth(lock(up('D-t2-2')),R('D-t2-2')),'3o':mouth(lock(R('A-t2-3')),R('A-t2-3')),'3p':mouth(lock(R('A-t2-4')),R('A-t2-4')),'3q':mouth(wet(lock(q3)),q3)}
    for k,o in O.items(): f=BASE.copy(); f[140:780,130:770]=o; save(f,f'work-s4k/out/S4-{k}.png')
    L=[cv2.resize(np.clip(o,0,255).astype(np.uint8)[180:540,130:510],(1140,1080),interpolation=cv2.INTER_CUBIC)[...,::-1] for o in O.values()]
    cv2.imwrite(S1+'q1.png',cv2.hconcat(L[:2])); cv2.imwrite(S1+'q2.png',cv2.hconcat(L[2:4])); cv2.imwrite(S1+'q3.png',L[4])
