"""compose.py: one locked skull. base(body) gives hair, ear, glasses arm, collar, kurta, background; every step pastes only the face and neck of its edit (registered, colour matched on ear and near cheek). Run: .venv-parler/bin/python compose.py"""
import sys,numpy as np,cv2; sys.path.insert(0,'../../work-s2v5'); import comp as C
from PIL import Image; from grey import grey
F=[(0.33,0.15,0.68,0.73)]
FACE=[(452,318),(476,300),(530,296),(556,262),(556,232),(600,214),(680,212),(735,235),(764,300),(778,372),(800,400),(845,415),(845,520),(800,540),(792,735),(715,779),(672,781),(652,815),(626,895),(590,895),(560,842),(470,800),(392,745),(400,690),(436,610),(446,520),(420,470),(440,425),(455,380)]
def kurta(a): return (a[...,2]-a[...,0]>12)&(a.max(2)>120)
def mask(shape,poly,f=3):
    m=np.zeros(shape[:2],np.float32); cv2.fillPoly(m,[np.int32(poly)],1); return cv2.GaussianBlur(m,(0,0),f) if f else m
def face(base,ref,name,k):
    e,_=C.align(ref,C.load(name+'.png'),F); skin=(ref[...,0]-ref[...,2]>90)&(ref[...,0]>225); z=np.zeros(skin.shape,bool); z[440:700,335:520]=1
    o=np.median((ref-e)[skin&z],0); s=(e[...,0]-e[...,2]>50)&(e[...,0]>150); e=e+o*cv2.GaussianBlur(s.astype(np.float32),(0,0),1.5)[...,None]
    m=mask(ref.shape,FACE)[...,None]; r=np.clip(base*(1-m)+e*m,0,255).astype(np.uint8); im=Image.fromarray(r); print(name,'skin offset',o.round(1)); return grey(im,k) if k else im
def body(name,ref,box): e,_=C.align(ref,C.load(name+'.png'),box); return e
if __name__=='__main__':
    ref=C.load('s1-t2.png'); low=body('low-t1',ref,[(0.5,0.5,1,1)])
    for a in sys.argv[1:]:
        n,k=a.split(':'); face(low,ref,n,float(k)).save('g/'+n+'-low.png')
