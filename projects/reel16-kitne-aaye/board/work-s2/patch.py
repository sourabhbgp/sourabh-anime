s=open('plate01.py').read()
s=s.replace("room=cv2.GaussianBlur(room,(0,0),5.5)","room[1178:1216]=room[1150:1151]; room=cv2.GaussianBlur(room,(0,0),5.5)")
s=s.replace("L[1216:]=im[1216:]\n","L[1216:]=im[1216:]\nyr=y0+int((592-180)*s)\nbody=L[yr-2:1216].copy(); ok=np.zeros((1216-yr+2,W),bool); ok[:,120:910]=1; col=np.zeros_like(body); col[:,:430]=(35,160,235); col[:,430:640]=(95,150,215); col[:,640:]=(100,75,135); body[ok]=col[ok]; L[yr-2:1216]=body\nfor hx in (300,690): cv2.ellipse(L,(hx,1180),(95,70),0,0,360,(95,160,235),-1); cv2.ellipse(L,(hx,1180),(95,70),0,0,360,(20,20,20),4)\n",1)
open('plate01.py','w').write(s)
