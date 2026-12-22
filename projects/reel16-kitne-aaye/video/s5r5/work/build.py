"""Scene 5 r5 = r4 (../../s5r3/work/build_r4.py) with two changes: 67-101 the desk without grains; 231-305 he is in the middle of cleaning up (prep.py), cropped 1.12 > 1.22 so that the plate stays left of the last 10 %.
build.py CACHE_R4 CACHE_R5 : makes the 110 changed frames, links the other 502 pictures from r4's cache."""
import sys,os; sys.path.insert(0,'video/s5r3/work'); import build as b,build_r4 as r4,cv2
old=b.S; N='video/s5r5/work/mid/'; K={}
def S(n):
    if n not in K and os.path.exists(N+n+'.png'): K[n]=cv2.imread(N+n+'.png')
    return K[n] if n in K else old(n)
b.S=S; CH=[*range(67,102),*range(231,306)]; Z0,Z1,CX,CY=1.12,1.22,.90,.80
def frame(f,out=(1080,1920)):
    if 231<=f<306: return b.shoot(S(b.pick(b.POSEE,f)),Z0+(Z1-Z0)*(f-231)/74,CX,CY,out)
    return r4.frame(f,out)
if __name__=='__main__':
    A,B=sys.argv[1:3]; os.makedirs(B)
    for f in range(612):
        if f in CH: cv2.imwrite(f'{B}/{f:04d}.png',frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
        else: os.link(f'{A}/{f:04d}.png',f'{B}/{f:04d}.png')
    for f in (10,66,102,134,160,230,306,400,611): assert (frame(f)==cv2.imread(f'{A}/{f:04d}.png')).all(),f        # r4's cache is what r4's code makes
    print('ok')
