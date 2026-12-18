import json,os,shutil
W='video/s1r7/workB/out/F-'; B='board/'; h=B+'studio/hold.json'
assert not (os.path.exists(h) and json.load(open(h)).get('hold')),'HELD'
N={'S1-04':[('r2c','S1-04-r7-near','Fingers below the handle','471 to 477. Sleeve folds whole now; the drawing before it (S1-04-r6-reach) is out.')],
 'S1-05h':[('hU0','S1-05h-r7-up1','Carried up with the bat','594 to 595. Bat not drawn here: it is its own layer.'),('hU1','S1-05h-r7-up2','He holds on','596 to 605. Bat is its own layer.'),('hV2','S1-05h-r7-loose','The end slides through','606 to 607. Bat is its own layer.'),('hV3','S1-05h-r7-tips','Only the fingertips','608 to 609. Bat is its own layer.'),('hO1','S1-05h-r7-empty','Empty, still high','610 to 612.'),('hO2','S1-05h-r7-sink','Sinking','613 to 615.'),('hM','S1-05h-r7-open','Down, open','616 to 632. Four fingers and a thumb.'),('hC1','S1-05h-r7-close1','Closing a little','633 to 638.'),('hC2','S1-05h-r7-end','Half closed and empty','639 to the end. Four fingers and a thumb.')],
 'S1-07':[('07-n1','S1-07-r7-listen','Papa listens, arm down','799 to 856 and 864 to the end. His arm stays down. Soft in the film, and the camera is 15 % closer there.'),('07-n2','S1-07-r7-nod','One small nod','857 to 863, in place of the pat. Soft in the film, and the camera is 15 % closer there.')]}
k=json.load(open(B+'konte.json')); ids={c['id'] for c in k['cuts']}; print('missing cuts:',[c for c in N if c not in ids])
for c in k['cuts']:
    for _,i,n,t in N.get(c['id'],[]):
        if not any(p['img']==f'frames/{i}.png' for p in c['panels']): c['panels'].append(dict(img=f'frames/{i}.png',name=n,note=t+' Spec: FIXES-S1-R7.md'))
json.dump(k,open(B+'.konte.tmp','w'),indent=1,ensure_ascii=False); os.replace(B+'.konte.tmp',B+'konte.json'); n_=0
for c,L in N.items():
    if c not in ids: continue
    for s,i,n,t in L:
        assert not os.path.exists(B+f'frames/{i}.png'),i
        json.dump(dict(by='builder-b',note=t,source='Codex image_gen, set on the approved plate'),open(B+f'frames/{i}.json','w')); shutil.copyfile(W+s+'.png',B+f'frames/.{i}.tmp.png'); os.replace(B+f'frames/.{i}.tmp.png',B+f'frames/{i}.png'); n_+=1
print(n_,'stills')
