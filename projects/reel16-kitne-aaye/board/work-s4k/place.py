import json,os,sys,cv2,numpy as np
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board')
SP=' Spec: ART-S4-KUCHNAHI-BRIEF.md (CHANGE block), S4-KUCHNAHI-TABLE.md; sound s4-r8.'
P=[('S4-3m','1. He looks up to her','7.45 to 8.05, first 0.9 s of nothing. She knits and does not see. Only eyes and brows change on the locked head of S4-3a.'),
('S4-3n','2. About to say it','8.05 to 8.95, on his breath in, held. Lips part.'),
('S4-3o','3. The eyes slide away','8.95 to 9.60, he lets the breath go. Brows together, lips still a little open.'),
('S4-3p','4. He swallows it','9.60 to 12.65, held under "Taiyaari kaisi chal rahi hai, beta?" (9.99 to 11.64, off picture) and the second after it.'),
('S4-3s','"Haan... theek hai." (open)','12.65 to 14.26, open sounds. Only the mouth, on 4.'),
('S4-3t','"Haan... theek hai." (narrow)','12.65 to 14.26, narrow sounds. Only the mouth, on 4.'),
('S4-6a','5. Mummy turns to him','14.35 to 14.65 and between the mouths. Needles have stopped; his hair at the lower left, on her sleeve.'),
('S4-6b','"Kuch bol..."','14.65 to 15.81, round mouth. Only the mouth.'),
('S4-6d','"...rahe the?"','14.65 to 15.81, wide mouth. Only the mouth. Cut back to him on the end of "the?".'),
('S4-3q','6. His eyes meet hers, once','15.75 to 16.60, closer crop than the first time. Wet, nothing falls. Then S4-3f (eyes down) to 17.32.'),
('S4-4l','He sits up, she waits','17.32 to 17.60, on the cloth sound. S4-4a with her face listening.'),
('S4-4k','7. The cover smile','17.60 on, between the mouths of S4-4c, d, e. She listens; her warm smile (S4-4f) comes only after "mat lo".')]
F=set(os.listdir('frames'))
if '--place' in sys.argv:
    assert not [p for p,_,_ in P if p+'.png' in F]; raw=open('konte.json',encoding='utf-8').read(); k=json.loads(raw); assert 'S4-K' not in [c['id'] for c in k['cuts']]
    i=[c['id'] for c in k['cuts']].index('S4-5')+1; k['cuts'].insert(i,{'id':'S4-K','scene':'Scene 4: kuch nahi','secs':12.0,'panels':[{'img':f'frames/{a}.png','name':n,'note':t+SP} for a,n,t in P]})
    open('.konte.s4k.tmp','w',encoding='utf-8').write(json.dumps(k,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else '')); os.replace('.konte.s4k.tmp','konte.json')
    for a,n,t in P:
        json.dump({'by':'s4k-art','note':t,'source':f'work-s4k/out/x2/{a}.png'},open(f'frames/{a}.json','w'),ensure_ascii=False); t2=f'frames/.{a}.tmp.png'; open(t2,'wb').write(open(f'work-s4k/out/x2/{a}.png','rb').read()); os.replace(t2,f'frames/{a}.png')
    print('placed',len(P))
