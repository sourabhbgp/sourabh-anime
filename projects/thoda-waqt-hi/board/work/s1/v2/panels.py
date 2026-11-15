import sys
from PIL import Image
def runs(flags):
    out=[];s=None
    for i,f in enumerate(flags):
        if f and s is None: s=i
        if not f and s is not None: out.append((s,i-1)); s=None
    if s is not None: out.append((s,len(flags)-1))
    return out
def segs(gaps,n,minlen=40):
    cuts=[0]+[ (a+b)//2 for a,b in gaps]+[n]
    res=[]
    for i in range(len(cuts)-1):
        a,b=cuts[i],cuts[i+1]
        # trim gutter whites
        res.append((a,b))
    return [r for r in res if r[1]-r[0]>minlen]
def panels(path):
    im=Image.open(path).convert('L'); W,H=im.size; px=im.load()
    rowwhite=[sum(1 for x in range(0,W,2) if px[x,y]>225)/(W/2)>0.85 for y in range(H)]
    rows=segs(runs(rowwhite),H)
    out=[]
    for (y0,y1) in rows:
        colwhite=[sum(1 for y in range(y0,y1,2) if px[x,y]>225)/((y1-y0)/2)>0.85 for x in range(W)]
        for (x0,x1) in segs(runs(colwhite),W):
            out.append((x0,y0,x1,y1))
    return out
if __name__=='__main__':
    for p in sys.argv[1:]:
        ps=panels(p); print(p,len(ps),ps)
