#!/usr/bin/env python3
"""The one table everything reads: lines.json, slots.md, script-te.txt, script-te-roman.txt.
Times: the POSTED audio (voice stems, -42 dB; same clock as poora-final.mp4). phr = the Hindi phrases; mute = window taken
out of the Hindi voice stem; room = how far the Telugu may run (next line, sound or cut that matters)."""
import json
from pathlib import Path
ME = Path(__file__).resolve().parent
L = [
("01","1","02","BULLY",[(3.29,4.26),(4.43,6.08)],(3.1,6.6),6.50,"Abey... tera khaana jala hua kyun hai?","రేయ్... నీ చపాతీ ఏంట్రా, ఇలా మాడిపోయింది?","Rey... nee chapaathi entraa, ilaa maadipoyindi?","Hey... what's with your chapati, all burnt like this?","ON to 5.53, then off (his soft head in the foreground of 03)"),
("02","1","03","LEADKID",[(7.96,9.35)],(7.7,9.9),10.0,"Mummy ne banaya hai.","మా అమ్మ చేసింది.","Maa amma chesindi.","My mom made it.","ON, close"),
("03","1","03","LEADKID",[(10.40,11.66)],(10.1,12.15),11.77,"Sach mein achha hai.","నిజంగా బాగుంది.","Nijangaa baagundi.","It's really good.","ON, close"),
("04","1","04","BULLY",[(12.28,13.90),(14.05,15.58)],(12.15,15.70),15.70,"Toh teri mummy ka khaana... bahut bekaar hoga.","అంటే మీ అమ్మ వంట... పరమ చెత్తన్నమాట.","Ante mee amma vanta... parama chetthannamaata.","So your mom's cooking... is absolute rubbish, then.","ON, close, to 15.47"),
("05","2","02","BULLY",[(31.14,31.94),(32.06,34.02)],(30.9,38.95),34.05,"Abey, teri mummy ne phir koyla bhej diya?","రేయ్, మీ అమ్మ మళ్ళీ బొగ్గులు పంపిందా?","Rey, mee amma mallee boggulu pampindaa?","Hey, did your mom send coal again?","ON to 33.93"),
("06","2","03","KIDTWO",[(34.07,34.44),(34.73,35.36),(35.80,36.53),(36.69,37.45)],None,37.90,"Oye, sab dekho! Iska khaana phir jal gaya!","ఏయ్, చూడండ్రా! వీడి చపాతీ మళ్ళీ మాడిందిరోయ్!","Ey, choodandraa! Veedi chapaathi mallee maadindiroy!","Hey, look, all of you! His chapati is burnt again!","ON to 36.20, then small in the wide"),
("07","3","02","MUMMY",[(60.46,62.10)],(60.2,62.5),62.25,"Le beta, tera tiffin.","ఇదిగో నాన్నా, నీ టిఫిన్ బాక్స్.","Idigo naannaa, nee tiffin box.","Here, son, your tiffin box.","ON, over his shoulder"),
("08","3","03","MUMMY",[(62.60,63.73),(64.15,65.35),(66.06,66.90),(67.22,68.48)],(62.5,69.0),68.60,"Maaf karna beta... kal bhi jal gaya tha na? Meri aankhein... ab theek se dikhta nahi.","ఏమనుకోకు నాన్నా... నిన్న కూడా మాడిపోయింది కదా? నా కళ్ళు... ఇప్పుడు సరిగా కనిపించట్లేదు.","Emanukoku naannaa... ninna koodaa maadipoyindi kadaa? Naa kallu... ippudu sarigaa kanipinchatledu.","Don't mind me, son... it got burnt yesterday too, didn't it? My eyes... they don't see properly now.","ON, close (eyes down from 65.60)"),
("09","3","04","LEADKID",[(69.20,70.38),(71.13,71.72),(72.13,72.66)],(69.0,73.10),72.75,"Koi baat nahi, Mummy. Achha tha. Sach mein.","పర్లేదమ్మా. బాగుంది. నిజంగా.","Parledammaa. Baagundi. Nijangaa.","It's okay, Amma. It was good. Really.","ON, close (wet eyes; smile from 70.35)"),
("10","3","05","LEADKID",[(73.40,74.40)],(73.38,74.42),74.55,"Thank you, Mummy.","థాంక్యూ అమ్మా.","Thank you, Ammaa.","Thank you, Amma.","ON"),
("11","3","06","MUMMY",[(75.04,75.95)],(74.95,76.6),76.6,"Thank you, beta.","థాంక్యూ నాన్నా.","Thank you, naannaa.","Thank you, son.","ON"),
("12","4","41","BULLY",[(81.83,82.33),(82.57,83.49),(83.88,84.97)],(81.6,85.7),86.2,"Chal, dekhte hain aaj ka...","సరే, చూద్దాం... ఇవాళ ఏముందో...","Sare, chooddaam... ivaala emundo...","Okay, let's see... what it is today...","ON, two-shot (right)"),
("13","4","44","LEADKID",[(98.69,99.69),(99.95,102.41)],(98.4,103.1),102.42,"Lagta hai aaj Mummy ne kuch alag tarah se banaya hai.","ఇవాళ... అమ్మ ఏదో వేరేగా చేసినట్టుంది.","Ivaala... amma edo veregaa chesinattundi.","Today... looks like Amma made it somehow different.","ON, close"),
("14","6","61","LEADKID",[(113.42,115.45)],(113.2,116.0),115.9,"Ab jala hua nahi lagta...","ఇప్పుడు మాడినట్టు లేదు...","Ippudu maadinattu ledu...","It doesn't taste burnt any more...","ON, close"),
("15","6","61","LEADKID",[(116.39,117.69)],(116.1,118.1),118.1,"Thank you, Mummy.","థాంక్యూ అమ్మా.","Thank you, Ammaa.","Thank you, Amma.","ON, close"),
("16","6","61","LEADKID",[(119.16,120.68),(121.31,123.22)],(118.6,123.95),123.55,"Aapko dikhta bhi nahi... phir bhi aap itni koshish karti ho.","నీకు కళ్ళే కనిపించవు... అయినా నా కోసం ఇంత కష్టపడతావు.","Neeku kalle kanipinchavu... ayinaa naa kosam intha kashtapadathaavu.","You can't even see... and still you try so hard for me.","ON, close, tears"),
]
K = "id scene shot speaker phrases mute room_end hindi te roman gloss camera".split()
D = [dict(zip(K, l)) for l in L]
for d in D: d["start"], d["end"] = d["phrases"][0][0], d["phrases"][-1][1]; d["slot_s"] = round(d["end"] - d["start"], 2)
KEEP = [("the bully's laugh (Hindi stem)", 15.70, 17.40), ("the bully's snort (rebuilt from its take: KID2's Hindi sat on it)", 34.15, 35.25),
        ("KID2's laugh (rebuilt from its take, 0.40 s later: the Telugu shout is longer)", 37.95, 38.95), ("the boy's in-breath before Thank you", 73.10, 73.38), ("his out-breath", 74.42, 74.75),
        ("his out-breath after Thank you", 118.12, 118.45), ("his in-breath in the line 16 gap (rebuilt)", 120.96, 121.26)]
