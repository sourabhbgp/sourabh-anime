# Scene 1 previews: the red 82 over 100, one drawing in code, same on every sheet. The frames stay blank.
# Run from the repo root: python3 projects/reel16-kitne-aaye/board/preview/build_s1.py   (needs pillow only)
import math, random, os
from PIL import Image, ImageDraw, ImageChops, ImageFilter
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def solve(A,b):
    n=len(b); M=[list(map(float,r))+[float(v)] for r,v in zip(A,b)]
    for i in range(n):
        p=max(range(i,n),key=lambda r:abs(M[r][i])); M[i],M[p]=M[p],M[i]; M[i]=[v/M[i][i] for v in M[i]]
        for r in range(n):
            if r!=i: M[r]=[a-M[r][i]*q for a,q in zip(M[r],M[i])]
    return [r[-1] for r in M]
def warp(im,quad,size):
    w,h=im.size;A=[];b=[]
    for (x,y),(u,v) in zip(quad,[(0,0),(w,0),(w,h),(0,h)]):
        A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];b+=[u,v]
    return im.transform(size,Image.PERSPECTIVE,solve(A,b),Image.BICUBIC)
def spline(P,n=40):
    P=[P[0]]+P+[P[-1]];o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for k in range(n):
            t=k/n; o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in (0,1)))
    return o+[P[-2]]
W,H=1000,900
STROKES=[([(400,215),(330,165),(250,200),(262,285),(345,345),(395,425),(345,500),(255,485),(240,405),(310,335),(392,270),(402,212)],19),   # 8
 ([(520,245),(560,175),(650,172),(680,245),(635,335),(565,425),(512,490),(600,478),(715,484)],19),                                        # 2
 ([(285,560),(450,548),(700,540)],14),                                                                                                  # bar
 ([(375,612),(368,690),(362,745)],12),([(455,625),(420,680),(440,742),(490,725),(500,655),(455,622)],12),([(590,618),(555,675),(572,735),(625,720),(636,650),(588,616)],12), # 100
 ([(640,50),(430,28),(170,110),(50,330),(90,630),(290,845),(560,868),(850,765),(955,520),(890,230),(700,75),(520,22)],13)]              # quick circle, ends crossing
def mark():
    random.seed(82); m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    for k,(P,w) in enumerate(STROKES):
        if k<6: P=[(500+(x-490)*1.22,450+(y-440)*1.22) for x,y in P]; w*=1.5   # digits fill the circle
        else: w*=1.15
        s=spline(P); ph=random.random()*6; N=len(s)
        for i,(x,y) in enumerate(s):
            t=i/N; r=w/2*(.86+.14*math.sin(ph+t*9))*(1 if t<.9 else 1-(t-.9)*4); d.ellipse((x-r,y-r,x+r,y+r),fill=235)
    g=Image.effect_noise((W//3,H//3),70).resize((W,H)).point(lambda v:255 if v>84 else 170)   # dry ball pen, no drips
    return ImageChops.multiply(m,g)
def lerp(Q,u,v):  # point on the sheet, u right, v down, in true perspective
    A=[];b=[]
    for (x,y),(a,c) in zip(Q,[(0,0),(1,0),(1,1),(0,1)]):
        A+=[[a,c,1,0,0,0,-x*a,-x*c],[0,0,0,a,c,1,-y*a,-y*c]];b+=[x,y]
    h=solve(A,b); z=h[6]*u+h[7]*v+1; return ((h[0]*u+h[1]*v+h[2])/z,(h[3]*u+h[4]*v+h[5])/z)
# sheet corners in the frame (far left, far right, near right, near left) and where the mark sits on it
SHEETS={'S1-01':([(376,1163),(822,1165),(908,1450),(211,1455)],(.485,.015,.995,.53)),
        'S1-02':([(217,966),(366,958),(496,1097),(294,1114)],(.36,.02,.97,.50))}
def build(n,Q,box):
    S=3; im=Image.open(f'{B}/frames/{n}.png').convert('RGB'); u0,v0,u1,v1=box
    q=[lerp(Q,u0,v0),lerp(Q,u1,v0),lerp(Q,u1,v1),lerp(Q,u0,v1)]
    big=im.resize((im.width*S,im.height*S),Image.BICUBIC); l=warp(mark(),[(x*S,y*S) for x,y in q],big.size)
    ink=ImageChops.multiply(big,Image.new('RGB',big.size,(214,30,38))); big.paste(ink,(0,0),l)
    big.resize(im.size,Image.LANCZOS).save(f'{B}/preview/{n}.png'); print(n,'ok')
if __name__=='__main__':
    for n,(Q,b) in SHEETS.items(): build(n,Q,b)
