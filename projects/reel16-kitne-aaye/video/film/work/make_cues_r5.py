"""make_cues_r5.py OUT.json : every line, sound and cut of film r5 in FILM seconds, from the scenes' own measured cue files. Run from the reel folder."""
import json,sys,os
O=sys.argv[1]; assert not os.path.exists(O); J=lambda f:json.load(open(f)); r=lambda x:round(x,2)
SC=[("hook",0,159),("scene 1",159,756),("scene 2",915,572),("scene 3",1487,426),("scene 4",1913,696),("scene 5",2609,612),("scene 6, the bat",3221,300),("the door",3521,174),("his face",3695,120),("the ball",3815,78),("the last face",3893,78),("black and white, the knees",3971,270)]
T={n:s/30 for n,s,_ in SC}; L=[]; S=[]; C=[]
line=lambda who,txt,t,g:L.append({"who":who,"text":txt,"start":r(t+g[0][0]),"end":r(t+g[-1][1]),"parts":[[r(t+a[0]),r(t+a[1])] for a in g]})
snd=lambda n,t,a,b=None:S.append({"sound":n,"start":r(t+a),**({"end":r(t+b)} if b is not None else {})})
cut=lambda f,w:C.append({"frame":f,"t":round(f/30,3),"picture":w})
# hook
h=J("sound/hook-push/cues-r7.json")["sounds"]; line("SISTER","Bhaiya, chalo na, ek over!",0,[h["line-sister"]]); line("BETA","Jao yahan se!",0,[h["line-beta"]])
for k in h:
    if not k.startswith("line-") or "breath" in k: snd({"fx-land":"thud, she lands","fx-thali":"CLANG, the plate","line-her-breath":"her breath","line-his-breath":"his breath"}.get(k,k.replace("fx-","")),0,*h[k][:2])
for f,w in ((0,"the push"),(69,"she lands"),(91,"her face"),(117,"his hand"),(153,"near black, 0.20 s"),(159,"the table, '100 din pehle'")): cut(f,w)
# scene 1: old film time + 0.70. Words measured from sound/s1r7/stems/voice.wav, sounds from s1 round 2's list + 0.20 (round 7)
t=.7
for w,x,g in (("BETA","Papa! Eighty-two aaye!",[(5.80,6.26),(6.65,7.51)]),("PAPA","Arre waah! Aur baaki eighteen kahan gaye?",[(8.66,11.48)]),("SISTER","Bhaiya, ek over!",[(15.46,16.04),(16.21,17.17)]),("PAPA","Bat ab entrance ke baad, haan?",[(18.15,19.65),(20.66,20.97)]),("PAPA","Sau din hi toh hain.",[(23.20,24.26)]),("BETA","Papa... kisi ko dena mat.",[(26.05,26.79),(27.14,28.02)])): line(w,x,t,g)
for n,*a in (("spoon",4.72),("spoon",5.14),("evening street comes in",5.0,5.9),("paper",6.31),("spoon",8.0),("family laugh",11.62,13.4),("his breath",14.55,14.89),("fingers on the grip",16.1),("ball",16.51),("toe on the rug",17.5),("Papa grips the bat",18.26),("bat leaves his hands",18.75,19.12),("bat slides on the almirah",22.47,23.10)): snd(n,t,*a)
# scene 2
t=T["scene 2"]; q=J("sound/s2r3b/cues-s2r3b.json"); g=q["word_groups"]; G=lambda *k:[g[x] for x in k]
line("PAPA","Aur, taiyaari kaisi chal rahi hai?",t,G("E1 PAPA Aur,","E1 PAPA taiyaari kaisi chal rahi hai?")); line("BETA","Badhiya, Papa.",t,G("E1 BETA Badhiya,","E1 BETA Papa.")); line("PAPA","Aur, taiyaari?",t,G("E2 PAPA Aur,","E2 PAPA taiyaari?"))
def listed(q,t):
    for k,v in q["sounds"].items():
        for e in v: snd(k,t,*((e["start"],e["end"]) if isinstance(e,dict) else e[:2]))
