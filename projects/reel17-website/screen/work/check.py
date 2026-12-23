"""Checks: length, loop, film rectangle against the film itself, stills on a phone-size dark room."""
import subprocess,numpy as np
from PIL import Image
W,H=3840,2090
def fr(n):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,(n-.5)/30):.4f}','-i','../screen.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(H,W,3)
from concurrent.futures import ThreadPoolExecutor
ns=[0,30,60,101,102,110,318,319,325,350,360,371,372,392,412,440,500,600,653,654,660,674,675,683]
F=dict(zip(ns,ThreadPoolExecutor(4).map(fr,ns)))
d=lambda a,b:float(np.abs(F[a].astype(int)-F[b]).mean())
print('stop 101>102 %.2f  102>110 (still but button) %.3f  110>318 (still) %.3f  318>319 (opens) %.2f'%(d(101,102),d(102,110),d(110,318),d(318,319)))
print('home moves 325>350 %.3f 350>360 %.3f 360>371 %.3f; page rest 500>600 %.3f; 674>675 tap %.3f; 675>683 %.3f'%(d(325,350),d(350,360),d(360,371),d(500,600),d(674,675),d(675,683)))
for n,film in [(0,17),(30,47),(60,77),(110,119),(674,17),(683,17)]:
    x,y,w,h=1524,60,792,1408
    a=F[n][y:y+h,x:x+w].astype(int);b=np.asarray(Image.open(f'film/{film:04d}.jpg').convert('RGB').resize((w,h),Image.LANCZOS)).astype(int)
    print('frame',n,'= film frame',film,'mean difference %.2f'%np.abs(a-b).mean())
a=np.asarray(Image.open('../address.png'));ys,xs=np.where((a[...,3]>250)&(a[...,:3].min(2)>250));print('address letters x',xs.min(),xs.max(),'y',ys.min(),ys.max())
room=Image.open('../../board/frames/S0-room.png').convert('RGB').resize((1080,1919),Image.LANCZOS);k=1080/941
box=[round(v*k) for v in (28,571,423,786)];out=[]
for n in (60,350,392,412,440,600):
    r=room.copy();r.paste(Image.fromarray(F[n]).resize((box[2]-box[0],box[3]-box[1]),Image.LANCZOS),box[:2])
    if n==600:r.paste(Image.open('../address.png').convert('RGB').crop((0,0,1080,1919)),(0,0),Image.open('../address.png').getchannel('A').crop((0,0,1080,1919)))
    out.append(r)
print('screen on the 1080 frame',box)
s=Image.new('RGB',(390*3,420*2))
for i,r in enumerate(out): s.paste(r.resize((390,693),Image.LANCZOS).crop((0,0,390,420)),(390*(i%3),420*(i//3)))
s.save('../stills/phone-test.png')
out[-1].save('../stills/address-on-room.png')