json.dump(dict(lines=D, keep=KEEP), open(ME / "lines.json", "w"), ensure_ascii=False, indent=1)
t = ["# Poora line slots, from the POSTED audio", "", "Seconds on poora-final.mp4's clock. Room = free time after the Hindi before the next line, sound or cut.", "",
     "| id | sc | shot | start | end | slot | room | who | Hindi (roman) | camera |", "|---|---|---|---|---|---|---|---|---|---|"]
t += [f"| {d['id']} | {d['scene']} | {d['shot']} | {d['start']:.2f} | {d['end']:.2f} | {d['slot_s']:.2f} | {d['room_end']-d['end']:.2f} | {d['speaker']} | {d['hindi']} | {d['camera']} |" for d in D]
t += ["", "## Wordless voice kept from the Hindi", ""] + [f"- {a:.2f} to {b:.2f}: {n}" for n, a, b in KEEP]
t += ["", "The fx and amb stems hold no Hindi words (Whisper hi/en: nothing but noise loops); they are free crowd and room sounds."]
(ME / "slots.md").write_text("\n".join(t) + "\n")
(ME / "script-te.txt").write_text("\n".join(f"{d['id']} [{d['speaker']}] {d['te']}" for d in D) + "\n")
r = ["# Poora Telugu script v1. Hindi | Telugu in roman | English | slot seconds", ""]
for d in D: r += [f"{d['id']}  scene {d['scene']}, {d['speaker']}, {d['start']:.2f} to {d['end']:.2f}, slot {d['slot_s']:.2f} s", f"    Hindi:   {d['hindi']}", f"    Telugu:  {d['roman']}", f"    English: {d['gloss']}", ""]
(ME / "script-te-roman.txt").write_text("\n".join(r))
