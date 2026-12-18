"""Copies r5 glide.py/final.py into this folder with the r6 changes. Run once from the project root; r5 files are only read."""
import re
O='video/s1r5/workG/'; N='video/s1r6/workG/'
g=open(O+'glide.py').read()
def r(s,a,b,n=1):
    assert s.count(a)>=1,a[:60]; return s.replace(a,b) if n==0 else s.replace(a,b,n)
g=r(g,"G='video/s1r5/workG/'","G='video/s1r6/workG/'; O5='video/s1r5/workG/'")
g=r(g,"KEYS=np.array(","SH=24; DX,DY=17.,6.                                     # r6 frame = r5 frame - 24 from 174 on; the evening end of the table lies 17 cm nearer to the phone and 6 cm further up\nKEYS=np.array(")
a=g.index("def cam(t):"); b=g.index("def P34(t):")
g=g[:a]+'''def cam5(t):
    t=min(max(t,119.),227.); return np.array([float(c(t)) for c in PATH])
def rest(t): v=cam5(t+SH); v[:2]+=(DX,DY); return v
NK=np.array([  # frame, look-at point on the wood x,y, height, looks down, turned left
(119,0,30.1/np.tan(np.radians(39.4)),30.1,39.4,0),
(128,-3.5,26.6,25.6,54.6,2.3),
(136,-10.6,18.2,22.6,68.2,6.5),
(143,-16.1,13.7,25.2,68.8,6),
(150,-16.0,6.7,29.3,65.4,2.8),
(160,-15.2,3.9,30.7,63.2,.6)],float)
def gaze(v): x,y,h,p,q=v; d=h/np.tan(np.radians(p)); q=np.radians(q); return np.array([x-d*np.sin(q),y+d*np.cos(q),h,p,np.degrees(q)])
def ungaze(v): x,y,h,p,q=v; d=h/np.tan(np.radians(p)); q=np.radians(q); return np.array([x+d*np.sin(q),y-d*np.cos(q),h,p,np.degrees(q)])
T1=174.
def _new():
    e=gaze(rest(T1)); e1=(gaze(rest(T1+.5))-gaze(rest(T1-.5))); t=np.append(NK[:,0],T1); o=[]
    for c in range(5):
        y=np.append(NK[:,c+1],e[c]); d=PchipInterpolator(t,y).derivative()(t); d[0]=0.; d[-1]=e1[c]; o.append(CubicHermiteSpline(t,y,d))
    return o
NEW=_new()
def cam(t):
    t=min(max(t,119.),203.)
    if t>=T1: x,y,h,p,yaw=rest(t)
    else:
        q=(t-119)/8; t=119+8*(2*q*q-q**3) if q<1 else t; x,y,h,p,yaw=ungaze([float(c(t)) for c in NEW])
    p,q=np.radians(p),np.radians(yaw)
    fw=np.array([-np.sin(q)*np.cos(p),np.cos(q)*np.cos(p),-np.sin(p)]); r=np.array([np.cos(q),np.sin(q),0]); return np.array([x,y,h]),fw,r,np.cross(r,fw)
'''+g[b:]
g=r(g,"WORDS=(-31.,-2.5,12.8,2.1)","WORDS=(-31.+DX,-2.5+DY,12.8,2.1)\nCUP=(-40.2+DX,10.9+DY,6.2,4.9)      # middle x,y, height, radius of the rim, cm")
# light: winter day, night, ONE day with the grille, night, then the evening lamp. Two nights, bars only in the day (and a breath of them in the first gold)
g=r(g,"TR=[(125,137),(137,147),(147,157),(157,167),(167,177),(177,192)]","TR=[(125,135),(135,146),(146,156),(156,171)]")
g=r(g,"S1,S2,S3,S4=travel(lambda i:25),travel(lambda i:30),travel(lambda i:40),travel(lambda i:48*(1-ss(177,192,i)))","S2,S4=travel(lambda i:30),travel(lambda i:34*(1-ss(156,171,i)))")
a=g.index("    new=[lambda"); b=g.index("    for (a,b),n in zip(TR,new):")
g=g[:a]+"    new=[lambda:np.broadcast_to(N1,(h,w,3)),lambda:st(D1,S2(f),35,.27),lambda:np.broadcast_to(N2,(h,w,3)),lambda:st(EV*pool,S4(f),-30,.15*(1-ss(159,171,f)))]\n"+g[b:]
g=r(g,"SLIDE={207.5:-22.,208:-19.,209:-15.4,210:-8.8,211:-3.8,212:-.9,212.74:0.}    # cm left of rest; 213 = the slap","SLIDE={183.5:-22.,184:-19.,185:-15.4,186:-8.8,187:-3.8,188:-.9,188.74:0.}    # cm left of rest; 189 = the slap")
g=r(g,"list(SLIDE)+[213]","list(SLIDE)+[189]"); g=r(g,"if t>207.4 else","if t>183.4 else")
# blockout pieces
g=r(g,"rect(-31,-5.6,14.8,21.3,213,148)","rect(-31+DX,-5.6+DY,14.8,21.3,213,148)")
g=r(g,"cv2.circle(c,q(-9,-3),26,(30,40,60),-1,cv2.LINE_AA); cv2.circle(c,q(-22,9),20,(30,40,60),-1,cv2.LINE_AA); cv2.line(c,q(-4,-12),q(-21,1),(150,170,200),3,cv2.LINE_AA); cv2.circle(c,q(-16.5,-9),80,(140,160,190),6,cv2.LINE_AA)","cv2.circle(c,q(-12,17),26,(30,40,60),-1,cv2.LINE_AA); cv2.line(c,q(-2,12),q(-16,22),(150,170,200),3,cv2.LINE_AA); cv2.circle(c,q(-4,-3),80,(140,160,190),6,cv2.LINE_AA)")
g=r(g,"if t<139: lit=warp(s.laps","if t<141: lit=warp(s.laps")
g=r(g,"if t>150: wd=warp(s.txt","if t>136: wd=warp(s.txt"); g=r(g,"if t<150: p=warp(s.phone","if t<139: p=warp(s.phone")
a=g.index("        if t>155:\n"); b=g.index("        o=slide(t)\n        if o is not None: p=warp(s.sheet")
g=g[:a]+"""        if t>131:
            b,_=proj(t,[CUP[0],CUP[1],0]); r,d=proj(t,[CUP[0],CUP[1],CUP[2]]); w=CUP[3]*F/d; m=np.zeros((H,W),np.uint8); q=np.array([b+(-w*.47,0),b+(w*.47,0),r+(w*.97,0),r+(-w*.97,0)])+(jx,jy); cv2.fillConvexPoly(m,q.astype(np.int32),1); cv2.ellipse(m,tuple(int(v) for v in r),(int(w),int(w*.74)),0,0,360,2,-1); cv2.ellipse(m,tuple(int(v) for v in r),(int(w*.88),int(w*.63)),0,0,360,3,-1)
            for i,c in((1,(190,215,235)),(2,(190,190,190)),(3,(80,130,190))): lit[m==i]=c; wd[m==i]=0
"""+g[b:]
# blur: enough samples for the fastest thing in the picture (QA B1), not only for the middle of the wood
a=g.index("    v=speed(f) if f<227 else 1;"); b=g.index("B=None\n",a)
g=g[:a]+"    n=n or samples(f); "+g[b:]
g=r(g,"WCOL=np.array(","""def samples(f):
    if f==119: return 1
    if 183<f<189: return 44
    P=[(-3.3,32.6),(4.7,32.6),(4.6,16.4),(-3.2,16.4)] if f<138 else [(WORDS[0]-6.4,WORDS[1]),(WORDS[0]+6.4,WORDS[1]),(CUP[0]+CUP[3],CUP[1])]
    v=max([float(np.hypot(*(proj(f+.25,(*p,0))[0]-proj(f-.25,(*p,0))[0]))) for p in P]+[speed(f)/2 if f<203 else 1]); return int(np.clip(v*1.1,24 if 121<f<152 else 10,56))
WCOL=np.array(""")
g=r(g,"f<150","f<137",0); g=r(g,"a=120,b=228","a=120,b=204")
g=r(g,"((i+.5)/n-.5)*.5; s=S.sample","((i+.5)/n-.5)*(.5 if f<122 or f>=183 else .25); s=S.sample")
open(N+'glide.py','w').write(g)

