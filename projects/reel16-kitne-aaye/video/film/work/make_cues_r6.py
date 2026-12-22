"""make_cues_r6.py : cues-film-r6.json = r5's cues (same length, same times), the tick is now the door. From the reel folder."""
import json,os
O="video/film/cues-film-r6.json"; assert not os.path.exists(O); D=json.load(open("video/film/cues-film-r5.json")); q=json.load(open("sound/s6-r8/cues-s6-r8.json"))["sounds"]["door"][0]; t=3233/30; n=0
for x in D["sounds"]:
    if x["sound"]=="tick" and abs(x["start"]-123.58)<.02: x.update(sound="the door opens, soft wood",start=round(t+q["start"],2),end=round(t+q["end"],2)); n+=1
assert n==1; D["_"]=D["_"].replace("Film r5.","Film r6 (r5 with a new door sound, a louder last theme, Mummy's arm and Papa's mouth repainted; every time is r5's)."); D["music"][-1]["what"]+=", 8 dB louder than in r5"
json.dump(D,open(O,"w"),indent=1); print("ok",D["frames"],len(D["lines"]),"lines",len(D["sounds"]),"sounds",len(D["cuts"]),"cuts")
