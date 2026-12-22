"""Pictures 1 and 3 of scene 5 r3, from the hook's own build (video/hook-push/work/build.py): frames 0-68 as they are; its shot of the hand with this scene's times."""
import importlib.util,numpy as np,cv2
q=importlib.util.spec_from_file_location('hk','video/hook-push/work/build.py'); hk=importlib.util.module_from_spec(q); q.loader.exec_module(hk); cel,W,H=hk.cel,hk.W,hk.H
def hand(f):
    i=f-102; o=cel('6-hand' if f<128 else '6' if f<130 else '6-her').copy()                      # 4.30 his eyes leave the hand
    if f<105 or f>=128: q=cel('6-M')[...,None]/255; o=o*(1-q)+cel('6-mouth')*q                      # his breath 3.50 to 4.25
    hm=cel('6-hm')[...,None]/255; ring=cv2.dilate(hm[...,0],np.ones((3,3)))[...,None]; u=o*(1-ring)+cel('6-under')*ring
    M=np.float32([[1,0,1.35*hk.S[i]],[0,1,.9*hk.S2[i]]]); a=cv2.warpAffine(hm,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[...,None]; h=cv2.warpAffine(cel('6'),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return hk.cam(u*(1-a)+h*a,1.003+.016*i/33,.5,.45).clip(0,255).round().astype(np.uint8)
def frame(f): return hk.frame(f) if f<69 else hand(f)
