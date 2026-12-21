"""S4-2d > 2e again (round 2): unit.mid with the stiff head turn and the shoulder, back and cuff places of headfield.P2, so the shoulder travels instead of jumping."""
import sys; sys.path.insert(0,'video/s4r2/work'); import unit as u, headfield as hf
c={}
def field(A,B,mA,mB,**k):
    if not c: c['f'],_=hf.head(A,mA,B,mB,1555,hf.P2A,hf.S2); _,c['b']=hf.head(A,mA,B,mB,1555,hf.P2,hf.S2); return c['f']
    return c['b']
u.field=field; u.mid('2d','2e',[float(x) for x in sys.argv[1:]])
