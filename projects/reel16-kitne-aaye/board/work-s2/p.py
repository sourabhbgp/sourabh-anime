s=open('comp01.py').read()
s=s.replace("hb=B0.copy(); hb[:,:,3]*=hm;","""sk=((B0[:,:,2]>190)&(B0[:,:,1]>110)&(B0[:,:,3]>200)).astype(np.uint8); sk=cv2.dilate(cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
band=np.zeros((H,W),bool); band[TE-4:1252,195:775]=1; hm=np.where(band,sk,hm).astype(np.uint8); hm[1252:,195:775]=1   # beside the saree only skin and its ink line
hb=B0.copy(); hb[:,:,3]*=hm;""")
open('comp01.py','w').write(s)
