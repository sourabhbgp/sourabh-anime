"""Scene 4 r6 = r5 (../../s4r5/work/build.py) with one change: frames 228 to 266, his look up at Mummy: 3q's eyes (3u), lips part (3v), no white under the irises.
build.py CACHE_R5 CACHE_R6 : makes the changed frames, links the other pictures from r5's cache. TIMING of all else: ../../s4r5/TIMING.md"""
import sys,os; sys.path.insert(0,'video/s4r5/work'); import importlib.util as iu, cv2
q=iu.spec_from_file_location('r5','video/s4r5/work/build.py'); r5=iu.module_from_spec(q); q.loader.exec_module(r5); b=r5.b; old=b.S; N='video/s4r6/work/mid/'; K={}
def S(n):
    p=N+n+'.png'
    if n not in K and os.path.exists(p): K[n]=cv2.imread(p)
    return K[n] if n in K else old(n)
b.S=r5.S=S
r5.E3=[(195,'3b'),(197,'3a'),(228,'3a-3u-30'),(230,'3a-3u-70c'),(232,'3u'),(241,'3u-3v-50'),(243,'3v'),(263,'3v-3o-25'),(265,'3v-3o-75'),(267,'3o')]+[e for e in r5.E3 if e[0]>267]
CH=range(228,267); frame=r5.frame
if __name__=='__main__':
    A,B=sys.argv[1:3]; os.makedirs(B)
    for f in range(696):
        if f in CH: cv2.imwrite(f'{B}/{f:04d}.png',frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
        else: os.link(f'{A}/{f:04d}.png',f'{B}/{f:04d}.png')
    for f in (100,215,227,267,300,480,690): assert (frame(f)==cv2.imread(f'{A}/{f:04d}.png')).all(),f       # r5's cache is what r5's code makes
    print('ok')
