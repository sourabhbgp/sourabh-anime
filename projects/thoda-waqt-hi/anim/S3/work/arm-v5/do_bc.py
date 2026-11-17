from comp import *
allow_ab=[(640,880),(760,875),(860,850),(940,840),(940,1672),(560,1672),(600,1200),(645,1100),(608,1092),(600,1000),(590,958),(620,915)]
hand_ab=[(596,960),(640,925),(845,905),(845,1012),(705,1090),(610,1090),(604,1000)]
outs={}
pb=load(B+'S3-07b.png'); rb=load('c1-reg-b.png')
Mb=make_mask(pb[:1672],rb,allow_ab,extra_polys=[BODY,hand_ab])
ext=lambda x: np.concatenate([x,x[-1:]],0)[:pb.shape[0]]
Mb=ext(Mb); full=comp(pb,ext(rb),Mb)
Image.fromarray(full).save('S3-07b-v5.png'); Image.fromarray((Mb*255).astype('uint8')).save('mask-S3-07b.png')
pc_=load(B+'S3-07c.png'); rk=load('k1-reg.png')
# keep the boy's hand on the glass and the glass from the plate
allow_c=[(636,880),(760,875),(860,850),(940,840),(940,1672),(560,1672),(600,1200),(650,1110),(651,1045),(650,1000),(631,995),(631,905)]
Mc=make_mask(pc_[:1672],rk,allow_c,extra_polys=[BODY,[(633,925),(845,905),(845,1008),(651,1042),(633,995)]])
Mc[995:1046,651:700]=np.maximum(Mc[995:1046,651:700],1.0)
Mc[960:996,633:660]=np.maximum(Mc[960:996,633:660],(Mc[960:996,633:660]>0.05).astype(np.float32))
_r=Image.new('L',(940,1672),0); ImageDraw.Draw(_r).ellipse((620,964,640,990),fill=255)
_r=np.asarray(_r.filter(ImageFilter.GaussianBlur(2.5))).astype(np.float32)/255
Mc=np.maximum(Mc,_r)
Mc=ext(Mc); full=comp(pc_,ext(rk),Mc)
Image.fromarray(full).save('S3-07c-v5.png'); Image.fromarray((Mc*255).astype('uint8')).save('mask-S3-07c.png')
for f in 'abc':
    im=Image.open(f'S3-07{f}-v5.png')
    print(f, im.size)
# zooms
ims=[Image.open(f'S3-07{f}-v5.png') for f in 'abc']
W=Image.new('RGB',(3*400,892))
for i,im in enumerate(ims): W.paste(im.crop((540,780,940,1672)),(i*400,0))
W.save('cmp-v5.png')
W=Image.new('RGB',(3*600,3*560//1))
boxes=[(570,920,770,1110)]
for i,im in enumerate(ims): W.paste(im.crop((570,920,770,1107)).resize((600,560),Image.LANCZOS),(i*600,0))
for i,im in enumerate(ims): W.paste(im.crop((640,1050,840,1237)).resize((600,560),Image.LANCZOS),(i*600,560))
for i,im in enumerate(ims): W.paste(im.crop((740,830,940,1017)).resize((600,560),Image.LANCZOS),(i*600,1120))
W.save('joins-v5.png')
