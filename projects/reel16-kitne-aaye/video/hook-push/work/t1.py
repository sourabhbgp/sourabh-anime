import sys; sys.path.insert(0,'video/hook-push/work'); from reg import *
S='/private/tmp/claude-501/s/809866425157/scratchpad/'
def L(n):
    im=cv2.imread(P+n+'.png'); return cv2.resize(im,(941,1672),interpolation=cv2.INTER_CUBIC).astype(np.float32) if im.shape[:2]!=(1672,941) else im.astype(np.float32)
f1=L('f1-a'); st=np.zeros((1672,941),bool); st[200:700,440:900]=1; st[1100:,480:]=1; st[1050:,:420]=1; st[560:640,280:440]=1
r=[]
for n in ['anim/room-a','anim/a1-a','anim/a15-a','anim/a2-a','anim/a25-a','anim/a3-b','anim/b1-a','f2p','anim/b4-a','anim/b5-a','f2c-r5','anim/b6-a']:
    im,i=align(L(n),f1,st); im=tone(im,f1); print(n,i); d=np.abs(im-f1).max(2); r.append(cv2.resize((d*3).clip(0,255).astype(np.uint8)[340:],None,fx=.35,fy=.35))
cv2.imwrite(S+'diff.png',np.vstack([np.hstack(r[:6]),np.hstack(r[6:])]))
