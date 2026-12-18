"""r7 against r6 from the finished files: what is unchanged, where the line ends, light, joins"""
import cv2,numpy as np,sys
sys.path.insert(0,'video/s1r7/workG'); import glide as g
def rd(p,a=0,n=10**9):
    c=cv2.VideoCapture(p); c.set(1,a); r=[]
    while len(r)<n:
        ok,i=c.read()
        if not ok: break
        r.append(i)
    return r
A=rd('video/s1r7/S1-00-r7.mp4'); B=rd('video/s1r6/S1-00-r6.mp4'); J=rd('video/s1r6/hook-plus-s1-r6.mp4',118,88); print('frames',len(A),len(B),A[0].shape,'| joined film',len(J))
d=[np.abs(a.astype(float)-b) for a,b in zip(A,B)]; same=[120+i for i,x in enumerate(d) if x.mean()<1 and cv2.blur(x.mean(2),(40,40)).max()<4]; print('same as r6:',same)
print('worst mean diff 120-136 %.2f | 174-203 %.2f'%(max(x.mean() for x in d[:17]),max(x.mean() for x in d[54:])))
m=lambda a,b:np.abs(a.astype(float)-b).mean(); print('join 119>120 r7 %.1f r6 %.1f | 203>204 r7 %.1f r6 %.1f'%(m(J[1],A[0]),m(J[1],J[2]),m(A[-1],J[86]),m(J[85],J[86])))
s=[m(A[i],A[i+1]) for i in range(len(A)-1)]; s6=[m(B[i],B[i+1]) for i in range(len(B)-1)]; print('frame steps 136-176 r7',[round(x,1) for x in s[16:56]]); print('r6',[round(x,1) for x in s6[16:56]]); print('min step r7 %.2f r6 %.2f'%(min(s),min(s6)))
w=g.WORDS; ok={}
for n,V in(('r7',A),('r6',B)):
    e={}
    for f in range(141,186):   # letters = clearly brighter than the wood around them, inside the band of the line (only the r7 geometry gives the band; r6 gets a wider one)
        P=np.array([g.proj(f,(w[0]+a*w[2]/2,w[1]+b*w[3]/2,0))[0] for a in(-1,1) for b in(-1,1)]); y0=int(P[:,1].min()-60); y1=int(min(1920,P[:,1].max()+110)); q=cv2.cvtColor(V[f-120],cv2.COLOR_BGR2GRAY).astype(np.float32)[y0:y1]; t=(q-cv2.medianBlur(q.astype(np.uint8),151)>35).astype(np.uint8); k,l,st,_=cv2.connectedComponentsWithStats(t); xs=[st[i,0]+st[i,2] for i in range(1,k) if st[i,4]>150]; x0=[st[i,0] for i in range(1,k) if st[i,4]>150]; e[f]=(min(x0),max(xs)) if xs else None
    ok[n]=[f for f in e if e[f] and e[f][1]<940]; print(n,'left,right of the letters',{f:tuple(map(int,v)) for f,v in e.items() if v}); print(n,'clear of 940:',ok[n][0],'to',ok[n][-1],len(ok[n]),'frames = %.2f s'%(len(ok[n])/30))
Y=np.array([cv2.cvtColor(cv2.resize(i,(270,480),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(float) for i in A]); bx=np.array([[[y[r*96:r*96+96,c*90:c*90+90].mean() for c in range(3)] for r in range(5)] for y in Y])
def turns(x,th):
    n=[];s=0;e=x[0]
    for i,y in enumerate(x):
        if s==0:
            if abs(y-x[0])>th: s=np.sign(y-x[0]);e=y;n.append(i)
        elif (y-e)*s>0: e=y
        elif abs(y-e)>th: s=-s;e=y;n.append(i)
    return n
z=lambda t:max([sum(a<=b<a+30 for b in t) for a in t] or [0]); print('10 % changes inside a second: whole',z(turns(Y.mean((1,2)),25.5)),'worst box',max(z(turns(bx[:,r,c],25.5)) for r in range(5) for c in range(3)))
F=[119,125,131,135,137,139,141,143,145,147,149,150,153,157,162,168,174,184,186,187,189,196,203,204]; T=[]
for f in F:
    i=J[1] if f==119 else J[86] if f==204 else A[f-120]; i=i.copy(); cv2.line(i,(940,0),(940,1919),(0,0,255),2); q=cv2.resize(i,(270,480),interpolation=cv2.INTER_AREA); [cv2.putText(q,str(f),(8,30),0,.8,c,k,cv2.LINE_AA) for c,k in(((0,0,0),5),((255,255,255),2))]; T.append(q)
cv2.imwrite('video/s1r7/strip-G.jpg',np.vstack([np.hstack(T[i:i+8]) for i in(0,8,16)]),[1,90])
