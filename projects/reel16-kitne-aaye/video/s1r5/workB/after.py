"""Checks on the finished files, and strip-B.jpg"""
import subprocess,cv2,numpy as np,sys; T=sys.argv[1]
def rd(p):
    q=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=pc:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp,format=bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE).stdout; return np.frombuffer(q,np.uint8).reshape(-1,1920,1080,3)
A,B=rd('video/s1r5/S1-04-r5.mp4'),rd('video/s1r5/S1-05-r5.mp4'); V={495+i:A[i] for i in range(72)}; V.update({567+i:B[i] for i in range(49)})
r=rd('video/s1r2/shots/S1-05-r4.mp4'); e=[np.abs(V[f].astype(int)-r[f-30-529]) for f in range(588,616)]; print('588..615 file against r4 file: mean %.2f, p99.9 %.0f'%(np.mean([x.mean() for x in e]),max(np.percentile(x,99.9) for x in e)))
j=[(f,float(np.abs(V[f].astype(int)-V[f-1]).mean())) for f in range(496,616)]; print('frame changes over 1.0:',[(f,round(v,1)) for f,v in j if v>1.0]); print('smallest change %.3f at %d (0 = frozen)'%(min(v for _,v in j),min(j,key=lambda q:q[1])[0]))
small=lambda f,h:cv2.resize(V[f],(int(h*9/16),h),interpolation=cv2.INTER_AREA)
def lab(i,t): i=i.copy(); cv2.putText(i,t,(6,20),0,.55,(0,0,0),4,cv2.LINE_AA); cv2.putText(i,t,(6,20),0,.55,(255,255,255),1,cv2.LINE_AA); return i
def sheet(fs,n,h,p,q=90):
    I=[lab(small(f,h),str(f)) for f in fs]; I+=[I[0]*0+255]*(-len(I)%n); cv2.imwrite(p,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[1,q])
sheet([495,500,501,510,519,530,536,537,540,543,552,560,561,566,567,573,574,577,578,581,582,584,585,586,587,588,596,615],7,640,'video/s1r5/strip-B.jpg'); sheet(range(495,567,4),9,400,T+'/w1.png'); sheet(list(range(561,600,2)),10,400,T+'/w2.png')
