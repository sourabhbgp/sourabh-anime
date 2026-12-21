"""Scene 3 after the check (A2, B7, B9): only the changed stills, version 2, S3-2z out. `place3.py up 0|1` = 2x Real-ESRGAN (half the list each); `place3.py put` = frames/<slot>.png + json (never overwrites), then only the S3 cuts of konte.json."""
import json,os,subprocess,sys
B='/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board'; T=os.path.expanduser('~/tools/realesrgan/')
C=[('S3-1',[
('1-finger-a','His finger on a line',"0.45. His own eyes on the desk: the book, and the test beside it, 51/100 in red."),('1-finger-b','The finger moves along',"0.65."),('1-finger-c','The finger stops: 51/100',"0.90 to 1.80. Nothing else moves; he is looking at the marks."),
('1-palm','His palm takes the book',"1.80, over Papa's \"Ab so jao, Sourabh\" (1.49 to 2.98)."),('1-slide1','The book slides over it 1',"2.00."),('1-slide2','The book slides over it 2',"2.10."),('1-slide3','The marks are gone',"2.20, no red left."),('1-rest','Hidden, hand stays',"2.30 to the cut at 2.80.")]),
('S3-2',[
('2-read','He pretends to read',"2.80. The same hand on the same book, from the front."),('2-corner','His eyes slip to the corner',"2.95 to 3.20, then back to the page. Only the eyes change."),
('2-papa','Papa is there',"3.55. Papa comes in from the left edge 3.30 to 3.55 (layer), hand on the chair."),('2-yawn1','A small yawn starts',"3.61, and again 4.10. Lids shut."),('2-yawn2','The yawn',"3.75 to 4.05."),
('2-turn','He turns to Papa',"3.95 to 4.25, in-between. The hand comes off the book."),('2-up','He looks up at Papa',"4.25."),('2-papa-small','\"Papa...\" 1',"4.35 to 4.97, lip flap."),('2-papa-aa','\"Papa...\" 2',"4.35 to 4.97, lip flap."),
('2-bend','Papa picks up the fallen shawl',"5.00. Papa's eyes on the cloth, not on him."),('2-ask-aa','\"agar nahi hua toh?\" 1',"5.86 to 7.41, lip flap."),('2-ask-oo','\"agar nahi hua toh?\" 2',"\"hua toh\"."),('2-ask-small','\"agar nahi hua toh?\" 3',"5.86 to 7.41, lip flap."),
('2-smile','Only a smile comes',"7.55. He waits; Papa smiles at the shawl."),('2-lift-talk','The shawl goes up',"7.95, in-between, on \"Aisa...\""),
('2-shawl-talk','\"Aisa sochte bhi nahi.\" 1',"8.30 to 9.49. Shawl on both shoulders, open in front; Papa's hand on the outer shoulder."),('2-shawl-aa','\"Aisa sochte bhi nahi.\" 2',"lip flap."),('2-shawl-oo','\"Aisa sochte bhi nahi.\" 3',"lip flap, \"sochte\"."),('2-shawl-smile','Papa smiles',"rests between the words and to 9.55."),
('2-half','Papa folds the book over',"9.60. His eyes drop to the hand (from 9.50)."),('2-shut-down','The book is shut',"9.75 to 9.85. The palm lands before the line. His eyes on that hand."),('2-shut-up','He looks up again',"9.85."),
('2-tum-talk','\"Tum kar loge.\" 1',"9.95 to the cut at 11.00, lip flap."),('2-tum-oo','\"Tum kar loge.\" 2',"lip flap, \"Tum\", \"lo\"."),('2-lips','His lips part to go on',"10.55. Nobody sees it. Papa's 'loge' mouths run to the cut at 11.00.")]),
('S3-3',[
('3-open','His mouth is still open',"11.00. From the door side; his eyes follow Papa out."),('3-door-open','His eyes reach the door',"11.40."),('3-door-lips-meet','The lips close',"12.60. The words are not said."),('3-door-part-small','Alone',"12.80 to 13.60. The lamp stays on.")])]
F=[(c,f'{c}{chr(97+i)}',*x) for c,L in C for i,x in enumerate(L)]
G=[x for x in F if x[0]!='S3-1']; assert len(F)==37 and len(G)==29; O='out2x-fix'
if sys.argv[1]=='up':
    os.makedirs(O,exist_ok=True)
    for c,s,src,_,_ in G[int(sys.argv[2])::2]:
        subprocess.run([T+'realesrgan-ncnn-vulkan','-i',f'out-fix/{src}.png','-o',f'{O}/{s}.png','-m',T+'models','-n','realesr-animevideov3','-s','2'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
elif sys.argv[1]=='put':
    assert all(os.path.getsize(f'{O}/{s}.png')>1e5 for _,s,*_ in G)
    for c,s,src,n,t in G:
        w='Frame 8 % lower, shelf above.' if c=='S3-3' else 'New wall: the blue of S3-3 with lamp glow.'
        json.dump({'by':'s3-art','note':'v2 after the check. '+w+' '+t,'source':f'work-s3/{O}/{s}.png'},open(f'{B}/frames/{s}.json','w'))
        tmp=f'{B}/frames/.{s}.tmp.png'; open(tmp,'wb').write(open(f'{O}/{s}.png','rb').read()); os.replace(tmp,f'{B}/frames/{s}.png')
    p=f'{B}/konte.json'; raw=open(p,encoding='utf-8').read(); k=json.loads(raw); before={x['id']:json.dumps(x) for x in k['cuts']}
    for x in k['cuts']:
        if x['id'] in('S3-1','S3-2'): x['panels']=[{'img':f'frames/{s}.png','name':n,'note':t} for cc,s,_,n,t in F if cc==x['id']]
    ch=[x['id'] for x in k['cuts'] if json.dumps(x)!=before[x['id']]]; assert ch==['S3-1','S3-2'],ch
    open(p+'.s3tmp','w',encoding='utf-8').write(json.dumps(k,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else '')); os.replace(p+'.s3tmp',p); print('placed',len(G),'changed cuts',ch)
