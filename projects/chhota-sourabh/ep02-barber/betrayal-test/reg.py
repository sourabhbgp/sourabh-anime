"""Register each Codex drawing onto its locked plate (similarity transform, ORB on the whole frame, RANSAC)."""
import cv2, numpy as np, json, sys
B="../board/frames/"
PAIRS={"DA1":B+"S1-04Wr2.png","DA2":B+"S1-04Wr2.png","DA3":B+"S1-04Wr2.png","FA":B+"S1-04Wr2.png",
 "DB1":"draw/P2-clean-raw.png","DB2":"draw/P2-clean-raw.png","P2-clean":B+"S1-05r1.png","FB":B+"S1-05r1.png",
 "DC1":B+"S1-07r1.png","DC2":B+"S1-07r1.png","FC":B+"S1-07r1.png","FD":B+"S1-06r1.png","DB0":"x","DB3":"x","FA-happy":B+"S1-04Wr2.png","FB-happy":B+"S1-05r1.png","FB-stun":B+"S1-05r1.png","FD-up":B+"S1-06r1.png","FC-down":B+"S1-07r1.png"}
names=sys.argv[1:] or list(PAIRS)
out={}
for n in names:
    k=cv2.imread(PAIRS[n]); d=cv2.imread(f"draw/{n}-raw.png")
    if n in("DB1","DB2","DB0","DB3"): k=cv2.imread("reg/P2-clean.png") if __import__('os').path.exists("reg/P2-clean.png") else k
    g1,g2=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in (k,d)]
    orb=cv2.ORB_create(6000); a,da=orb.detectAndCompute(g1,None); b,db=orb.detectAndCompute(g2,None)
    m=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True).match(db,da)
    src=np.float32([b[x.queryIdx].pt for x in m]); dst=np.float32([a[x.trainIdx].pt for x in m])
    M,inl=cv2.estimateAffinePartial2D(src,dst,ransacReprojThreshold=2.0,maxIters=5000)
    w=cv2.warpAffine(d,M,(k.shape[1],k.shape[0]),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    cv2.imwrite(f"reg/{n}.png",w)
    s=float(np.hypot(M[0,0],M[1,0])); out[n]=dict(scale=round(s,4),tx=round(float(M[0,2]),1),ty=round(float(M[1,2]),1),inliers=int(inl.sum()))
    diff=np.abs(w.astype(int)-k.astype(int)).sum(2); out[n]["median_diff"]=float(np.median(diff))
    print(n,out[n])
