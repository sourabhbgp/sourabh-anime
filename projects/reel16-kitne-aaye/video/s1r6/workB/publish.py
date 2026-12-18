import json,os,shutil
W='video/s1r6/workB/out/F-'; B='board/'; h=B+'studio/hold.json'
assert not (os.path.exists(h) and json.load(open(h)).get('hold')),'HELD'
N={'S1-04':[('r1b','S1-04-r6-reach','His hand comes to the bat','Film 471 to 474. Starts below the bat, not in front of it.'),('r2c','S1-04-r6-near','Fingers at the handle','475 to 477.'),('c1c','S1-04-r6-over','Fingers over the handle','478 to 480.'),('c2c','S1-04-r6-close','Fingers closing','481 to 482; closed from 483.'),('d6','S1-04-r6-sink','She lets go, the bat sinks','511 to 513.'),('d16','S1-04-r6-turn1','The turn begins','514 to 515.'),('d46','S1-04-r6-turn2','Half way up','518 to 519. Her arm is on its way down.'),('d68','S1-04-r6-turn3','Almost standing','522 to 524. Her arm is at her side.'),('l1','S1-04-r6-lift1','He starts to lift it','533 to 534.'),('l2','S1-04-r6-lift2','He lifts it','535 to 536.')],
 'S1-05':[('pa','S1-05-r6-papa1','Papa\'s hand comes in','543 to 544.'),('pb','S1-05-r6-papa2','Papa\'s fingers at the handle','547 to 548.'),('pull131b','S1-05-r6-pull','The pull: both hold it','556 to 561. Bat and the boy\'s fist a finger\'s width higher.'),('op1','S1-05-r6-open1','First finger opens','562 to 563.'),('op2','S1-05-r6-open2','Two fingers open','564 to 565.'),('op3','S1-05-r6-open3','All fingers open','566 to 567.'),('sl1b','S1-05-r6-slide1','The hand slides down','568 to 569.'),('sl2b','S1-05-r6-slide2','Lower on the blade','570 to 571.')],
 'S1-05h':[('hG1','S1-05h-r6-hold','His hands on the bat, smaller','592 to 597. Bat not drawn here: it is its own layer.'),('hG2','S1-05h-r6-loose','First fingers off','598 to 600. Bat is its own layer.'),('hG3','S1-05h-r6-tips','Only the fingertips','601 to 603. Bat is its own layer.'),('hM','S1-05h-r6-open','The bat has left','604 to 632.'),('hC2','S1-05h-r6-end','Half closed and empty','639 to the end.')],
 'S1-07':[('07-p3','S1-07-r6-down1','Papa\'s arm comes down','779 to 781, and up again 849 to 851. Soft in the film.'),('07-p5','S1-07-r6-down2','Almost down','786 to 790 and 842 to 845. Soft in the film.'),('07-t2','S1-07-r6-listen','Papa listens','799 to 843. Head a little to the side, small smile. Soft in the film.')]}
k=json.load(open(B+'konte.json')); ids={c['id'] for c in k['cuts']}; print('missing cuts:',[c for c in N if c not in ids])
for c in k['cuts']:
    for _,i,n,t in N.get(c['id'],[]):
        if not any(p['img']==f'frames/{i}.png' for p in c['panels']): c['panels'].append(dict(img=f'frames/{i}.png',name=n,note=t+' Spec: FIXES-S1-R6.md'))
json.dump(k,open(B+'.konte.tmp','w'),indent=1,ensure_ascii=False); os.replace(B+'.konte.tmp',B+'konte.json'); n_=0
for c,L in N.items():
    if c not in ids: continue
    for s,i,n,t in L:
        assert not os.path.exists(B+f'frames/{i}.png'),i
        json.dump(dict(by='builder-b',note=t,source='Codex image_gen, set on the approved plate'),open(B+f'frames/{i}.json','w')); shutil.copyfile(W+s+'.png',B+f'frames/.{i}.tmp.png'); os.replace(B+f'frames/.{i}.tmp.png',B+f'frames/{i}.png'); n_+=1
print(n_,'stills')
