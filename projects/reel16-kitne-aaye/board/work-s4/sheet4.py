"""preview/s4-sheet.png: scene 4 in film order, scene times, words, one plain line each."""
import json,os
from PIL import Image,ImageDraw,ImageFont
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board')
A='/System/Library/Fonts/Supplemental/Arial'; F=ImageFont.truetype(A+'.ttf',17); FB=ImageFont.truetype(A+' Bold.ttf',18); R=json.load(open('work-s4/out/info/report.json'))
T=[('S4-1b','0.00-0.95','','His eyes go away first.'),('S4-1c','0.35-1.05','BETA "Mummy..."',''),('S4-1a','0.95-2.30','BETA "thodi der"','Eyes on the seat beside her.'),('S4-1d','0.52, 0.80','','Needles, second state.'),('S4-1e','2.30-2.75','BETA "...aapke paas"','She parks the needles, takes the ball.'),('S4-1f','2.75-3.05','BETA "...baith jaaun?"','The ball comes off the seat.'),('S4-1g','3.05-4.30','MUMMY (off) "Aao na, beta."','The seat is free.'),('S4-1h','4.30-4.90','MUMMY (off) "beta."','His brows ease. Held to the cut.'),
('S4-2d','4.90-6.17','','CUT on the cushion sound: already resting on her arm.'),('S4-2h','5.31, 5.62, 6.31','','Needles, second state.'),('S4-2e','6.17-6.50','BETA (long breath out)','He lets go.'),('S4-2f','6.50-7.25','BETA (long breath out)','His whole weight is in her.'),('S4-2g','6.90','','One blink.'),
('S4-3a','7.25-7.50','','Close. Awake.'),('S4-3b','7.35','','One blink.'),('S4-3l','7.32, 9.43, 9.79','','Her hand works on.'),('S4-3c','7.57-8.04','BETA (short breath in)','He is about to say it.'),('S4-3d','8.04-9.50','MUMMY (off) "Result aaya, beta?"','He stops. Same tired eyes.'),('S4-3e','9.50-9.65','','Lips close.'),('S4-3f','9.65-9.85','','Eyes drop.'),('S4-3g','9.85-10.00','','His head comes off her.'),('S4-3h','10.00-10.11','','A gap.'),('S4-3k','10.13','BETA "Abhi nahi aaya."','Lips shut (bh).'),('S4-3i','10.11-11.36','BETA "Abhi nahi aaya."','Open mouth.'),('S4-3j','10.11-11.36','BETA "Abhi nahi aaya."','Wide mouth.'),
('S4-4a','11.40-11.55','','He sits up.'),('S4-4b','11.55 on','','The thin cover smile.'),('S4-4c','11.57-12.32','BETA "Aa jayega."','Open mouth.'),('S4-4d','11.57-12.45','BETA "Aa jayega."','Round mouth.'),('S4-4e','12.61-13.62','BETA "Aap tension mat lo."','She looks at him.'),('S4-4f','13.62-13.70','','She smiles.'),('S4-4g','13.70-13.90','','She looks down, his smile goes.'),('S4-4h','13.90-15.13','','The face she does not see. Held to the cut.'),('S4-4j','13.92, 14.28, 14.70','','Needles, second state.'),
('S4-5c','15.13-16.45','','CUT on the cushion sound: the seat is empty. Hands stop at 16.10.'),('S4-5d','15.31, 15.76','','Needles, second state.'),('S4-5e','16.45-17.50','','She looks at the empty seat. Cut.')]
OUT={'S4-1i','S4-2a','S4-2b','S4-2c','S4-4i','S4-5a','S4-5b'}; assert {t[0] for t in T}==set(R)-OUT and len(T)==len(R)-7
TW,TH,CAP,N=240,427,134,10; rows=-(-len(T)//N); S=Image.new('RGB',(N*(TW+10)+10,rows*(TH+CAP+14)+10),'white'); d=ImageDraw.Draw(S)
def wrap(t,f,w=TW-4):
    o,l=[],''
    for x in t.split():
        if d.textlength((l+' '+x).strip(),font=f)>w: o.append(l); l=x
        else: l=(l+' '+x).strip()
    return o+([l] if l else [])
for i,(k,t,w,p) in enumerate(T):
    x=10+(i%N)*(TW+10); y=10+(i//N)*(TH+CAP+14); S.paste(Image.open(f'work-s4/out/film/{k}.png').convert('RGB').resize((TW,TH),Image.LANCZOS),(x,y)); yy=y+TH+4
    for s,f,c in [(f'{k[3:]}   {t}',FB,'black')]+[(l,F,(150,30,40)) for l in wrap(w,F)]+[(l,F,(60,60,60)) for l in wrap(p,F)]: d.text((x,yy),s,font=f,fill=c); yy+=21
S.save('preview/s4-sheet.png'); print(S.size)
