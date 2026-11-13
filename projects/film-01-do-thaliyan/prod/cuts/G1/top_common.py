"""TOP camera (S1-03, S1-05, S1-16) shared facts, in TOP-N px (1672x941)."""
import sys; sys.path.insert(0,'prod/cuts/G1'); from g1lib import *
G='prod/cuts/G1/'
N=load('prod/masters/TOP-N.png')
STATIC=[(100,240,560,610),(200,20,1400,200),(0,790,1672,900),(100,640,520,780)]     # left mat (bare part), wall-foot floor, front edge, floor below his mat
PA=(950,365); PB=(678,500); PR=118            # plate A (hers), plate B (his): centres, radius incl. rim and contact shadow
def disc(c,r=PR,f=3): return shape('e',(c[0]-r,c[1]-r,c[0]+r,c[1]+r),f)
def state(src,discs):
    """the set master with plates pasted from one drawing through fixed discs: the plate for a cut"""
    X=prep(N,src,STATIC,src.split('/')[-1]); R=N.copy()
    for c in discs: R=mix(R,X,disc(c))
    return R,X
