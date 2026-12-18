"""Full-size stills into out/s/. stills.py f f f ..."""
import sys; fs=[int(x) for x in sys.argv[1:]]; sys.path.insert(0,'video/s1r7/workG'); import os,cv2; from final import *
os.makedirs(G+'out/s',exist_ok=True); S=Final()
for f in fs: cv2.imwrite(G+f'out/s/{f}.png',np.clip(render(S,f),0,255).round().astype(np.uint8))
