import sys; sys.path.insert(0,'video/s1r6/workG'); from glide import *
PH=[(N2W@np.array([x,y,1.])) for x,y in((362,912),(638,912),(696,1440),(320,1440))]; PH=[(p[:2]/p[2]) for p in PH]
if __name__=='__main__':
    print('phone cm',np.round(PH,1)); w=WORDS
    for f in range(119,204,1 if len(sys.argv)<2 else int(sys.argv[1])):
        W4=[proj(f,(w[0]+sx*w[2]/2,w[1]+sy*w[3]/2,0))[0] for sx,sy in((-1,1),(1,1),(1,-1),(-1,-1))]; W4=np.array(W4); P=np.array([proj(f,(*p,0))[0] for p in PH])
        inn=lambda Q:((Q[:,0]>0)&(Q[:,0]<W)&(Q[:,1]>0)&(Q[:,1]<H)).all(); box=lambda Q:(int(Q[:,0].min()),int(Q[:,0].max()),int(Q[:,1].min()),int(Q[:,1].max()))
        see=lambda b:b[1]>0 and b[0]<W and b[3]>0 and b[2]<H
        r,d=proj(f,(CUP[0],CUP[1],CUP[2])); rr=CUP[3]*F/d; e=max(proj(f,(back(f,x,400)[0]+dx,34.8,0))[0][1] for x,dx in((0,-3),(1080,4))); top=[back(f,x,0)[1] for x in(0,W)]
        print(f,'v%4d'%speed(f),'| phone',box(P) if see(box(P)) else '-','| cup rim x %d..%d y %d'%(r[0]-rr,r[0]+rr,r[1]) if r[0]+rr>0 and r[1]+rr>0 and r[1]-rr<H else '| cup -','| words',box(W4) if see(box(W4)) else '-','WHOLE' if inn(W4) else '','| edge',int(e) if e>0 else '-')
