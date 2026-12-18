import json,os,shutil
B='../../../board/'; h=B+'studio/hold.json'
assert not (os.path.exists(h) and json.load(open(h)).get('hold')),'HELD'
N={'S1-04':[('take1','S1-04-take1','He reaches for the handle','Film 495 to 500. LEFT hand open at the lower handle, RIGHT under the blade.'),('take2','S1-04-take2','He grips the bat','501 to 536. LEFT closed on the lower handle, back of the hand to us.'),('s30','S1-04-swing30','He turns the bat up','537 to 539. 30 degrees; his sister has let go.'),('s62','S1-04-swing62','The bat almost stands','540 to 542. 62 degrees.'),('stand','S1-04-stand','The bat stands on the rug','543 to 560. Toe on the rug, both hands hold it.'),('lift','S1-04-lift','He lifts it, ready to play','561 to 566. A hand\'s width off the rug.')],
   'S1-05':[('hold','S1-05-hold','Father and son both hold it','578 to 581. Two fists on one handle; 567 to 577 the same boy, Papa\'s hand still open or closing.'),('slip','S1-05-slip','He lets go of the handle','582 to 584. Fingers open on the shoulder of the blade; far sleeve back.'),('slip2','S1-05-slip2','His hand slides down the blade','585 to 586; 587 one drawing lower (slip3). Half way between letting go and r4.')]}
k=json.load(open(B+'konte.json'))
for c in k['cuts']:
    for _,i,n,t in N.get(c['id'],[]):
        if not any(p['img']==f'frames/{i}.png' for p in c['panels']): c['panels'].append(dict(img=f'frames/{i}.png',name=n,note=t+' Spec: director/PLAN-S1-R5.md'))
json.dump(k,open(B+'.konte.tmp','w'),indent=1,ensure_ascii=False); os.replace(B+'.konte.tmp',B+'konte.json')
for L in N.values():
    for s,i,n,t in L:
        json.dump(dict(by='builder-b',note=t,source='Codex image_gen, set on the r4 plate'),open(B+f'frames/{i}.json','w')); shutil.copyfile(f'out/F-{s}.png',B+f'frames/.{i}.tmp.png'); os.replace(B+f'frames/.{i}.tmp.png',B+f'frames/{i}.png')
