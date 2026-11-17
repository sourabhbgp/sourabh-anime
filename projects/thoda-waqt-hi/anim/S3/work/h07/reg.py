# register each edit (1254 sq, crop of 07b at (0,560,940,1500) upscaled) back onto the 07b crop; save reg/<id>.png (940 sq) + diff maps
import cv2, numpy as np, glob, os, json
K=cv2.imread('key-crop.png').astype(np.float32)
Kg=cv2.cvtColor(K,cv2.COLOR_BGR2GRAY)
static=np.zeros(Kg.shape,np.uint8); static[:370,:]=255   # heads + background (never edited)
os.makedirs('reg',exist_ok=True); info={}
for f in sorted(glob.glob('edits/*.png')):
    fid=os.path.basename(f)[:-4]
    E=cv2.resize(cv2.imread(f),(940,940),interpolation=cv2.INTER_AREA).astype(np.float32)
    Eg=cv2.cvtColor(E,cv2.COLOR_BGR2GRAY)
    W=np.eye(2,3,dtype=np.float32)
    try:
        cc,W=cv2.findTransformECC(Kg,Eg,W,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,200,1e-6),static,5)
    except cv2.error as e: cc=-1
    R=cv2.warpAffine(E,W,(940,940),flags=cv2.INTER_LINEAR+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    cv2.imwrite(f'reg/{fid}.png',R)
    d=cv2.GaussianBlur(np.abs(R-K).mean(axis=2),(0,0),3)
    np.save(f'reg/{fid}-diff.npy',d)
    info[fid]=dict(cc=float(cc),W=W.round(4).tolist(),static_diff=float(d[:370].mean()))
    print(fid,info[fid])
json.dump(info,open('reg/info.json','w'),indent=1)
