import subprocess
from PIL import Image,ImageDraw,ImageFont
V='/Users/sourabh/Desktop/darwaza-r14a.mp4'
# (sample time, range, id, shows, story, jump-note)
S=[
(0.3,'0:00-0:00.6','S1-H1 rises','68','68',''),
(2.3,'0:01.6-0:03','S1-H4 floor face','68','68',''),
(4.5,'0:03-0:06','S1-H6/H9 floor wide','68','68',''),
(7.5,'0:06-0:15','S2 door, child','30','30',''),
(21.5,'0:20-0:22','S3-02 arms open','48','48',''),
(28.0,'0:27-0:29','S3-03c close','48 +1 grey lock','48',''),
(31.0,'0:29-0:32','S3-04 at door','48','48',''),
(38.5,'0:35-0:41','S3-05 close, wet','48','48',''),
(41.5,'0:41-0:43','S4-01 porch, back','48 (back)','48',''),
(49.0,'0:47-0:52','S4-03 chair, phone','48 +grey strands','48',''),
(53.5,'0:53-0:54','S5-01 flare, call','"55" = 48 face+grey','55','STEP 1: hair only'),
(63.5,'1:01-1:06','S5-04 "Haan haan"','"55" = 48 face+grey','55','HIS FRAME'),
(67.5,'1:06-1:08','S5-05 phone in lap','55 (hands young)','55',''),
(70.0,'1:08-1:11','S5-06 next evening','"55" = 48 face+grey','55->65',''),
(71.6,'1:11.4-1:12','S7 echo H1c rises','68','68','JUMP 55>68 in 1 cut'),
(79.0,'1:18-1:21','S7-H floor + bump','68','68',''),
(83.0,'1:21-1:26','S7-HC face close','68','68',''),
(87.0,'1:26-1:28','S8-01 shoes','68','68',''),
(92.5,'1:31-1:34','S8-04 gate','68','68',''),
(102.0,'1:40-1:43','S9-02 phone','68','68',''),
(122.5,'2:01-2:04','S10-04 rises','68','68',''),
(125.0,'2:04-2:07','S10-06 door, back','68 (back)','68',''),
(132.0,'2:10-2:14','S10-09 close','68','68',''),
(145.5,'2:23-2:28','S10-12 close','68','68',''),
(155.5,'2:33-2:38','S10-15 wipe','68','68',''),
(160.0,'2:38-2:41','S10-16 close','68','68',''),
]
W=200;H=int(W*16/9);LB=78
f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',14)
fb=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',15)
cols=9;rows=(len(S)+cols-1)//cols
sheet=Image.new('RGB',(cols*W,rows*(H+LB)+40),'white');d=ImageDraw.Draw(sheet)
d.text((8,10),'Reel 14 r14a: every Mummy shot. Label: time | shot | age it SHOWS | story age. Red = visible face-age jump.',fill='black',font=fb)
for i,(t,rng,sid,shows,story,note) in enumerate(S):
    p=f'work/am{i:02d}.png'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(t),'-i',V,'-frames:v','1',p],check=True)
    im=Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS)
    x=(i%cols)*W;y=40+(i//cols)*(H+LB)
    sheet.paste(im,(x,y))
    col='red' if note.startswith(('STEP','JUMP','his')) else 'black'
    if col=='red': d.rectangle([x+1,y+1,x+W-2,y+H-2],outline='red',width=4)
    d.text((x+4,y+H+2),rng,fill='black',font=f)
    d.text((x+4,y+H+18),sid,fill='black',font=fb)
    d.text((x+4,y+H+36),f'shows {shows}',fill=col,font=f)
    d.text((x+4,y+H+52),f'story {story}  {note}',fill=col,font=f)
sheet.save('age-map.png');print(sheet.size)
