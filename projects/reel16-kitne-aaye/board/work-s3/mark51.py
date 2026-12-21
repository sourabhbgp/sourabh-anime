"""The red 51/100: scene 1's pen, bar, 100 and circle, only the two digits are new."""
import sys,os,random; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','preview'))
import build_s1 as b
from PIL import Image, ImageChops
G=lambda P,d:[(x+d,y) for x,y in P]
b.STROKES=[(G([(392,214),(330,210),(268,216),(262,275),(254,336),(312,308),(378,328),(402,400),(362,470),(300,492),(240,468)],28),19),
           (G([(560,262),(604,232),(634,206),(630,300),(624,400),(620,488)],-28),19)]+b.STROKES[2:]
_m=b.mark; 
def mark():                      # b.mark treats the first 6 strokes as digits; the count is unchanged
    return _m()
def put(im,cx=.28,cy=.41,w=.16,h=.064):
    S=3; W,H=im.size; l=mark().crop((40,20,965,872)).resize((round(w*W*S),round(h*H*S)),Image.LANCZOS)
    big=im.convert('RGB').resize((W*S,H*S),Image.BICUBIC); m=Image.new('L',big.size,0); m.paste(l,(round((cx-w/2)*W*S),round((cy-h/2)*H*S)))
    m=m.point(lambda v:min(255,int(v*1.25)))
    ink=ImageChops.multiply(big,Image.new('RGB',big.size,(214,30,38))); big.paste(ink,(0,0),m); return big.resize((W,H),Image.LANCZOS)
if __name__=='__main__':
    im=put(Image.open('../refs/s3/desk-frame1.png')); im.save('/private/tmp/claude-501/s/456546152358/scratchpad/m.png'); im.crop((80,560,480,860)).resize((1200,900),3).save('/private/tmp/claude-501/s/456546152358/scratchpad/m2.png')
