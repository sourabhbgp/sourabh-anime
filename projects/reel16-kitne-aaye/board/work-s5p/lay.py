import numpy as np
from PIL import Image, ImageDraw, ImageFilter
P='../work-hook-push/'; W5='../work-s5/'; O=(15,10,10); K=(250,184,141); Y=(250,220,130); Y2=(236,205,115); N=(60,48,52)
o=lambda f:Image.open(f).convert('RGB')
def limb(d,p,w,c): d.line(p,fill=O,width=w+8,joint='curve'); d.line(p,fill=c,width=w,joint='curve')
# ---- NEW 1: crop of push 2 (x 0..627, y 289..1404), girl, plate and hand out
i=o(P+'f2-r4.png'); src=i.copy(); d=ImageDraw.Draw(i)
arm=Image.new('L',i.size,0); ImageDraw.Draw(arm).polygon([(400,640),(494,680),(560,712),(640,758),(660,800),(560,772),(450,745),(400,800)],fill=255)
d.rectangle((566,317,838,912),fill=(248,190,146)); d.rectangle((566,912,838,935),fill=(170,110,100)); d.rectangle((566,935,838,1068),fill=(238,160,112))
leaf=src.crop((468,560,566,655)); i.paste(leaf,(468,800)); i.paste(leaf,(468,880)); i.paste(leaf,(468,965))
d.polygon([(290,884),(450,884),(507,897),(507,925),(455,1060),(330,1404),(0,1404),(0,1030),(60,1022),(255,1046),(306,920)],fill=(141,130,122))
d.polygon([(507,897),(507,940),(310,1404),(275,1404)],fill=(100,90,86),outline=O); d.polygon([(505,945),(505,1100),(462,1110),(462,1404),(314,1404)],fill=(140,74,32)); d.rectangle((464,1068,627,1404),fill=(44,40,104))
i.paste(src,(0,0),arm); i.paste(src.crop((0,880,306,1046)),(0,880))
d=ImageDraw.Draw(i); d.polygon([(306,920),(320,1000),(255,1050),(240,1046)],fill=(141,130,122))
for x,y in((452,925),(466,934),(440,942),(478,920),(462,952),(430,930)): d.ellipse((x,y,x+9,y+5),fill=(245,243,238),outline=(90,80,80))
i.crop((0,289,627,1404)).resize((941,1672),3).save('layout-1.png')
# ---- pictures 4: base with empty door, plate off the desk
b=o(W5+'film/S5-1b-2.png'); e=o(W5+'film/S5-1b-9.png')

bgr=lambda f:Image.merge("RGBA",(lambda c:(c[2],c[1],c[0],c[3]))(Image.open(W5+f).convert("RGBA").split()))
base=bgr("layers/s51b-base.png"); base.alpha_composite(bgr("layers/s51b-empty.png")); base=base.convert("RGB"); base.save("t-base.png")
desk=base.copy(); d=ImageDraw.Draw(desk); d.polygon([(0,1450),(120,1450),(240,1560),(235,1672),(0,1672)],fill=(146,136,124))
turn=bgr('layers/s51b-turn.png'); up=turn.crop((600,610,800,946))   # head, trunk, braid of the walking girl
def spill(i):
    s=o(P+'f4-r5.png'); a=np.asarray(s).astype(int); m=Image.new('L',s.size,0); q=ImageDraw.Draw(m)
    q.polygon([(190,1400),(290,1366),(400,1366),(660,1400),(660,1470),(560,1520),(545,1620),(370,1620),(360,1530),(230,1520),(230,1430)],fill=255); q.polygon([(560,1480),(640,1480),(735,1530),(725,1552),(640,1530),(560,1510)],fill=255); q.ellipse((10,1488,300,1568),fill=255)
    dom=(a[...,2]-a[...,0]>25)&(a.sum(-1)<330); m=np.where(dom,0,np.asarray(m)).astype(np.uint8)
    c=s.crop((0,1360,760,1625)); mm=Image.fromarray(m).crop((0,1360,760,1625)); w,h=440,250
    i.paste(c.resize((w,h),3),(500,1395),mm.resize((w,h),3))
