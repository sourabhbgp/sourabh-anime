"""One block model of the village (metres, LOOK.md plan: x=E, y=N, z=up) seen by each ref camera. Layout guides only."""
import math
from PIL import Image, ImageDraw
W,H=1672,941; OUT="projects/film-03-maine-kha-liya/board/src/block/"
C=dict(ground=(214,196,170),yard=(232,214,186),lane=(224,204,172),wall=(150,120,95),plinth=(186,152,118),roof=(120,108,88),roof2=(142,128,104),door=(20,16,14),pond=(120,170,200),ghat=(110,80,50),path=(240,224,190),stove=(60,50,48),fire=(240,120,30),bundle=(250,250,245),stone=(130,130,140),fence=(110,85,55),tree=(110,140,90),bamboo=(140,165,95),palm=(70,110,60),post=(80,55,35),field=(225,205,130),sky=(232,228,226),bush=(130,150,100))
def box(x0,x1,y0,y1,z0,z1,c,top=None):
    p=lambda x,y,z:(x,y,z)
    return [([p(x0,y0,z0),p(x1,y0,z0),p(x1,y0,z1),p(x0,y0,z1)],c),([p(x0,y1,z0),p(x1,y1,z0),p(x1,y1,z1),p(x0,y1,z1)],c),([p(x0,y0,z0),p(x0,y1,z0),p(x0,y1,z1),p(x0,y0,z1)],c),([p(x1,y0,z0),p(x1,y1,z0),p(x1,y1,z1),p(x1,y0,z1)],tuple(int(v*.88) for v in c)),([p(x0,y0,z1),p(x1,y0,z1),p(x1,y1,z1),p(x0,y1,z1)],top or tuple(min(255,int(v*1.1)) for v in c))]
def hut(x0,x1,y0,y1,z=2.0,o=.6,rz=3.9,lengthy=True):
    f=box(x0,x1,y0,y1,0,z,C["wall"]); e=1.7; X0,X1,Y0,Y1=x0-o,x1+o,y0-o,y1+o
    if lengthy: m=(x0+x1)/2; a,b=(m,Y0+1.2,rz),(m,Y1-1.2,rz); q=[[(X1,Y0,e),(X1,Y1,e),b,a],[(X0,Y0,e),(X0,Y1,e),b,a],[(X0,Y0,e),(X1,Y0,e),a],[(X0,Y1,e),(X1,Y1,e),b]]
    else: m=(y0+y1)/2; a,b=(X0+1.2,m,rz),(X1-1.2,m,rz); q=[[(X0,Y0,e),(X1,Y0,e),b,a],[(X0,Y1,e),(X1,Y1,e),b,a],[(X0,Y0,e),(X0,Y1,e),a],[(X1,Y0,e),(X1,Y1,e),b]]
    return f+[(p,C["roof"] if i%2 else C["roof2"]) for i,p in enumerate(q)]
flat=lambda pts,c,z=0:([(x,y,z) for x,y in pts],c)
G=[flat([(1.2,3.5),(6.6,3.5),(7,2.5),(7,-3),(6.4,-3.5),(1.2,-3.5)],C["yard"]),flat([(-6,4.1),(8.5,4.1),(8.5,5.6),(-6,5.6)],C["lane"]),flat([(6.4,-3.6),(7,-2.9),(9,-3.4),(31,-4),(31,-5),(9,-4.5)],C["path"]),
 flat([(9,-1),(10,-2.8),(19,-3),(20,0),(20,6),(17,8),(10,7.5),(9,5)],C["pond"]),flat([(33,-9),(33,1),(90,6),(90,-14)],C["field"])]
