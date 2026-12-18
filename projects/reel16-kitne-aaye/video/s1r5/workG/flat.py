import sys; sys.path.insert(0,'video/s1r5/workG'); from glide import *
A=np.load('video/hook/work/H2-layers.npz'); P2=np.clip(A['plate'],0,255).astype(np.uint8)
def pic2w(x0): k=31/941; return np.array([[k,0,x0],[0,-k,Y1],[0,0,1.]])
if __name__=='__main__':
    M=np.linalg.inv(pic2w(-17.5))@N2W; m=np.zeros((1672,941),np.uint8); m[862:]=255
    S=4; Sc=np.diag([1.,1,1]); w=cv2.warpPerspective(P2,M,(941,1672),flags=cv2.INTER_AREA); a=cv2.warpPerspective(m,M,(941,1672),flags=cv2.INTER_LINEAR)
    a=(a>250); out=np.full((1672,941,3),(67,84,120),np.uint8); out[a]=w[a]; cv2.imwrite('video/s1r5/workG/in/flat-hook.png',out); print(a.mean())
