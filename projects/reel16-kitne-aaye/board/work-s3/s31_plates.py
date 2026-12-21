"""S3-1 plates without a hand: the book at every step of the slide, the red 51/100 on the sheet UNDER the book."""
import sys,os; R='../refs/s3/'; sys.path.insert(0,R+'scripts')
_a=sys.argv; sys.argv=['desk']+['-']*6
from desk import *; import mark51
sys.argv=_a
P=Image.open(R+'layer-desk-plate106.png').convert('RGB'); px,py=P.width-W,round((P.height-H)*.35); desk=P.crop((px,py,px+W,py+H))
L={n:Image.open(R+f'layer-{n}.png') for n in('open','half','shut','sheet')}
def plate(x,state='open',red=True):
    f=desk.copy(); put(f,L['sheet'],round(.11*W),round(.37*H),desk,4)
    if red: f=mark51.put(f)
    put(f,L[state],round(x*W),round(.36*H)-(60 if state=='half' else 0),desk); return f
if __name__=='__main__':
    os.makedirs('plates',exist_ok=True)
    for x in (.38,.34,.24,.14,.10):
        f=plate(x); f.save(f'plates/s31-x{round(x*100)}.png'); a=np.asarray(f).astype(int); r=(a[...,0]>150)&(a[...,1]<90)&(a[...,2]<95); print(x,'red px',int(r.sum()))
        plate(x,red=False).save(f'plates/s31-x{round(x*100)}-nored.png')
