"""prove.py CACHE_OLD CACHE_NEW OLD.mp4 NEW.mp4 OLDSOUND NEWSOUND : source pictures and decoded frames that differ, sound streams, flashes"""
import sys,cv2,numpy as np,subprocess,os
A,B,V,W,SA,SB=sys.argv[1:]; n=len([x for x in os.listdir(A) if x.endswith('.png')])
def runs(L):
    o=[]
    for f in L:
        if o and f==o[-1][1]+1: o[-1][1]=f
        else: o.append([f,f])
    return o
rb=lambda p:open(p,'rb').read(); dif=[f for f in range(n) if not os.path.samefile(f'{A}/{f:04d}.png',f'{B}/{f:04d}.png') and rb(f'{A}/{f:04d}.png')!=rb(f'{B}/{f:04d}.png')]
print(W,'| pictures',n,'| source pictures that differ:',runs(dif)); a,b=cv2.VideoCapture(V),cv2.VideoCapture(W); D=[];q=[];g=[]
for f in range(n):
    x,y=a.read()[1],b.read()[1]; g.append(float(y.mean()))
    if not np.array_equal(x,y): D.append(f); f in dif or q.append((round(cv2.PSNR(x,y),1),f))
print('decoded frames that differ:',runs(D)[:12],'| same picture, new compression: lowest dB',min(q) if q else None,'| extra frames:',b.read()[0],'| biggest brightness step inside changed part',max((round(abs(g[f]-g[f-1]),2),f) for f in dif))
h=lambda p:subprocess.run(['ffmpeg','-v','error','-i',p,'-map','0:a','-c','copy','-f','md5','-'],capture_output=True,text=True).stdout.strip(); print('sound stream the same:',h(SA)==h(SB))
