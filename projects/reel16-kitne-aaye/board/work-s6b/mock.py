"""mock.py: rough composition of both door pictures from the approved sheet's pieces, placed by the percent table. -> mock-night.png, mock-day.png"""
import numpy as np, cv2
from PIL import Image, ImageDraw
R='../refs/s6/'; W,H=941,1672
def cut(n):
    a=np.asarray(Image.open(R+n).convert('RGB')).copy(); h,w=a.shape[:2]; m=np.zeros((h+2,w+2),np.uint8)
    for p in [(5,5),(w-5,5),(w-5,h//2),(w-5,h-5),(3,h//2)]: cv2.floodFill(a.copy(),m,p,0,(7,)*3,(7,)*3,4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    al=255-m[1:-1,1:-1]; al=cv2.morphologyEx(al,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); return np.dstack([a,al])
def piece(a,poly):
    m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(poly)],255); b=a.copy(); b[...,3]=np.minimum(b[...,3],m); return b
def without(a,poly):
    m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(poly)],255); b=a.copy(); b[m>0,3]=0; return b
B=cut('papa-b-t1.png'); D=cut('papa-d-F.png'); C_=cut('papa-c-F.png')
SK=(247,164,104); SL=(168,176,204); INK=(20,16,20)
def build(plate,eye,head,parts,out):
    im=Image.open(plate).convert('RGB'); s=head*W/350; T=lambda x,y:((x-410)*s+eye[0]*W,(y-300)*s+eye[1]*H)
    def put(a,dx=0,dy=0,rot=0,c=(0,0)):                              # dx, dy in sheet units
        M=cv2.getRotationMatrix2D(c,rot,s); q=T(*c); M[0,2]+=q[0]+dx*s-c[0]; M[1,2]+=q[1]+dy*s-c[1]
        pm=a.astype(np.float32); pm[...,:3]*=pm[...,3:]/255; w=cv2.warpAffine(pm,M,(W,H),flags=cv2.INTER_AREA); b=np.asarray(im).astype(np.float32); r=w[...,:3]+b*(1-w[...,3:]/255); im.paste(Image.fromarray(np.clip(r,0,255).astype(np.uint8)))
    def quad(P,c): d=ImageDraw.Draw(im); q=[T(*p) for p in P]; d.polygon(q,fill=c); d.line(q+[q[0]],fill=INK,width=3)
    parts(put,quad); im.save(out)
FARM=[(338,600),(440,540),(640,360),(720,360),(720,520),(540,700),(500,790),(362,790)]; HAND_B=[(325,890),(390,890),(450,760),(600,760),(610,970),(325,985)]
body=without(without(B,FARM),HAND_B); farB=piece(B,FARM); ballB=piece(B,HAND_B)
def night(put,quad):
    quad([(300,560),(520,600),(560,690),(360,770)],SL); quad([(300,560),(560,620),(620,720),(360,770)],SL); put(farB,205,85); put(body); quad([(60,860),(300,900),(520,980),(520,1080),(260,1040)],SL); put(ballB,210,170)
def day(put,quad):
    farC=piece(C_,[(415,560),(740,500),(760,660),(440,700)]); quad([(300,560),(430,640),(430,740),(360,740)],SL); put(farC,10,50); put(body); quad([(60,860),(300,880),(520,960),(520,1040),(260,1040)],SL); palm=piece(D,[(455,840),(720,840),(720,940),(455,940)]); put(palm,70,110); put(piece(D,[(480,600),(640,600),(640,760),(480,760)]),115,215)
if __name__=='__main__':
    build('plates/night.png',(.34,.22),.26,night,'mock-night.png'); build('plates/day.png',(.36,.24),.203,day,'mock-day.png')
    o=Image.new('RGB',(1902,1672)); o.paste(Image.open('mock-night.png'),(0,0)); o.paste(Image.open('mock-day.png'),(961,0)); o.save('/private/tmp/claude-501/s/702078665007/scratchpad/m.png')
