"""'100 din pehle' rests 0.40 s longer. The camera of round 7 (video/s1r7/workG) runs its frames 160 to 183 in 35 steps instead of 23: a soft slowing down and up again, never still. The sheet still starts at 184.
rest.py CACHE k n : the new frames i = 1..34 (every n-th, from k) as CACHE/%04d.png. Run from the reel folder with ../../.venv-parler/bin/python. Changes nothing in s1r7."""
import sys,os,numpy as np,cv2; cv2.setNumThreads(2)
A,B,N=160.,183.,35
def tmap():
    x=np.linspace(0,1,3501); e=.38; w=np.clip(np.minimum(x,1-x)/e,0,1); w=w*w*(3-2*w); k=(1-(B-A)/N)/np.trapezoid(w,x); s=1-k*w; c=np.concatenate([[0],np.cumsum((s[1:]+s[:-1])/2*np.diff(x))])*N
    return [A+float(np.interp(i/N,x,c)) for i in range(N+1)],s.min()
if __name__=="__main__":
    T,m=tmap()
    if sys.argv[1]=="plan": print("slowest %.2f of the old speed"%m,[round(t,2) for t in T]); sys.exit()
    out,k,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); os.makedirs(out,exist_ok=True); sys.argv=["x"]; sys.path.insert(0,"video/s1r7/workG"); import glide as g; from final import Final; S=Final()
    J=[(i,T[i]) for i in range(0,N+1)][k::n]                          # 0 and 35 = old frames 160 and 183, only to compare
    for i,t in J: cv2.imwrite(f"{out}/{i:04d}.png",np.clip(g.render(S,t),0,255).round().astype(np.uint8)); print(i,round(t,2),flush=True)
