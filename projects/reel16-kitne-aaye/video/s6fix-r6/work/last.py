"""S6-4b-r3 with the new mouth: video/s6last/work/build_r3.py, only the drawing D is painted over (mouth.py). OLD=1 in the environment = unchanged, for the proof."""
import sys,os; sys.path[:0]=['video/s6fix-r6/work','video/s6last/work']; import cv2,numpy as np,build_r3 as B
from functools import lru_cache; from mouth import paint
_D=B.D
if not os.environ.get('OLD'):
    @lru_cache(1)
    def D(): return paint(_D(),B.BX,B.BY)
    B.D=D
if __name__=='__main__':
    m,C=sys.argv[1:3]
    if m=='frames':
        os.makedirs(C,exist_ok=True)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',B.frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
