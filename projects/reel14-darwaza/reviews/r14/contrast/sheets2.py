"""v2 proposal: Lab-L levels only (chroma untouched), black from the line art (p0.3), white from p99.7.
Only shots outside tolerance are touched. Writes before.png / after-proposed.png / proposed-levels.json."""
import cv2, json, numpy as np
from PIL import Image, ImageDraw, ImageFont
shots=json.load(open('shots.json'))
cap=cv2.VideoCapture('../../../video/r13/darwaza-r13.mp4')
DIM_SCENES={'S1 hook','S6','S7','S8','S10'}   # dusk / night, present day
DIM_IDS={'43-s8-3','27-s5-2','28-s5-3'}
TRANS={'05-s2','07-s2','23-s4-1b','39-v7c-as-built','65-s10-13'}   # bloom transition; wall/sky inserts with no dark line art (black point not measurable)
BK=12.0; WH_DAY=242.0; WH_DIM=222.0; TOL_B=12; TOL_W=18
def L_of(rgb8): return cv2.cvtColor(rgb8,cv2.COLOR_RGB2LAB)[...,0].astype(np.float32)
TW,TH,LAB,COLS=200,356,30,10
rows=(len(shots)+COLS-1)//COLS
sheets={k:Image.new('RGB',(COLS*TW,rows*(TH+LAB)),(20,20,20)) for k in ('before','after')}
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',13)
log=[]
for i,s in enumerate(shots):
    # stats over 5 frames across the shot's middle
    fr_ids=np.linspace(s['fa']+(s['fe']-s['fa'])*0.25, s['fe']-1-(s['fe']-s['fa'])*0.25, 5).astype(int)
    Ls=[]
    for f in fr_ids:
        cap.set(cv2.CAP_PROP_POS_FRAMES,int(f)); ok,fr=cap.read(); Ls.append(L_of(cv2.resize(fr,(270,480))[...,::-1].copy()))
    Lall=np.concatenate([x.ravel() for x in Ls])
    b0,w0,m0=np.percentile(Lall,0.3),np.percentile(Lall,99.7),float(Lall.mean())
    dim = s['scene'] in DIM_SCENES or s['id'] in DIM_IDS
    wt = WH_DIM if dim else WH_DAY
    touched = s['id'] not in TRANS and (b0-BK>TOL_B or abs(w0-wt)>TOL_W)   # lifted blacks or whites off; crushed line-art blacks are fine
    cap.set(cv2.CAP_PROP_POS_FRAMES,s['mid']); ok,fr=cap.read(); rgb8=fr[...,::-1].copy()
    lev=None; aft=rgb8
    if touched:
        ib,ob=(b0,BK) if b0-BK>TOL_B else (b0,b0)   # move only the end that is out; the other stays as is
        iw,ow=(w0,wt) if abs(w0-wt)>TOL_W else (w0,w0)
        x=np.arange(256,dtype=np.float32); u=np.clip((x-ib)/(iw-ib),0,1)
        hist=np.bincount(np.clip(Lall,0,255).astype(int),minlength=256).astype(np.float64)
        a,b=0.5,2.0
        for _ in range(40):                        # gamma keeps the shot's own mean (its mood)
            g=(a*b)**0.5; m=((ob+(ow-ob)*u**g)*hist).sum()/hist.sum()
            a,b=(g,b) if m>m0 else (a,g)
        lut=np.clip(ob+(ow-ob)*u**g,0,255).astype(np.uint8)
        lab=cv2.cvtColor(rgb8,cv2.COLOR_RGB2LAB); lab[...,0]=lut[lab[...,0]]
        aft=cv2.cvtColor(lab,cv2.COLOR_LAB2RGB)
        lev=dict(space='Lab L (OpenCV 0-255)',in_black=round(float(ib),1),in_white=round(float(iw),1),out_black=round(float(ob),1),out_white=round(float(ow),1),gamma=round(float(g),3))
    La=L_of(aft)
    log.append(dict(id=s['id'],scene=s['scene'],t0=round(s['t0'],2),t1=round(s['t1'],2),dim=dim,touched=bool(touched),
        before=dict(black=round(float(b0),1),white=round(float(w0),1),mean=round(m0,1)),
        after_mid=dict(black=round(float(np.percentile(La,0.3)),1),white=round(float(np.percentile(La,99.7)),1),mean=round(float(La.mean()),1)),levels=lev))
    for k,img in (('before',rgb8),('after',aft)):
        t=Image.fromarray(img).resize((TW,TH),Image.LANCZOS); x,y=(i%COLS)*TW,(i//COLS)*(TH+LAB)
        sheets[k].paste(t,(x,y+LAB)); d=ImageDraw.Draw(sheets[k])
        mk=' *' if (k=='after' and touched) else ''
        d.text((x+4,y+2),f"{s['t0']:.1f}s {s['scene']}",fill=(255,255,255),font=font)
        d.text((x+4,y+16),s['id']+mk,fill=(255,220,120) if mk else (200,200,200),font=font)
sheets['before'].save('before.png'); sheets['after'].save('after-proposed.png')
json.dump(log,open('proposed-levels.json','w'),indent=1)
for l in log:
    b,a=l['before'],l['after_mid']
    print(f"{l['id']:16}{l['scene']:10}{'DIM' if l['dim'] else '   '} {'*' if l['touched'] else ' '} blk {b['black']:5.0f}  wht {b['white']:5.0f}  mean {b['mean']:5.0f}   {('-> '+str(l['levels']['in_black'])+'/'+str(l['levels']['in_white'])+' g'+str(l['levels']['gamma'])) if l['levels'] else ''}")
