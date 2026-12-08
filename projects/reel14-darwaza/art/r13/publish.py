import json,os,cv2
O='art/r13/out/'
L=[
('S10-15-sb','S10-15-sb.png','S10-15','r13 #40: his features only, sobbing at her touch (brows up and together, corners down, chin quiver, wet eyes, tear line, no smile), pallu as the plate'),
('S10-15-p1','S10-15-p1.png','S10-15','r13 #40: pallu wipe drawing 1 of 3: cloth at the top of his cheek under the eye; sob face laid under the cloth. Each wipe stroke = p1, p2, p3; play the 3 twice'),
('S10-15-p2','S10-15-p2.png','S10-15','r13 #40: pallu wipe drawing 2 of 3: cloth mid cheek, sob face'),
('S10-15-p3','S10-15-p3.png','S10-15','r13 #40: pallu wipe drawing 3 of 3: cloth at the jaw, end of the stroke, sob face'),
('S10-15-w1-sb','S10-15-w1-sb.png','S10-15','r13 #40: r12 w1 with the sob face'),
('S10-15-w2-sb','S10-15-w2-sb.png','S10-15','r13 #40: r12 w2 with the sob face'),
('S10-16a-e','S10-16a-e.png','S10-16','r13 #42: eyes level-to-down toward picture right (down the lane), features only; head not moved'),
('S10-16b-e','S10-16b-e.png','S10-16','r13 #42: eyes down toward picture right, tender brows, features only (was looking up at the sky)'),
('S10-17-e','S10-17-e.png','S10-17','r13 #42: her eyes lowered, no longer up at the sky; head locked in left three-quarter view, so the gaze goes down-left, not picture right'),
('S10-17-sob-e','S10-17-sob-e.png','S10-17','r13 #42: same eye patch on the sob drawing'),
('S7-H0-r1','S7-GTL.png','S7-H','r13 #22: head rise in-between 1 (H0 > r1 > r2 > H1, on twos); from one in-between sheet; its own worried face (the H1 features paste misregistered)'),
('S7-H0-r2','S7-GTR.png','S7-H','r13 #22: head rise in-between 2, just below H1; worried face as H1'),
('S7-H3-cu-k1','S7-H3-cu-k1.png','S7-HC','r13 #39: slow blink, lid half down (open > k1 > k2 > k1 > open, on threes)'),
('S7-H3-cu-k2','S7-H3-cu-k2.png','S7-HC','r13 #39: slow blink, eye closed'),
('S9-02a-m1','S9-02a-m1.png','S9-02','r13 #26: mouth CLOSED soft smile (B), on her own face'),
('S9-02a-m2','S9-02a-m2.png','S9-02','r13 #26: mouth HALF open (ch), on her own face; 02a-bp is the open'),
('S10-11-a1','S10-11-a1.png','S10-11','r13 #34: her hands unclasp, one hand going out (11a > a1 > a2 > a3 > 11b)'),
('S10-11-a2','S10-11-a2.png','S10-11','r13 #34: arm half way out low'),
('S10-11-a3','S10-11-a3.png','S10-11','r13 #34: arm nearly at 11b'),
('S10-11-h1','S10-11-h1.png','S10-11','r13 #34: his head one third from 11a to 11b (head only, on 11a)'),
('S10-11-h2','S10-11-h2.png','S10-11','r13 #34: his head two thirds (head only, on 11a)'),
('S3-04f-w1','S3-04f-w1.png','S3-04','r13 #12: wave, hand only (04f > w1 > w3 > w2 > w3 > w1, on twos); mouth flap untouched'),
('S3-04f-w2','S3-04f-w2.png','S3-04','r13 #12: wave, hand tilted the other way'),
('S3-04f-w3','S3-04f-w3.png','S3-04','r13 #12: wave, fingers bent mid-wave'),
('S3-01a-st','S3-01a-st3.png','S3-01','r13 #7: the step: he straightens with the bag by its top handle (01a > st > tg > w1)'),
('S3-01a-tg','S3-01a-tg3.png','S3-01','r13 #7: the tug: bag tipped onto its wheels, pulled to his leg, same top handle as 01a and w1'),
('S1-H6-i1','S1-H6-i1.png','S1-H6v2','r13 #19: lower two boys one third from laughing (H6b) to the run start (H6c), on the H6b plate'),
('S1-H6-i2','S1-H6-i2.png','S1-H6v2','r13 #19: two thirds'),
('S8-05a-L','S8-05a-L.png','S8-05','r13 #19: 05a boys on the 05i plate (plate locked)'),
('S8-05-j1','S8-05-j1.png','S8-05','r13 #19: 05i > 05b belly pat, in-between 1 (bodies only, 05i plate)'),
('S8-05-j2','S8-05-j2.png','S8-05','r13 #19: belly pat in-between 2'),
('S8-05b-L','S8-05b-L.png','S8-05','r13 #19: 05b boys on the 05i plate (plate locked)'),
('S8-06a-L','S8-06a-L.png','S8-06','r13 #19: 06a boys on the 06i plate (plate locked)'),
('S8-06-j1','S8-06-j1.png','S8-06','r13 #19: recoil > run, in-between 1 (06i plate)'),
('S8-06-j2','S8-06-j2.png','S8-06','r13 #19: recoil > run, in-between 2 (close to 06b)'),
('S8-06b-L','S8-06b-L.png','S8-06','r13 #19: 06b boys on the 06i plate (plate locked)'),
('S3-02f-gr','S3-02f-gr.png','S3-02','r13 #8: left-temple (picture right) grey streak as 03c-cu, hair only'),
('S3-02f-br-gr','S3-02f-br-gr.png','S3-02','r13 #8: same grey patch on the breath drawing'),
('S9-04a-gr','S9-04a-gr.png','S9-04','r13 #27: grey at both temples (picture-left temple added), hair only'),
('S9-04b-gr','S9-04b-gr.png','S9-04','r13 #27: same hair patch'),
('S9-04c-gr','S9-04c-gr.png','S9-04','r13 #27: same hair patch'),
('S9-04d-gr','S9-04d-gr.png','S9-04','r13 #27: same hair patch'),
('S2-03a-sw','S2-03a-sw.png','S2-03','r13 #4: the switch is the brass box of S3 on, newer and brighter'),
('S2-03b-sw','S2-03b-sw.png','S2-03','r13 #4: brass switch, finger as 03b'),
('S2-03-plate-sw','S2-03-plate-sw.png','S2-03','r13 #4: brass switch, no hand'),
('S2-02a-sw','S2-02a-sw.png','S2-02','r13 #4: brass switch in the 6.7 s wide'),
('S2-02b-sw','S2-02b-sw.png','S2-02','r13 #4: brass switch in the 6.7 s wide'),
('S3-03b-wet','S3-03b-wet.png','S3-03','r13 #11: tease, inner brows higher, fuller wet lower lids (features only). At phone size the face is ~20 px and still reads cheerful: needs a punch-in crop in the build'),
('S3-03b-m-closed-wet','S3-03b-m-closed-wet.png','S3-03','r13 #11: same eye patch on the closed-mouth drawing'),
('S3-05c-cu-pk','S3-05c-cu-pk.png','S3-05','r13 #11: peak face climbs past 03c-cu: brows knitted higher, corners down, chin bunched, brimming lids, no falling tear'),
]
os.makedirs('video/r13/art',exist_ok=True)
for i,src,cut,note in L:
    im=cv2.imread(O+src); assert im is not None,src
    if im.shape[:2]!=(1672,941): im=cv2.resize(im,(941,1672),interpolation=cv2.INTER_LANCZOS4)
    json.dump({"note":note,"status":"needs_approval","by":"art-r13"},open('board/frames/%s.json'%i,'w'))
    t='board/frames/.%s.tmp.png'%i; cv2.imwrite(t,im); os.replace(t,'board/frames/%s.png'%i)
    t2='video/r13/art/.%s.tmp.png'%i; cv2.imwrite(t2,im); os.replace(t2,'video/r13/art/%s.png'%i)
k=json.load(open('board/konte.json'))
cuts={c['id']:c for c in k['cuts']}
n=0
for i,src,cut,note in L:
    c=cuts[cut]; imgs={p['img'] for p in c['panels']}
    if 'frames/%s.png'%i not in imgs: c['panels'].append({"img":"frames/%s.png"%i,"note":note}); n+=1
t='board/.konte.tmp.json'; json.dump(k,open(t,'w'),indent=1,ensure_ascii=False); os.replace(t,'board/konte.json')
print('written',len(L),'konte panels added',n)
