"""Frame strips around each sound onset: 14 frames (onset frame -6 .. +7), the onset frame boxed red."""
import cv2, numpy as np, os
P='/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi'; O=f'{P}/render/new1-qa/sound/strips'; os.makedirs(O,exist_ok=True)
EV=[('S1-pat1',5.714),('S1-pat2',6.314),('S1-pat3',6.984),('S1-pat4',7.714),('S1-button',16.05),('S1-latch',21.258),('S1-door',21.438),('S1-lone1',23.296),('S1-lone2',25.404),('S1-lone3',26.5),
    ('S4-tick',34.3),('S4-clank',34.6),('S4-press1',39.6),('S4-rel1',39.92),('S4-press2',41.0),('S4-rel2',41.45),('S4-cord',42.52),('S4-heel',45.864),('S4-tablet',50.55),('S4-sw1',51.674),('S4-sw2',52.364),
    ('S5-latch',67.068),('S5-step1',67.562),('S5-step2',68.202),('S5-step3',68.842),('S5-step5',70.122),('S5-thud',71.742),('S5-torch',72.175),('S5-plastic',73.925),('S5-s10',76.675),('S5-nostep',77.317)]
need={}
for nm,t in EV:
    c=int(t*30+1e-6)  # frame showing at the onset
    for f in range(c-6,c+8): need.setdefault(f,[]).append(nm)
cap=cv2.VideoCapture(f'{P}/render/film-NEW1.mp4'); frames={}; i=0; mx=max(need)
while i<=mx:
    ok,im=cap.read()
    if not ok: break
    if i in need: frames[i]=cv2.resize(im,(216,384),interpolation=cv2.INTER_AREA)
    i+=1
for nm,t in EV:
    c=int(t*30+1e-6); tiles=[]
    for f in range(c-6,c+8):
        im=frames[f].copy(); cv2.rectangle(im,(0,0),(110,34),(0,0,0),-1); cv2.putText(im,str(f),(6,26),cv2.FONT_HERSHEY_SIMPLEX,0.8,(0,255,255),2)
        if f==c: cv2.rectangle(im,(1,1),(214,382),(0,0,255),4)
        tiles.append(im)
    rows=[np.hstack(tiles[:7]),np.hstack(tiles[7:])]; out=np.vstack(rows)
    cv2.putText(out,f'{nm} sound onset {t:.3f}s = frame {t*30:.1f}',(240,380),cv2.FONT_HERSHEY_SIMPLEX,0.6,(255,255,255),2)
    cv2.imwrite(f'{O}/{nm}.png',out)
print('ok',len(EV))
