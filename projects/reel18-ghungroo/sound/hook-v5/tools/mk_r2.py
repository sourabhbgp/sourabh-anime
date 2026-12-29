s=open("tools/build.py").read()
def R(a,b,c=1):
    global s
    assert s.count(a)>=1,a;s=s.replace(a,b)
def block(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
R("END=14.0","END=14.4")
block("CUTS=","\nF=lambda",'CUTS={"A1 foot lifted":[0,.2],"A2 step 1 lands":[.2,.9],"A1 step 2 lands":[.9,1.4],"A3 door open":[1.4,2.6],"A4 caught":[2.6,3.12],"B1 open eyes":[3.12,3.85],"B2 hurt":[3.85,5.0],"C boys":[5.0,6.35],"B2 again, slightly closer":[6.35,9.2],"D hem and door":[9.2,11.0],"E silent bells":[11.0,END]}')
R('lv=SP,wet=-18,tempo=1.):','lv=SP,wet=-18,tempo=1.,hd=2):')
R('-(lv+2),0)*.5','-(lv+hd),0)*.5')
R('c=db(lv+12);y=np.where','c=db(lv+11+hd/2);y=np.where')
block('B="takes/beta-1','# bells: real',''' 
ALT=len(sys.argv)>2 and sys.argv[2]=="alt"
B="takes/r2-disgust-1.mp3" if ALT else "takes/r2-snap-1.mp3"
sg=[(.0,.52),(.84,1.98),(2.47,3.42)] if ALT else [(.24,.84),(1.40,2.53),(3.07,3.97)];tp=1.12 if ALT else 1.08
son=line("SOURABH","Mummy!",3.20,B,[sg[0]],(),SP+1.5,-14,hd=5)+line("SOURABH","Is umar mein dance?",3.95,B,[sg[1]],(),SP+1.5,-14,tp,hd=5)\\
   +line("SOURABH","Sharam nahi aati?",5.16,B,[sg[2]],(),SP+2.5,-18,tp,hd=5)\\
   +line("SOURABH","Chal yaar, game laga.",9.42,"takes/r2-chal-1.mp3",[(.04,.75),(.88,1.45)],(.13,),SP-1,-12)
mum=line("MUMMY","Woh... bas aise hi, beta.",6.80,"takes/scene-1.mp3",[(3.76,4.43),(4.64,4.97),(5.10,6.41)],(.06,.03),SP-.5,-20)
'''.lstrip())
block("x=lev(fade(bright(load(G2,169.5","b+=room(put(pk(fade(bright(load(G,9.06",'''b=np.zeros(N)
foot=load("../s1/src/fs-788635.wav",1.78,2.05);foot=F(foot,90,"high")+2*sosfiltfilt(butter(2,[700,3500],"band",fs=SR,output="sos"),foot);foot=fade(foot,.002,.08)
on=lambda x:int(np.argmax(np.abs(x)>.35*np.abs(x).max()))/SR
def step(t,a,c,g,k):
    x=pk(fade(bright(load(G2,a,c)),.004,.1),g+4);m=db(g);x=m*np.tanh(x/m);put(x,t-on(x),b);y=pk(foot,g-3);put(y,t-on(y),b);T[k]=[round(t,2),round(t+c-a,2)]
step(.2,168.20,168.74,-7,"foot strike 1, bells");step(.9,168.73,169.42,-7,"foot strike 2, bells")
for t,a,g in ((.55,169.52,-19),(1.25,169.78,-19),(1.6,170.29,-17),(1.95,169.52,-19)):put(pk(fade(bright(load(G2,a-.02,a+.24)),.01,.1),g),t,b)
T["bells: soft sway between steps"]=[.55,2.2]
step(2.36,177.31,177.61,-7,"foot strike 3 begins")
b=room(b,-17);i,n=int(2.6*SR),int(.03*SR);b[i-n:i]*=np.linspace(1,0,n);b[i:]=0;T["bells: choked dead, caught"]=[2.57,2.6]
''')
R("),3.30,k=","),3.74,k=");R("load(G,9.06,9.34)),.004,.15),-15","load(G,9.06,9.27)),.004,.12),-17")
R("put(x,8.92,","put(x,9.23,");R("put(x,11.55,","put(x,11.85,");R('[11.9,END]','[12.2,END]')
R("tanh(x/c),.42,k=","tanh(x/c),1.12,k=");R("10.52-p","10.82-p");R('[10.52,10.9]','[10.82,11.2]')
R("rate=.917),1.2,k=","rate=.917),1.8,k=")
for a,c in(("0),11.95)","0),12.25)"),("12.15,q)","12.45,q)"),("13.2,q)","13.5,q)"),("[11.95,END]","[12.25,END]"),(".65,12.3,-22",".65,12.6,-22"),("1.,12.7,-24","1.,13.0,-24"),(".6,13.4,-22",".6,13.7,-22"),("[12.3,13.7]","[12.6,14.0]"),("q[int(11.9*SR)","q[int(12.2*SR)"),("put(q,11.9)","put(q,12.2)"),("[6.1,8.9]","[6.1,9.2]")):R(a,c)
import re
block('for n,s,a,b in (','))})',')'and 'for n,s,a,b in (("step1","bells",.2,.5),("step2","bells",.9,1.2),("sway","bells",1.6,1.8),("step3","bells",2.36,2.6),("handle","door",1.3,1.8),("laugh","laugh",1.8,3.1),("Mummy!","sourabh",3.2,3.8),("chhan","bells",3.74,3.94),("Is umar","sourabh",3.95,5),("Sharam","sourabh",5.16,6),("her line","mummy",6.8,9.15),("Chal","sourabh",9.42,10.8),("thud","door",10.8,11.05),("wall","through-wall",12.3,14.1),("bells after choke","bells",2.62,3.7),("bells at end","bells",12.6,14.3)')
open("tools/build_r2.py","w").write(s)
