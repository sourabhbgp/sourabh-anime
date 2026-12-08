import json,os,shutil,cv2
O='art/r12b/out/'
# id, source file, cut id to add to, note
L=[
('S4-03a-br','S4-03a-br2.png','S4-03','r12b #14: 03a with the braid matched to S5-01 (same path, tie, tail to the tuft), tail behind her forearm; face/hand unchanged'),
('S4-03b-br','S4-03b-br2.png','S4-03','r12b #14: 03b with the braid matched to S5-01 (tail behind the forearm); replaces 03b for the hold'),
('S4-03b-d1','S4-03b-d1.png','S4-03','r12b #14: hand lifts off her chest (on 03b-br, braid shared from d3)'),
('S4-03b-d2','S4-03b-d2.png','S4-03','r12b #14: hand halfway down, at her waist'),
('S4-03b-d3','S4-03b-d3.png','S4-03','r12b #14: arm down to her lap (hand out of frame), full braid as S5-01: the pose S5-01 has; then the age dissolve'),
('S5-02c-w1','S5-02c-w1.png','S5-02','r12b #15: colleague enters at the right edge, front half in, mid-stride (on S5-02b)'),
('S5-02c-w2','S5-02c-w2b.png','S5-02','r12b #15: colleague three quarters in, mid-stride'),
('S5-02c-w3','S5-02c-w3b.png','S5-02','r12b #15: colleague takes his last step at the glass door; then S5-02c (watch tap)'),
('S7-H0-bp','S7-H0.png','S7-H','r12b #23 bump ledger: H0 with S8 red raised bump, LEFT forehead'),
('S7-Hi-bp','S7-Hi.png','S7-H','r12b #23: Hi with the red bump'),
('S7-H1-bp','S7-H1.png','S7-H','r12b #23: H1 with the red bump'),
('S7-H1-m-bp','S7-H1-m.png','S7-H','r12b #23: H1-m with the same bump patch as H1'),
('S7-H2-bp','S7-H2.png','S7-H','r12b #23: H2 with the same bump patch'),
('S7-H2-a-bp','S7-H2-a.png','S7-H','r12b #23: H2-a with the same bump patch'),
('S7-H2-o-bp','S7-H2-o.png','S7-H','r12b #23: H2-o with the same bump patch'),
('S7-H3-bp','S7-H3.png','S7-H','r12b #23: H3 with the same bump patch'),
('S7-H2-cu-bp','S7-H2-cu.png','S7-HC','r12b #23: close-up with the S8 red raised bump'),
('S7-H2-cu-a-bp','S7-H2-cu-a.png','S7-HC','r12b #23: cu-a with the same bump patch'),
('S7-H2-cu-o-bp','S7-H2-cu-o.png','S7-HC','r12b #23: cu-o with the same bump patch'),
('S7-H3-cu-bp','S7-H3-cu.png','S7-HC','r12b #23: H3-cu with the same bump patch'),
('S9-02a-bp','S9-02a.png','S9-02','r12b #23: bump recoloured to S8 red (not purple), same size and place'),
('S9-02b-bp','S9-02b.png','S9-02','r12b #23: 02b with the same bump patch'),
('S10-03-dc','S10-03.png','S10-03','r12b #29: the door behind him SHUT (as S10-01/02)'),
('S10-06b-n','S10-06b.png','S10-06','r12b #31: rebuilt plate: from inside, door hinged picture RIGHT, our plaster porch (ceiling lamp, steps DOWN to the path and gate), mirrored from 06b so the pallu is on her LEFT shoulder; trolley removed (it is at the switch side, out of view)'),
('S10-06a-n','S10-06a.png','S10-06','r12b #31/#32: on 06b-n: upright, her LEFT hand on the lever, leaf half open'),
('S10-06-i1','S10-06-i1.png','S10-06','r12b #32: hand off the lever, bending, arms coming forward, leaf about 70 deg (swing step 1)'),
('S10-06-i2','S10-06-i2.png','S10-06','r12b #32: bent further, arms forward at hip height, leaf nearly full (swing step 2)'),
('S10-06-i3','S10-06-i3.png','S10-06','r12b #32: arms out and going down, a little above 06b-n; then 06b-n'),
('S10-06c-n','S10-06c.png','S10-06','r12b #31: 06b-n with the head lifting toward picture left (the switch side)'),
('S10-07-n','S10-07.png','S10-07','r12b #31: him unchanged; set rebuilt: plaster jamb + switch picture left, door leaf picture right, plaster porch, ceiling lamp. Steps behind him still read as rising (one fix used)'),
('S10-12a-f1','S10-12a-f1.png','S10-12','r12b #36: finger folding, hand starting down (head locked = 12a)'),
('S10-12a-f2','S10-12a-f2.png','S10-12','r12b #36: hand halfway down at her chest'),
('S10-12a-f3','S10-12a-f3.png','S10-12','r12b #36: hand down at her waist'),
('S10-12b-n','S10-12b-n.png','S10-12','r12b #36: end state: f3 + features patch on the 12a head (eyes lowered, small shy laugh); dissolve 8-10 frames from f3'),
('S10-13-s1','S10-13-s1.png','S10-13','r12b #37: fingertip lifts off the button (on 13a)'),
('S10-13-s2','S10-13-s2.png','S10-13','r12b #37: fingers flat on the wall just below the switch'),
('S10-13-s3','S10-13-s3.png','S10-13','r12b #37: hand sliding down'),
('S10-13-s4','S10-13-s4.png','S10-13','r12b #37: hand a little lower'),
('S10-13-s5','S10-13-s5.png','S10-13','r12b #37: fingertips leaving at bottom right'),
('S10-13-clean','S10-13-clean2.png','S10-13','r12b #37: 13a plate with the hand removed (registered to s1-s5, use instead of 13c)'),
('S10-14-b1','S10-14-b1.png','S10-14','r12b #38: on 14a: bow starts, back tips forward'),
('S10-14-b2','S10-14-b2.png','S10-14','r12b #38: back at 45 deg, hands reaching down'),
('S10-14-b3','S10-14-b3.png','S10-14','r12b #38: hands on her feet, back nearly level'),
('S10-14-b4','S10-14-b4.png','S10-14','r12b #38: full bow (as 14b) on the 14a plate; her hands still clasped'),
('S10-14-h1','S10-14-h1.png','S10-14','r12b #38: her hands unclasp (6-8 frames after b4)'),
('S10-14-h2','S10-14-h2.png','S10-14','r12b #38: her near hand out halfway'),
('S10-14-h3','S10-14-h3.png','S10-14','r12b #38: her hand out low toward him (as 14b); her face stays 14a smile (face patch failed)'),
]
os.makedirs('video/r12/art',exist_ok=True)
for i,src,cut,note in L:
    im=cv2.imread(O+src); assert im is not None,src
    if im.shape[:2]!=(1672,941): im=cv2.resize(im,(941,1672),interpolation=cv2.INTER_LANCZOS4)
    json.dump({"note":note,"status":"needs_approval","by":"art-r12b"},open('board/frames/%s.json'%i,'w'))
    t='board/frames/.%s.tmp.png'%i; cv2.imwrite(t,im); os.replace(t,'board/frames/%s.png'%i)
    t2='video/r12/art/.%s.tmp.png'%i; cv2.imwrite(t2,im); os.replace(t2,'video/r12/art/%s.png'%i)
# konte: re-read, add only my ids
k=json.load(open('board/konte.json'))
cuts={c['id']:c for c in k['cuts']}
n=0
for i,src,cut,note in L:
    c=cuts[cut]; imgs={p['img'] for p in c['panels']}
    if 'frames/%s.png'%i not in imgs: c['panels'].append({"img":"frames/%s.png"%i,"note":note}); n+=1
t='board/.konte.tmp.json'; json.dump(k,open(t,'w'),indent=1,ensure_ascii=False); os.replace(t,'board/konte.json')
print('written',len(L),'konte panels added',n)
