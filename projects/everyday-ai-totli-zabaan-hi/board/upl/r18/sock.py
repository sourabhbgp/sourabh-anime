import numpy as np
from PIL import Image, ImageDraw, ImageFilter
B='/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi/board/'
new=Image.open(B+'chatgpt/r18/S1.png').convert('RGB').resize((939,1674),Image.LANCZOS)
P=np.array(new).copy()
# fill wall right of her hair edge (x445-472, y485-562) with plain wall from x475-502
P[485:562,445:472]=P[485:562,475:502]
plate=Image.fromarray(P); plate.save(B+'upl/r18/socket-plate-S2.png')
def poly(f):
    if f=='S2-04b': return [(470,488),(622,488),(622,880),(438,880),(438,606),(470,606)]
    return [(448,488),(622,488),(622,880),(438,880),(438,604),(448,604)]
out=[]
for f in ['S2-02a','S2-02b','S2-04a','S2-04b']:
    src=plate if f!='S2-04b' else new
    fr=Image.open(B+'ekonte/'+f+'.png').convert('RGB')
    m=Image.new('L',fr.size,0); ImageDraw.Draw(m).polygon(poly(f),fill=255); m=m.filter(ImageFilter.GaussianBlur(3))
    o=Image.composite(src.resize(fr.size),fr,m); o.save(B+'ekonte/'+f+'.png')
    out.append(o.crop((360,420,660,920)))
S=Image.new('RGB',(1220,500),'white')
for i,o in enumerate(out): S.paste(o,(i*305,0))
S.save('/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/85777aa6-109a-4905-9a4d-59ca72dbf794/scratchpad/rc/sockpaste.png')
