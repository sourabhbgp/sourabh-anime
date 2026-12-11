# judge.py <clip>: sharpness of every upscaled drawing against the board picture, drawing-to-drawing change, side-by-side stills
import sys,cv2,glob,numpy as np
c=sys.argv[1]; pic=cv2.imread(f'in/{c}.png'); pic=cv2.resize(pic,(1080,1920),interpolation=cv2.INTER_LANCZOS4)
fs=[cv2.resize(cv2.imread(f),(1080,1920),interpolation=cv2.INTER_AREA) for f in sorted(glob.glob(f'work/{c}/b/*.png'))]
g=lambda a:cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)
lap=lambda a:np.abs(cv2.Laplacian(g(cv2.GaussianBlur(a,(0,0),.7)),cv2.CV_32F)).mean()
print(c,len(fs),'picture sharp %.2f'%lap(pic))
print('sharp',' '.join('%.2f'%lap(f) for f in fs))
print('change',' '.join('%.1f'%np.abs(g(a)-g(b)).mean() for a,b in zip(fs,fs[1:])))
print('mean rgb vs picture',' '.join('%.1f'%np.abs(f.mean((0,1))-pic.mean((0,1))).max() for f in fs))
n=len(fs); idx=[n//4,n//2,3*n//4,n-1]
cv2.imwrite(f'work/{c}-side.jpg',np.hstack([pic]+[fs[i] for i in idx]),[1,92])
print('side',idx)
