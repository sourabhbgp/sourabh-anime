"""Checks on the finished r7 files and strip-B.jpg. after.py <scratch folder>"""
import subprocess,cv2,numpy as np,sys; T=sys.argv[1]+'/'
def rd(p,h=960):
    w=h*9//16; q=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'scale={w}:{h}:in_color_matrix=bt709:in_range=tv:out_range=pc:flags=area,format=bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE).stdout; return np.frombuffer(q,np.uint8).reshape(-1,h,w,3)
V={}; N={}
for n,a in (('04',471),('05h',592),('07',763)):
    v=rd(f'video/s1r7/S1-{n}-r7.mp4'); o=rd(f'video/s1r6/S1-{n}-r6.mp4'); print(n,'frames',len(v),'r6',len(o)); V.update({(n,a+i):v[i] for i in range(len(v))}); V.update({(n+'o',a+i):o[i] for i in range(len(o))})
    m=[float(np.abs(v[i].astype(int)-v[i-1]).mean()) for i in range(1,len(v))]; print('  smallest change %.3f at %d; identical pairs %d; over 1.5:'%(min(m),a+1+int(np.argmin(m)),sum(x==0 for x in m)),[(a+1+i,round(x,1)) for i,x in enumerate(m) if x>1.5])
    d=[np.abs(v[i].astype(int)-o[i]).max(2) for i in range(len(v))]; print('  frames that differ from r6 (more than 14 somewhere on 50 px):',[a+i for i,x in enumerate(d) if (x>14).sum()>50])
v5=rd('video/s1r6/S1-05-r6.mp4'); V.update({('05',543+i):v5[i] for i in range(len(v5))}); v6=rd('video/s1r2/shots/S1-06.mp4'); V[('06',770)]=v6[101]
lab=lambda i,t:cv2.putText(cv2.putText(i.copy(),t,(6,22),0,.6,(0,0,0),4,16),t,(6,22),0,.6,(255,255,255),1,16)
def sheet(L,n,h,p):
    I=[lab(cv2.resize(V[k],(h*9//16,h),interpolation=cv2.INTER_AREA),f'{k[0]} {k[1]}') for k in L]; I+=[I[0]*0+255]*(-len(I)%n); cv2.imwrite(p,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[1,90])
k=lambda n,fs:[(n,f) for f in fs]
sheet(k('04',[471,477,478,481,483])+k('05h',[592,594,596,600,604,605,606,607,608,609,611,612,615,633,639,660])+k('07',[771,775,779,782,786,791,799,820,856,857,860,864,893]),9,480,'video/s1r7/strip-B.jpg')
sheet(k('05h',range(592,620)),10,420,T+'run.png'); sheet([('04',542),('05',543),('05',591),('05h',592),('05h',668),('06',770),('07',771)],7,640,T+'cuts.png')
