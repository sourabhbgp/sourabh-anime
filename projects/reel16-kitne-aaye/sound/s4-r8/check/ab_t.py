"""The three takes of her line over the same room and piano -> check/t-*-in.wav; vowel at the end of kaisi (F2 high = i, lower = e)"""
import sys; sys.path.insert(0,"../s3"); D=__import__("os").getcwd()
from lib345 import *
os.chdir(D); import parselmouth
bed=sum(sf.read(f"stems/{k}.wav")[0] for k in ("room","music","effects")); a=round(9.7*SR)
for t,(p,q),(u,v) in (("t-1",(.08,1.95),(.62,.95)),("t-2",(0,1.76),(.50,.82)),("t-3",(.04,2.32),(.62,.96))):
    s=Scene("x",3); s.line("l",f"takes/{t}.mp3",[(p,q,.19)],-1.5,.18,-18,None); y=s.lines["l"][:round(3*SR)]; sf.write(f"check/{t}-in.wav",limit(y+bed[a:a+len(y)]),SR,subtype="PCM_24")
    S=parselmouth.Sound(load(f"takes/{t}.mp3",0,3),SR); f=S.to_formant_burg(.01,5,5500,.025); print(t," ".join("%.2f:%.0f/%.0f"%(z,f.get_value_at_time(1,z),f.get_value_at_time(2,z)) for z in np.arange(u,v,.03)))
