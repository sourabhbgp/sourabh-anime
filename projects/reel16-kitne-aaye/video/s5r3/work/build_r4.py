"""Scene 5 r4 = r3 (build.py) with two changes: his picture 2 starts at frame 67 (r3: 69), and picture 5 (231-305) is cropped 1.15 > 1.28. build_r4.py CACHE_R3 CACHE_R4 : makes the 77 changed frames, takes the other 535 pictures from r3."""
import sys,os,shutil; sys.path.insert(0,'video/s5r3/work'); import build as b,cv2
CH=[67,68]+list(range(231,306)); CX,CY=.685,.64
def frame(f,out=(1080,1920)):
    if f in (67,68): P,z,cx,cy=b.SH[1]; return b.shoot(b.S('n1-half'),max(1.0,1.0007+(z-1.0007)*(f-69)/32),cx,cy,out)      # the same push, begun two frames earlier
    if 231<=f<306: return b.shoot(b.S(b.pick(b.POSEE,f)),1.15+.13*(f-231)/74,CX,CY,out)
    return b.frame(f,out)
if __name__=='__main__':
    A,B=sys.argv[1:3]; os.makedirs(B)
    for f in range(612):
        if f in CH: cv2.imwrite(f'{B}/{f:04d}.png',frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
        else: shutil.copyfile(f'{A}/{f:04d}.png',f'{B}/{f:04d}.png')
