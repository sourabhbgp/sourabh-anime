"""python states.py <shot>: every patch pasted on the key, face crop at 1:1 of the film size -> <shot>/states.png"""
import sys; sys.path.insert(0,'.')
import s2lib; from s2lib import *
sh=sys.argv[1]; box=[int(v*S) for v in eval(sys.argv[2])]; size=int(sys.argv[3]) if len(sys.argv)>3 else 500
s2lib.Shot.render=lambda s,*a,**k: globals().__setitem__('SS',s)
g={}; exec(open(f'{sh}/build.py').read(),g); s=SS
ONLY=sys.argv[4].split(',') if len(sys.argv)>4 else [n for n in s.p]
ims=[s.comp([])]+[s.comp(n.split('+')) for n in ONLY]
cs=[cv2.resize(i[box[1]:box[3],box[0]:box[2]],(size,int(size*(box[3]-box[1])/(box[2]-box[0]))),interpolation=cv2.INTER_AREA) for i in ims]
while len(cs)%4: cs.append(np.zeros_like(cs[0]))
cv2.imwrite(f'{sh}/states.png',np.vstack([np.hstack(cs[i:i+4]) for i in range(0,len(cs),4)]))