l2=desk.copy(); spill(l2); d=ImageDraw.Draw(l2)
d.ellipse((600,1180,850,1226),fill=(150,100,95)); limb(d,[(735,1160),(800,1150),(845,1195)],54,Y); d.polygon([(835,1190),(880,1200),(878,1218),(825,1216)],fill=K,outline=O); d.ellipse((650,1100,800,1215),fill=Y2,outline=O,width=4)
u=up.rotate(0); l2.paste(u,(612,868),u); d=ImageDraw.Draw(l2); limb(d,[(668,1020),(636,1090),(632,1160)],34,Y2); d.ellipse((612,1162,656,1206),fill=(205,212,92),outline=O,width=4); d.ellipse((614,1150,652,1180),fill=K,outline=O,width=3); l2.paste(base.crop((560,960,617,1208)),(560,960)); l2.save('layout-2.png')
l3=desk.copy(); spill(l3); d=ImageDraw.Draw(l3); d.ellipse((600,1180,850,1226),fill=(150,100,95))
limb(d,[(700,1060),(770,1090),(765,1190)],54,Y); d.polygon([(745,1180),(790,1180),(800,1212),(738,1212)],fill=K,outline=O)
limb(d,[(695,1070),(672,1190),(640,1205)],58,Y2)
u=up.rotate(-18,resample=3,expand=True); l3.paste(u,(612,760),u); d=ImageDraw.Draw(l3); limb(d,[(765,960),(810,1080),(822,1175)],32,Y); d.ellipse((800,1165,850,1205),fill=K,outline=O,width=3); d.ellipse((622,1010,662,1050),fill=(205,212,92),outline=O,width=4); l3.save('layout-3.png')
# ---- NEW 4: room at 0.7 m
i=Image.new('RGB',(941,1672),(49,45,111)); d=ImageDraw.Draw(i); f4=o(P+'f4-r5.png'); d.rectangle((0,848,941,872),fill=(36,32,84)); d.rectangle((0,872,941,1672),fill=(44,40,106))
for z in np.arange(3,0.6,-.42): y=635+700/z; d.line((0,y,941,y),fill=(28,24,72),width=3)
for X in np.arange(-4,4,.42): d.line((470+1000*X/3,872,470+1000*X/.67,1672),fill=(28,24,72),width=3)
g=Image.new('L',i.size,0); ImageDraw.Draw(g).polygon([(583,872),(828,872),(800,1330),(330,1330)],fill=150); i.paste((232,150,96),(0,0),g.filter(ImageFilter.GaussianBlur(14))); d=ImageDraw.Draw(i)
door=f4.crop((198,490,618,1290)); q=ImageDraw.Draw(door); q.rectangle((121,43,392,640),fill=(249,190,146)); q.rectangle((121,640,392,660),fill=(160,100,95)); q.rectangle((121,660,392,800),fill=(240,158,108)); q.rectangle((392,10,420,800),fill=(150,78,32)); q.rectangle((90,560,118,800),fill=(150,78,32))
m=Image.new('L',door.size,0); ImageDraw.Draw(m).polygon([(0,0),(25,0),(92,60),(92,16),(420,16),(420,800),(0,800)],fill=255); w,h=int(420*.89),int(800*.89); i.paste(door.resize((w,h),3),(478,162),m.resize((w,h),3))
L=o('../frames/S5-lead-poses.png'); f=3358/1400; c=L.crop((int(190*f),int(796*f),int(402*f),int(1182*f))); a=np.asarray(c).astype(int); bg=np.median(a[:40,:40].reshape(-1,3),0); from scipy import ndimage as nd
fg=np.abs(a-bg).sum(-1)>40; lab,n=nd.label(~fg); edge=set(np.unique(lab[0]))|set(np.unique(lab[-1]))|set(np.unique(lab[:,0])); fg=~np.isin(lab,[e for e in edge if e]); m=Image.fromarray((fg*255).astype(np.uint8)); r=924/c.height
c=c.resize((int(c.width*r),924),3); m=m.resize(c.size,3); q=ImageDraw.Draw(m); q.rectangle((0,0,c.width,12),fill=0); q.rectangle((486,0,c.width,924),fill=0); q.polygon([(415,360),(486,300),(486,880),(478,880),(470,700),(440,560),(400,480)],fill=0)
i.paste(c,(-8,380),m); d=ImageDraw.Draw(i); NV=(33,34,86); BK=(38,38,46)
d.polygon([(232,790),(440,770),(455,960),(455,1010),(200,1010),(190,900)],fill=NV); d.polygon([(330,1010),(470,1000),(480,1230),(330,1210)],fill=BK)
limb(d,[(405,790),(470,930),(548,1090)],52,K); d.polygon([(520,1075),(575,1085),(588,1140),(560,1152),(530,1140)],fill=K,outline=O); limb(d,[(380,730),(420,830)],78,NV); d.line([(385,870),(462,835)],fill=(240,180,50),width=18)
limb(d,[(170,860),(215,1000),(330,1080)],56,K); d.polygon([(310,1050),(400,1085),(405,1115),(320,1115)],fill=K,outline=O); d.line([(135,900),(225,865)],fill=(240,180,50),width=18)
p=o(P+'f1-a.png').crop((272,925,552,1108)); pm=Image.new('L',p.size,0); ImageDraw.Draw(pm).ellipse((6,2,274,176),fill=255); i.paste(p.resize((215,130),3),(608,1115),pm.resize((215,130),3))
d=ImageDraw.Draw(i)
for x,y in((560,1152),(578,1160),(590,1148),(545,1158),(570,1168)): d.ellipse((x,y,x+9,y+5),fill=(245,243,238),outline=(90,80,80))
i.save('layout-4.png')