S=hut(-4,0,-3.3,3.3)+[([(.01,-.45,.4),(.01,.45,.4),(.01,.45,1.85),(.01,-.45,1.85)],C["door"])]+box(0,1.2,-3.3,3.3,0,.4,C["plinth"])
for y in (2.4,-1.45): S+=box(1.08,1.16,y-.04,y+.04,.4,1.75,C["post"])
S+=box(1.72,2.28,.92,1.48,0,.3,C["stove"])+box(1.85,2.15,1.05,1.35,.3,.55,(30,26,26))+box(1.68,1.73,1.1,1.3,.02,.2,C["fire"])+box(2.55,2.85,.5,.8,0,.28,C["bundle"])+box(3.75,4.25,-2.4,-2,0,.12,C["stone"])
for i in range(25): x=-.5+i*.32; S+=box(x,x+.05,3.98,4.02,0,1.15,C["fence"])
S+=hut(-.5,4.5,6.3,10.3,lengthy=False)+hut(-2,3,-10,-6.6,lengthy=False)+box(9,10.4,2.8,3.4,0,.15,C["ghat"])
S+=box(1.4,2.1,2.8,3.3,0,.4,(170,130,80))+box(5.8,6.4,2.7,3.3,0,.6,(160,125,70))
def blob(x,y,r,h,c,z0=0): return [("blob",(x,y,z0+(h-z0)/2),r,(h-z0)/2,c)]
T=blob(7,4.8,1.1,3,C["tree"])
for y in (-2.4,1.6): T+=blob(7.7,y,.4,.6,C["bush"])
for x,y,h in [(-7,-3,8),(-7.5,1,9),(-7,4,8),(22,3,8),(22.5,7,9),(18,11,9),(13,12,8),(23,11,9),(8,14,9),(-6,12,8),(-12,-10,8)]: T+=blob(x,y,2,h,C["bamboo"])
def palm(x,y,h): return box(x-.12,x+.12,y-.12,y+.12,0,h,C["palm"])+blob(x,y,1.5,h+1.1,C["palm"],h-.9)
far=hut(23,26,14,18)+hut(26,30,8,11,lengthy=False)+hut(-12,-8,8,12)+hut(6,10,17,21)
def render(name,cam,bear,pitch,hf,palmxy=(31,-4.5),extra=None):
    im=Image.new("RGB",(W,H),C["sky"]); d=ImageDraw.Draw(im); b,p=math.radians(bear),math.radians(pitch); f=(W/2)/math.tan(math.radians(hf/2))
    fw=(math.sin(b)*math.cos(p),math.cos(b)*math.cos(p),math.sin(p)); rt=(math.cos(b),-math.sin(b),0); up=(rt[1]*fw[2]-rt[2]*fw[1],rt[2]*fw[0]-rt[0]*fw[2],rt[0]*fw[1]-rt[1]*fw[0])
    def cs(q): v=[q[i]-cam[i] for i in range(3)]; return tuple(sum(v[i]*a[i] for i in range(3)) for a in (rt,up,fw))
    def poly(pts,c,o=None):
        v=[cs(q) for q in pts]; r=[]
        for i,a in enumerate(v):
            e=v[(i+1)%len(v)]
            if a[2]>.08: r.append(a)
            if (a[2]>.08)!=(e[2]>.08): t=(.08-a[2])/(e[2]-a[2]); r.append(tuple(a[k]+t*(e[k]-a[k]) for k in range(3)))
        if len(r)>2: d.polygon([(W/2+f*a[0]/a[2],H/2-f*a[1]/a[2]) for a in r],fill=c,outline=o)
    poly([(-300,-300,0),(300,-300,0),(300,300,0),(-300,300,0)],C["ground"])
    for g in G: poly(*g)
    dist=lambda s:(sum((s[1][i]-cam[i])**2 for i in range(3))**.5 if s[0]=="blob" else sum(sum((q[i]-cam[i])**2 for i in range(3))**.5 for q in s[0])/len(s[0]))
    for s in sorted(S+T+far+palm(*palmxy,6)+palm(-6,-1,9)+palm(-6.5,2.6,8)+(extra or []),key=dist,reverse=True):
        if s[0]=="blob":
            v=cs(s[1])
            if v[2]>.5: x,y=W/2+f*v[0]/v[2],H/2-f*v[1]/v[2]; a,h=f*s[2]/v[2],f*s[3]/v[2]; d.ellipse([x-a,y-h,x+a,y+h],fill=s[4],outline=(80,100,70))
        else: poly(s[0],s[1],(60,50,45))
    if name=="door": # jambs of the 0.9 m door, 0.5 m in front of the lens
        e=f*.45/.5; d.rectangle([0,0,W/2-e,H],fill=(18,14,12)); d.rectangle([W/2+e,0,W,H],fill=(18,14,12)); d.rectangle([0,H-60,W,H],fill=(18,14,12))
    im.save(OUT+name+".png")
def top():
    k=W/18.7; im=Image.new("RGB",(W,H),C["ground"]); d=ImageDraw.Draw(im); P=lambda x,y:((x+4)*k,(5.3-y)*k)
    for pts,c in G: d.polygon([P(x,y) for x,y,_ in pts],fill=c)
    for s in sorted([s for s in S if s[0]!="blob"],key=lambda s:max(q[2] for q in s[0])): d.polygon([P(q[0],q[1]) for q in s[0]],fill=s[1],outline=(60,50,45))
    for s in T:
        x,y=P(*s[1][:2]); r=s[2]*k; d.ellipse([x-r,y-r,x+r,y+r],fill=s[4])
    im.save(OUT+"top.png")
if __name__=="__main__":
    render("village",(5,-22,14),14,-24,84); ALL=S[:]; S=[q for q in S if q[0]=="blob" or not (max(v[1] for v in q[0])<-5.9)]; render("yard",(3.2,-7.4,1.5),20,-2,98,palmxy=(26,1.8))
    global_S=ALL; S=[s for s in S if s[0]=="blob" or not all(q[0]<=.02 for q in s[0])]; S=[s for s in S if not (s[1] in (C["roof"],C["roof2"]) and any(q[0]<-1 for q in s[0]) and any(abs(q[1])<4 for q in s[0]))]
    render("door",(-.5,0,1.0),90,0,100); 
    # eave line of our roof as the door camera sees it
    S=global_S; top()