listed(q,t); snd("rain",t,7.07,10.96)
# scene 3
t=T["scene 3"]; q=J("sound/s3-r3/cues-s3-r3.json"); g=q["word_groups"]
line("PAPA","Ab so jao, Sourabh.",t,G("PAPA Ab so jao,","PAPA Sourabh.")); snd("Papa's yawn",t,*g["PAPA (yawn)"]); line("BETA","Papa... agar entrance mein fail ho gaya toh?",t,G("BETA Papa...","BETA agar entrance mein fail ho gaya toh?")); line("PAPA","Aisa sochte bhi nahi.",t,G("PAPA Aisa sochte bhi nahi.")); line("PAPA","Tum kar loge.",t,G("PAPA Tum kar loge.")); listed(q,t)
# scene 4
t=T["scene 4"]; q=J("sound/s4-r8/cues-s4-r8.json")
for k,v in q["words"].items():
    w,x=k.split(" ",1)
    if x[0]=="(": snd("his "+x.strip("()"),t,v[0][0],v[-1][1])
    else: line(w,x,t,v)
listed(q,t)
# scene 5
t=T["scene 5"]; q=J("sound/s5-r4/cues-s5-r4.json"); g=q["words"]
line("SISTER","Bhaiya, chalo na, ek over!",t,g["sister"]); line("BETA","Jao yahan se!",t,g["beta"]); line("SISTER","Aapne bola tha, kisi ko nahi.",t,g["bola"]); line("BETA","Tum 'kisi' thodi ho.",t,g["kisi"]); snd("his breath",t,*g["his-breath"][0][:2]); snd("his long breath out",t,*g["breath-out"][0][:2]); listed(q,t)
for f,w in ((2676,"scene 5: he hears it"),(2711,"his hand"),(2744,"he does not turn, she gets up and goes"),(2840,"the rice"),(2915,"she plays alone"),(3002,"on his knees, the bat")): cut(f,w)
# scene 6 and the end
t=T["scene 6, the bat"]; q=J("sound/s6-r7/cues-s6-r7.json"); g=q["word_groups"]
for k in g:
    w,x=k.split(" ",1); line(w,x,t,[[g[k][0],g[k][1]]])
listed(q,t); snd("ALL SOUND STOPS (only room air)",t,16.75)
for n,s,_ in SC[2:]: cut(s,n)
M=[("Schubert D959 Andantino, comes in after the hook",5.3,30.5+16.04),("the same piece, from 'Aao na, beta' to the dead stop",T["scene 4"]+5.13,t+16.75),("the theme of scene 1 again",t+29.10,t+33.97)]
X=json.load(open(sys.argv[2])) if len(sys.argv)>2 else []                        # cuts found by the picture scan that are not in the list
have=[c["frame"] for c in C]; [cut(f,w) for f,w in X if f not in have]
# r5: everything from old film 5.30 on is 12 frames (0.40 s) later, only the table itself, its text and the piano's entry stay
Z=.4
for x in L:
    if x["start"]>5.3: x["start"]=r(x["start"]+Z); x["end"]=r(x["end"]+Z); x["parts"]=[[r(a+Z),r(b+Z)] for a,b in x["parts"]]
for x in S:
    if x["start"]>5.3:
        for k in ("start","end"):
            if k in x: x[k]=r(x[k]+Z)
C=[c if c["frame"]<=159 else {**c,"frame":c["frame"]+12,"t":round((c["frame"]+12)/30,3)} for c in C]; SC=[(n,s if s<=159 else s+12,l+12 if s==159 else l) for n,s,l in SC]; M=[(a,b if b==5.3 else b+Z,c+Z) for a,b,c in M]
D={"_":"Film r5. FILM seconds, 0.00 = first frame; frame = round(t * 30). Words and sounds from the scenes' measured cue files (28 to 30 dB under the loudest). Old film r3 time: scenes 1 and 2 = r3 + 1.10 (from the 82 sheet on); r5 = r4 + 0.40.","length_s":round(4253/30,3),"frames":4253,"scenes":[{"scene":n,"frame":s,"start":round(s/30,3),"length":round(l/30,3)} for n,s,l in SC],"lines":sorted(L,key=lambda x:x["start"]),"sounds":sorted(S,key=lambda x:x["start"]),"cuts":sorted(C,key=lambda x:x["frame"]),"music":[{"what":a,"start":r(b),"end":r(c)} for a,b,c in M],"text_on_screen":[{"text":"100 din pehle","start":5.43,"end":7.27,"note":"whole and readable; the 82 sheet slides over it from 7.23"}]}
json.dump(D,open(O,"w"),indent=1); n=" ".join(x["text"].lower() for x in L); print(len(L),"lines",len(S),"sounds",len(C),"cuts | entrance",n.count("entrance"),"result",n.count("result"))
for a in D["lines"]: print("%6.2f %6.2f %s: %s"%(a["start"],a["end"],a["who"],a["text"]))
p=D["lines"]; print("overlaps:",[(a["text"],b["text"]) for a,b in zip(p,p[1:]) if b["start"]<a["end"]-.02])
