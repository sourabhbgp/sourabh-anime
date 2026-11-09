import sys, subprocess, numpy as np, cv2
fr=[int(x) for x in sys.argv[1].split(',')]
p=subprocess.Popen(['ffmpeg','-v','error','-i','render/s78n-F.mp4','-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=full,format=bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE)
FS=1080*1920*3; i=0
while fr:
    b=p.stdout.read(FS)
    if i in fr:
        o=np.frombuffer(b,np.uint8).reshape(1920,1080,3).astype(np.float32); n=cv2.imread('build/s78n2/f%04d.png'%i).astype(np.float32)
        print(i, round(10*np.log10(255**2/max(((o-n)**2).mean(),1e-9)),2)); fr.remove(i)
    i+=1
p.kill()
