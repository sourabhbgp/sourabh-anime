import json, subprocess, numpy as np
from PIL import Image, ImageDraw
d=json.load(open('../shots-v3.json'))
raw=subprocess.run(['ffmpeg','-v','error','-i','_trial-join.mp4','-vf','scale=96:170','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,170,96,3)
want=['H-01','H-02','H-05','H-06','H-07','S1-01','S3-A1','S3-A2','S3-A3','S3-B1','S3-03','S3-04','S3-05','S3-06','S3-07','E1-02']
cuts=[(s['id'],s['cut']) for s in d['shots'] if s['id'] in want]
per=8
for g in range(0,len(cuts),per):
    sheet=Image.new('RGB',(19*96,per*182),'black'); dr=ImageDraw.Draw(sheet)
    for r,(cid,t) in enumerate(cuts[g:g+per]):
        n0=round(t*30)
        for k in range(-6,13):
            sheet.paste(Image.fromarray(fr[min(max(n0+k,0),len(fr)-1)]),((k+6)*96,r*182+12))
        dr.text((2,r*182),f"{cid} cut {t:.2f}",fill='yellow')
    sheet.save(f'H/_qa/cuts_{g//per}.jpg',quality=85)
for name,(a,b) in {'slow2':(65.8,68.7),'a3':(69.6,70.95),'s305':(80.9,82.2),'floor':(84.3,87.4)}.items():
    n0,n1=round(a*30),round(b*30); idx=list(range(n0,n1,2 if name in('slow2','floor') else 1))[:48]
    cols=16; S=Image.new('RGB',(cols*96,((len(idx)+cols-1)//cols)*170))
    for i,n in enumerate(idx): S.paste(Image.fromarray(fr[n]),((i%cols)*96,(i//cols)*170))
    S.save(f'H/_qa/{name}.jpg',quality=85)
