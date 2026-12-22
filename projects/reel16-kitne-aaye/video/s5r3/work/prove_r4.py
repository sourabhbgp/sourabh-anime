"""prove_r4.py CACHE_R3 CACHE_R4 : which source pictures and which decoded mp4 frames differ between r3 and r4; the sound streams"""
import sys,cv2,numpy as np,subprocess
from concurrent.futures import ThreadPoolExecutor
A,B=sys.argv[1:3]; V='video/s5r3/S5-r%d.mp4'; cv2.setNumThreads(1)
def runs(L):
    o=[]
    for f in L:
        if o and f==o[-1][1]+1: o[-1][1]=f
        else: o.append([f,f])
    return o
with ThreadPoolExecutor(4) as p: s=list(p.map(lambda f:np.array_equal(cv2.imread(f'{A}/{f:04d}.png'),cv2.imread(f'{B}/{f:04d}.png')),range(612)))
print('source pictures that differ:',runs([f for f in range(612) if not s[f]]),'same:',sum(s))
a,b=cv2.VideoCapture(V%3),cv2.VideoCapture(V%4); D=[];q=[];r3=[]
for f in range(612):
    x,y=a.read()[1],b.read()[1]
    if not np.array_equal(x,y): D.append(f); s[f] and q.append((round(cv2.PSNR(x,y),1),f))
    if f%6==0 and s[f]: r3.append(cv2.PSNR(x,cv2.imread(f'{A}/{f:04d}.png')))
print('decoded frames that differ:',runs(D),'| same picture but other compression: lowest dB',min(q) if q else None,'| r3 file against these pictures: lowest dB',round(min(r3),1),'| more frames after 612:',b.read()[0])
h=lambda n:subprocess.run(['ffmpeg','-v','error','-i',(V%n).replace('.mp4','-sound.mp4'),'-map','0:a','-c','copy','-f','md5','-'],capture_output=True,text=True).stdout.strip(); print('sound stream',h(3)==h(4),h(4))