h=open(O+'final.py').read(); h=r(h,'copy of','copy of') if 'copy of' in h else h
for x in("'out/woodL-2.png'","'out/wL-up.png'","'in/woodR-graded.png'","'out/wR-realesrgan-x4plus-anime.png'","'out/sheet-up.png'","'out/sheet-1.png'","'in/sheet-quad.npy'"): h=r(h,'G+'+x,'O5+'+x)
h=r(h,"pic2w=lambda x0:np.array([[31/941,0,x0],[0,-31/941,34.8],[0,0,1.]])","pic2w=lambda x0,dy=0.:np.array([[31/941,0,x0],[0,-31/941,34.8+dy],[0,0,1.]])")
h=r(h,"def tile(lo,up,x0):","def tile(lo,up,x0,dy=0.):"); h=r(h,"W2C@pic2w(x0)@","W2C@pic2w(x0,dy)@"); h=r(h,",-46.5); Rr=",",-46.5+DX,DY); Rr=")
a=h.index("    rng=np.random.default_rng(5); sx="); b=h.index("    k=np.clip((X[None,:]-sx")
h=h[:a]+"    rng=np.random.default_rng(5); sx=np.interp(Y,[10.2,12.2],[.3,-14.6]).astype(np.float32)[:,None]; sx=(sx+cv2.GaussianBlur(rng.normal(0,1,(h,1)).astype(np.float32),(0,0),sigmaX=1,sigmaY=3)*1.4)[:,0]    # above: the wood of the hook's end; below: the evening end of the table; the change runs along the grain\n"+h[b:]
h=r(h,"d=np.hypot(xx+40.5,(yy-13))","d=np.hypot(xx-CUP[0],(yy-CUP[1]))"); h=r(h,"d2=np.hypot((xx+41.7)/1.0,(yy-11.6)/.95)","d2=np.hypot((xx-CUP[0]+1.4),(yy-CUP[1]+1.3)/.95)")
a=h.index("def cup():"); b=h.index("def sheet():")
h=h[:a]+"""CX,CY,CR,CB,FY=681.,508.,452.,335.,909.    # the cup picture: middle of the rim, its half width and height, middle of the foot
def cup():
    c=cv2.imread(G+'out/cup-2.png').astype(np.float32); bg=np.median(c[:60].reshape(-1,3),0); d=(np.abs(c-bg).max(2)<16).astype(np.uint8); n,l=cv2.connectedComponents(d); o=np.zeros_like(d)
    for q in(l[5,5],l[645,145]): assert q>0; o|=(l==q).astype(np.uint8)
    a=1-o.astype(np.float32); a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),.9); c=np.where(cv2.GaussianBlur(a,(0,0),1)[:,:,None]<.98,np.minimum(c,c*.6),c)
    ch=np.zeros(a.shape,np.float32); cv2.ellipse(ch,(681,555),(405,272),0,0,360,1,-1,cv2.LINE_AA); inn=np.zeros(a.shape,np.float32); cv2.ellipse(inn,(681,505),(408,295),0,0,360,1,-1,cv2.LINE_AA); return c,a,cv2.GaussianBlur(ch*inn,(0,0),5)
"""+h[b:]
h=r(h,"def canvas():\n    p=G+'out/canvas.png'","def canvas(hook=1):\n    p=G+('out/canvas.png' if hook else 'out/canvas-evening.png')"); h=r(h,"C[:5]=8; C=C*(1-hm)+hw*hm","C[:5]=8; C=C*(1-hm*hook)+hw*hm*hook")
h=r(h,"s.wood=canvas();","s.wood=canvas(); s.wood2=canvas(0); s.wf=None;"); h=r(h,"else: lit=warp(s.wood,T@C2W).astype(np.float32)","else:\n            lit=warp(s.wood2,T@C2W).astype(np.float32)")
h=r(h,"        if t<139:","        if 137.5<t<141:\n            if s.wf!=f: s.wf=f; k=float(ss(137,141,f)); s.woodm=cv2.addWeighted(s.wood,1-k,s.wood2,k,0)\n        else: s.woodm=s.wood\n        if t<139:"); h=r(h,"lit=cv2.warpPerspective(s.wood,T@C2W","lit=cv2.warpPerspective(s.woodm,T@C2W")
h=r(h,"Hz(213)","Hz(189)")
h=r(h,"np.linspace(-7,-33,8)","np.linspace(-5,-21,8)"); h=r(h,"rng.uniform(-4,6,8)","rng.uniform(6,20,8)")
h=r(h,"day=lambda f:float(ss(138,146,f)*(1-ss(149,157,f))+ss(158,166,f)*(1-ss(169,177,f)))","day=lambda f:float(ss(136,143,f)*(1-ss(147,155,f)))")
h=r(h,"on=HK.on[f] if f<150 else 0","on=HK.on[f] if f<145 else 0")
h=r(h,"if t<139:","if t<141:"); h=r(h,"if t<150:","if t<139.4:"); h=r(h,"ss(131,141,t)","ss(129,137,t)"); h=r(h,"if t>150: wd","if t>136: wd")
h=r(h,"[208,212,213],[2.2,.5,0]","[184,188,189],[2.2,.5,0]")
a=h.index("        if t>153:\n"); b=h.index("                yy,xx=np.mgrid[0:1254,0:1254]")
h=h[:a]+"""        if t>131:
            b,_=proj(t,[CUP[0],CUP[1],0]); r,d=proj(t,[CUP[0],CUP[1],CUP[2]]); w=CUP[3]*F/d; k=w/CR; v=.7*(FY-CY)*k+.3*(b[1]-r[1]); r=np.array([b[0]+.3*(r[0]-b[0]),b[1]-v]); M=J@np.vstack([cv2.getAffineTransform(np.float32([(CX,CY),(CX,FY),(CX+CR,CY)]),np.float32([r,b,r+(w,0)])),[0,0,1]]); s.rim=(r,w)
            c=s.cup
            if 190<=f<203:
"""+h[b:]
h=r(h,"q=np.hypot((xx-680)/340.,(yy-452)/205.); k=(f-214)/12.","q=np.hypot((xx-681)/400.,(yy-565)/262.); k=(f-190)/12."); h=r(h,"min(1,(f-213)/2)","min(1,(f-189)/2)")
h=r(h,"if f>156: im=s.steam","if f>131: im=s.steam")
a=h.index("    def steam(")
h=h[:a]+'''    def steam(s,im,f):
        """two clear threads, placed on the picture from the cup's rim: they rise from the chai, curl and lean to the right over the dark wood; they bend away from the slap"""
        h,w=H//2,W//2; D=np.zeros((h,w),np.float32); tt=f/30; lean=float(ss(189,192,f)*(1-ss(193,199,f)))
        b,_=proj(f,[CUP[0],CUP[1],0]); r3,d=proj(f,[CUP[0],CUP[1],CUP[2]]); R_=CUP[3]*F/d; v=.7*(FY-CY)*R_/CR+.3*(b[1]-r3[1]); rc=np.array([b[0]+.3*(r3[0]-b[0]),b[1]-v])
        for (x0c,y0c,dx,dy,ph,g) in ((.30,.18,1.55,-1.15,0.,1.),(.02,-.05,1.15,-1.30,2.4,.8)):
            nx,ny=-dy/np.hypot(dx,dy),dx/np.hypot(dx,dy)
            for u in np.linspace(0,1,200):
                A=(.05+.26*u); c=A*np.sin(u*8.2-tt*3.0+ph)+.35*A*np.sin(u*14.-tt*4.2+ph*2); q=(rc+R_*np.array([x0c+dx*u+nx*c+lean*.5*u,y0c+dy*u*(.75+.25*u)+ny*c-lean*.25*u]))/2
                r=(.028+.062*u)*R_/2*(1+.25*np.sin(u*9-tt*3+ph)); a=g*float(ss(.0,.14,u))*float(np.clip((1-u)/.6,0,1))**1.2; n=int(r*2.6)+2; x0,y0=int(q[0]),int(q[1]); a0,b0,a1,b1=max(0,x0-n),max(0,y0-n),min(w,x0+n),min(h,y0+n)
                if a1>a0 and b1>b0: yy,xx=np.mgrid[b0:b1,a0:a1]; D[b0:b1,a0:a1]=np.maximum(D[b0:b1,a0:a1],a*np.exp(-((xx-q[0])**2+(yy-q[1])**2)/(r*r)))
        l=np.clip(cv2.resize(cv2.GaussianBlur(D,(0,0),1.8),(W,H),interpolation=cv2.INTER_CUBIC)*.60,0,.58)[:,:,None]; return im*(1-l)+np.array([226,240,250],np.float32)*l
'''
open(N+'final.py','w').write(h); print('ok')
