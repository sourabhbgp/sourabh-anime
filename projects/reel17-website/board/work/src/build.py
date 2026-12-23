import sys; sys.path.insert(0,'projects/reel17-website/board/work/src')
from key import *
from PIL import ImageFilter,ImageDraw
from concurrent.futures import ThreadPoolExecutor
S='/private/tmp/claude-501/s/606503624752/scratchpad/'
plate=Image.open(B+'work/plate-room.png').convert('RGBA')
src={'S1-02':'back-raw','S1-03':'S1-03-raw','S1-04':'S1-04-raw','S1-05':'S1-05-raw','S1-05b':'S1-05b-fin','S1-06':'S1-06-fin','S1-07':'S1-07-fin'}
note={'S1-02':'from behind, left hand over the space bar','S1-02b':'same, thumb pressing the space bar','S1-03':'surprised and glad','S1-04':'amused, right palm open','S1-05':'quietly proud, right thumb to the screen','S1-05b':'same, eyes on the screen','S1-06':'leaning in, warm','S1-07':'easy goodbye, starting to turn back'}
def mk(i): return i,layer(*key(W+src[i]+'.png'))
L=dict(ThreadPoolExecutor(4).map(mk,src))
# pressed state: thumb area taken from the close crop, everything else is the S1-02 layer
X,Y=170,1020; big=1254
hand=[(400,262),(612,258),(590,282),(574,308),(562,338),(557,350),(575,335),(600,316),(630,292),(655,278),(680,271),(700,270),(722,274),(734,290),(737,308),(730,322),(712,338),(690,352),(660,368),(640,382),(618,402),(600,420),(588,440),(578,460),(566,480),(550,503),(530,522),(505,537),(475,550),(450,558),(434,567),(425,577),(414,597),(398,640),(380,680),(300,680),(300,262)]
zone=[(480,262),(620,262),(700,262),(860,262),(797,347),(747,417),(697,492),(652,567),(617,607),(600,625),(330,625),(480,480)]
def poly(q,blur): m=Image.new("L",(big,big),0); ImageDraw.Draw(m).polygon(q,fill=255); m=m.filter(ImageFilter.MaxFilter(7)) if blur==2 else m; return np.asarray(m.filter(ImageFilter.GaussianBlur(blur)).resize((360,360),Image.BOX)).astype(float)/255
P=np.asarray(Image.open(W+'press-raw.png').convert('RGB').resize((360,360),3)).astype(float); H=poly(hand,2)[...,None]; Z=poly(zone,7)[...,None]
b=np.asarray(L['S1-02']).astype(float); sub=b[Y:Y+360,X:X+360]; oa=sub[...,3:]/255
na=oa*(1-Z)+H*Z; prem=sub[...,:3]*oa*(1-Z)+P*H*Z
b=b.copy(); b[Y:Y+360,X:X+360]=np.dstack([np.where(na>0,prem/np.maximum(na,1e-3),0),na*255]).clip(0,255); L['S1-02b']=Image.fromarray(b.astype('uint8'),'RGBA')
sh=Image.new('RGB',(2000,1240)); 
for k,i in enumerate(sorted(L)):
    L[i].save(B+f'work/{i}-him.png'); p=plate.copy(); p.alpha_composite(L[i]); p=p.convert('RGB'); publish(i,p,note[i]); p.save(S+i+'.png')
    h=np.asarray(L[i])[...,3]; print(i,'bbox',L[i].getchannel('A').point(lambda v:255*(v>20)).getbbox(),'covers screen px',int((h[655:902,32:486]>128).sum()))
a=Image.open(S+'S1-02.png').crop((170,1020,530,1380)).resize((900,900),3); c=Image.open(S+'S1-02b.png').crop((170,1020,530,1380)).resize((900,900),3)
z=Image.new('RGB',(1800,900)); z.paste(a,(0,0)); z.paste(c,(900,0)); z.save(S+'press2.jpg',quality=93)
# halo check: every layer on white and on mid grey
z=Image.new('RGB',(2000,760),(200,60,200))
for k,i in enumerate(['S1-02','S1-05','S1-06','S1-07']):
    q=Image.new('RGBA',(1080,1920),(235,235,235,255)); q.alpha_composite(L[i]); z.paste(q.convert('RGB').crop((440,320,1080,920)).resize((500,469),3),(k*500,0))
z.crop((0,0,2000,469)).save(S+'halo.jpg',quality=93)
