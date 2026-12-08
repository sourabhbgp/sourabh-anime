import cv2,numpy as np
F='board/frames/'; w=360
rows=[
 ('1 #40 S10-15 sob + pallu',[('PLATE S10-15','S10-15'),('S10-15-sb','S10-15-sb'),('p1','S10-15-p1'),('p2','S10-15-p2'),('p3','S10-15-p3'),('w1-sb','S10-15-w1-sb'),('w2-sb','S10-15-w2-sb')]),
 ('2 #42 eye line',[('PLATE S10-16a','S10-16a'),('16a-e','S10-16a-e'),('PLATE S10-16b','S10-16b'),('16b-e','S10-16b-e'),('PLATE S10-17','S10-17'),('17-e','S10-17-e'),('17-sob-e','S10-17-sob-e')]),
 ('3 #22 S7 head rise / 4 #39 blink',[('PLATE S7-H0-bp','S7-H0-bp'),('r1','S7-H0-r1'),('r2','S7-H0-r2'),('KEY S7-H1-bp','S7-H1-bp'),('PLATE S7-H3-cu-bp','S7-H3-cu-bp'),('k1','S7-H3-cu-k1'),('k2','S7-H3-cu-k2')]),
 ('5 #26 S9 mouths / 6 #34 two-shot',[('PLATE S9-02a-bp','S9-02a-bp'),('m1 closed','S9-02a-m1'),('m2 half','S9-02a-m2'),('PLATE S10-11a','S10-11a'),('a1','S10-11-a1'),('a2','S10-11-a2'),('a3','S10-11-a3'),('KEY S10-11b','S10-11b')]),
 ('6 his head / 7 #12 cab wave / 8 #7 trolley',[('h1','S10-11-h1'),('h2','S10-11-h2'),('PLATE S3-04f','S3-04f'),('w1','S3-04f-w1'),('w2','S3-04f-w2'),('w3','S3-04f-w3')]),
 ('8 #7 trolley',[('PLATE S3-01a','S3-01a'),('st','S3-01a-st'),('tg','S3-01a-tg'),('KEY S3-01a-w1','S3-01a-w1')]),
 ('9 #19 boys S6',[('PLATE S1-H6b','S1-H6b'),('i1','S1-H6-i1'),('i2','S1-H6-i2'),('KEY S1-H6c','S1-H6c')]),
 ('9 #19 boys S8-05',[('PLATE S8-05i','S8-05i'),('05a-L','S8-05a-L'),('j1','S8-05-j1'),('j2','S8-05-j2'),('05b-L','S8-05b-L')]),
 ('9 #19 boys S8-06',[('PLATE S8-06i','S8-06i'),('06a-L','S8-06a-L'),('j1','S8-06-j1'),('j2','S8-06-j2'),('06b-L','S8-06b-L')]),
 ('10 #8 #27 grey',[('PLATE S3-02f','S3-02f'),('02f-gr','S3-02f-gr'),('02f-br-gr','S3-02f-br-gr'),('PLATE S9-04a','S9-04a'),('04a-gr','S9-04a-gr'),('04b-gr','S9-04b-gr'),('04c-gr','S9-04c-gr'),('04d-gr','S9-04d-gr')]),
 ('11 #4 switch',[('PLATE S2-03a','S2-03a'),('03a-sw','S2-03a-sw'),('03b-sw','S2-03b-sw'),('plate-sw','S2-03-plate-sw'),('PLATE S2-02b','S2-02b'),('02a-sw','S2-02a-sw'),('02b-sw','S2-02b-sw')]),
 ('12 #11 scene 3 faces',[('PLATE S3-03b','S3-03b'),('03b-wet','S3-03b-wet'),('m-closed-wet','S3-03b-m-closed-wet'),('REF S3-03c-cu','S3-03c-cu'),('PLATE S3-05c-cu','S3-05c-cu'),('05c-cu-pk','S3-05c-cu-pk')]),
]
H=int(w*1672/941); out=[]
for title,cells in rows:
    hdr=np.full((40,8*w,3),40,np.uint8); cv2.putText(hdr,title,(8,28),0,0.9,(255,255,255),2)
    r=[]
    for lab,i in cells:
        im=cv2.imread(F+i+'.png'); im=cv2.resize(im,(w,H),interpolation=cv2.INTER_AREA)
        c=np.full((H+30,w,3),255,np.uint8); c[30:]=im; col=(0,0,180) if lab.startswith(('PLATE','KEY','REF')) else (0,0,0)
        cv2.putText(c,lab,(4,22),0,0.6,col,2); cv2.rectangle(c,(0,0),(w-1,H+29),(200,200,200),1); r.append(c)
    r+= [np.full((H+30,w,3),255,np.uint8)]*(8-len(r)); out+=[hdr,np.hstack(r)]
img=np.vstack(out); cv2.imwrite('board/reviews/r13-art.png',img); print(img.shape)
