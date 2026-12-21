"""film.py: S6-1 stills in film order: film window (middle 1/1.10 of the master) at 1882x3344 -> film2x/<slot>.png. The empty room S6-1-01 keeps the whole master."""
from lib import *; import os
STILLS=[ # slot, state, start, name, words or what happens
 ('S6-1-01','plate',0.00,'The bed, nobody','Room and bed only, one tenth larger than the film window. For layers.'),
 ('S6-1-02','base',0.00,'Papa sees the bat','He smiles down at her fists on the bat. Ball in his RIGHT hand. Also between his words.'),
 ('S6-1-09a','talkS2',0.50,'"Yeh kisne utaara?" small mouth','Smiling set, small mouth. 0.50 to 1.96.'),
 ('S6-1-09b','talkS1',0.60,'"Yeh kisne utaara?" wide mouth','Smiling set, wide mouth, for the "aa".'),
 ('S6-1-11a','m2',2.20,'"Usne khud de diya." small mouth','Mummy, eyes on the child. 2.20 to 3.70.'),
 ('S6-1-11b','m1',2.30,'"Usne khud de diya." wide mouth','Mummy, wide mouth of the same line.'),
 ('S6-1-03','soft',2.95,'The crinkle goes','Only the eyes. Corners of the mouth still up. Mouth goes 3.25 to 3.60.'),
 ('S6-1-04','level',3.60,'The smile is gone','Level mouth, eyes on the bat. No frown.'),
 ('S6-1-05','mum',3.80,'He looks to Mummy','Eyes only. Also after "Khud?", to 4.90.'),
 ('S6-1-06','khud',3.95,'"Khud?"','Inner brows up, one small mouth. 3.95 to 4.40.'),
 ('S6-1-12','mstop',3.95,'Mummy looks at him','Her smile small and stopped, there to the cut.'),
 ('S6-1-07','shut',4.90,'One blink','4.90 to 5.05, brings his eyes back to the bat.'),
 ('S6-1-08','go',6.20,'The brows let go','Eyes on the bat, level mouth. No second smile. Also between his words, to the cut.'),
 ('S6-1-10a','talkL1',6.20,'"Main baat karta hoon. Exam hi toh hai." small mouth','Level set, small mouth. 6.20 to 8.65.'),
 ('S6-1-10b','talkL2',6.40,'The same, wide mouth','Level set, for the "aa" sounds.'),
 ('S6-1-13','breath','0, 3, 6','The little one breathes in','Only her side and the quilt. Top of a breath, one every 3 s.')]
STOP={'mum','khud','shut','go','talkL1','talkL2'}                     # from 3.95 on Mummy has her stopped face
if __name__=='__main__':
    os.makedirs('film2x',exist_ok=True); ms=C.load('out/mstop.png'); lv=C.load('out/mum.png'); x0,y0,x1,y1=1240,700,1640,1100
    for s,n,*_ in STILLS:
        a=C.load(f'out/{n}.png')
        if n in STOP and n!='mum': a[y0:y1,x0:x1]=ms[y0:y1,x0:x1]
        C.save(a if n=='plate' else film(a),f'film2x/{s}.png')
    base=C.load('film2x/S6-1-02.png')
    for s,n,*_ in STILLS[1:]:
        d=np.abs(C.load(f'film2x/{s}.png')-base).max(2)>12; ys,xs=np.where(d); print(s,'same' if not len(xs) else 'changes inside x %.0f-%.0f y %.0f-%.0f %%'%(xs.min()/18.82,xs.max()/18.82,ys.min()/33.44,ys.max()/33.44))
