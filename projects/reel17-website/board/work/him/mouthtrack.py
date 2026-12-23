"""states per reel frame from the locked voice: 0 closed 1 slight 2 open(a) 3 wide(aa) 4 round(o,u) 5 ee(i,e). -> mouth.json"""
import json,subprocess,sys
H='projects/reel17-website/board/work/him/'; V='projects/reel17-website/audio/stems/r2/voice.wav'
lf=json.loads(subprocess.run([sys.executable,'scripts/lipflap.py',V,'30'],capture_output=True,text=True,check=True).stdout)['states']; lf+= [0]*(684-len(lf))
T=json.load(open('projects/reel17-website/audio/timing-r2.json')); L=[s for s in T['sounds'] if s.get('kind')=='line'] if any(s.get('kind')=='line' for s in T['sounds']) else T['lines']
words=json.load(open('projects/reel17-website/audio/voice/heard-r2-take-3.json'))['words']
# syllable vowels per heard word; capital M B P in front = lips meet first, trailing ! = lips meet at the end
SY=[['a','e'],['aa!'],['a!'],['Pu','e'],['e'],['e'],['i','i','o'],['e','e'],['Ba','aa','e'],['o'],['o'],['Me','e'],['e','aa'],['Ba','aa'],['i'],['a','aa','i'],['aa','aa'],['a','i','e'],['a!'],['e!'],['Baa'],['e!'],['aa!'],['Bi'],['Ba','aa'],['a','e'],['o'],['i'],['Baa','o'],['Me'],['a','o'],['Mi','e'],['e'],['e'],['i','i','o'],['Me']]
N=[2,8,5,7,5,3,6]; SH={'a':2,'aa':3,'o':4,'u':4,'i':5,'e':5}
st=[0]*684; vow=[None]*684; shut=set(); k=0; log=[]
for l,n in zip(L,N):
    off=l['start']-l['take_from']
    for w,sy in zip(words[k:k+n],SY[k:k+n]):
        a,b=w['s']+off,w['e']+off; d=(b-a)/len(sy); log.append((round(a,2),round(b,2),sy))
        for j,s in enumerate(sy):
            v=s.strip('MBP!'); f0,f1=round((a+j*d)*30)-1,round((a+(j+1)*d)*30)-1
            for f in range(f0,f1+1): vow[f]=SH[v]
            if s[0] in 'MBP': shut.update((f0-1,f0))
            if s[-1]=='!': shut.update((f1-1,f1))
    k+=n
    f0,f1=int(l['start']*30)-1,int(l['end']*30)
    for f in range(f0,f1+1):
        s=lf[f]; st[f]=0 if s==0 else 1 if s==1 else (vow[f] or 2) if not(s==2 and vow[f]==3) else 2
        if f in shut and f0+1<f: st[f]=0
# hold every shape at least 2 frames
i=0
while i<684:
    j=i
    while j<684 and st[j]==st[i]: j+=1
    if j-i==1 and 0<i<683: st[i]=st[i-1] if st[i-1] else (st[j] if j<684 else 0)
    i=j
i=0
while i<684:                              # a shape held over 5 frames gets a half-closed dip in its middle
    j=i
    while j<684 and st[j]==st[i]: j+=1
    if st[i]>1 and j-i>5: m=(i+j)//2; st[m-1:m+1]=[1,1]
    i=j
for l in L: st[min(683,int(l['end']*30)+1)]=0
json.dump(st,open(H+'mouth.json','w'))
if __name__=='__main__':
    for l in L:
        a,b=int(l['start']*30)-2,int(l['end']*30)+3; print(l['id'],a,b,''.join(map(str,st[a:b])),'| flap',''.join(map(str,lf[a:b])))
    out=[f for f in range(684) if st[f] and not any(int(l['start']*30)-2<=f<=int(l['end']*30)+1 for l in L)]; print('open in pauses:',out); print(log[7],log[-1])
