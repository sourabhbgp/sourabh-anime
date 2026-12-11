#!/usr/bin/env python3
"""The one table everything reads: lines.json, slots.md, script-te.txt, script-te-roman.txt (job 1, steps 3 and 4).
Times: the POSTED audio (r14n voice stem, 5 ms energy + Whisper hi words; the lane boy of scene 6 from the hook stem).
phr = the Hindi phrases (start, end) inside the line; mute = the window taken out of the Hindi voice stem;
room = how far the Telugu may run (the next line, sound or cut that matters)."""
import json
from pathlib import Path
ME = Path(__file__).resolve().parent
# id, scene, speaker, age, phrases, mute, room_end, hindi roman, te, te roman, gloss, cam, treatment
L = [
("01","1","MUMMY",68,[(0.20,1.08)],(0.0,1.30),1.33,"Aa rahi hoon!","వస్తున్నా!","Vastunnaa!","Coming!","ON, face, to 0.57 (feet after)","hall, close (hook mix, no glue)"),
("02","2","MUMMY",30,[(7.20,8.81),(9.10,9.86)],(7.0,10.25),10.40,"Ghanti tod doge kya! Ungli hatao!","బెల్లు పగలగొడతావా ఏంటి! వేలు తియ్యి!","Bellu pagalagodathaavaa enti! Velu tiyyi!","Will you break the bell! Take your finger off!","off: her back","close, bright porch room, pan -0.08"),
("03","3","MUMMY",48,[(17.48,20.14)],(17.3,20.19),20.20,"Aaoge toh ghanti aaram se bajana!","వచ్చినప్పుడు బెల్లు మెల్లగా కొట్టు!","Vacchinappudu bellu mellagaa kottu!","When you come, ring the bell gently!","ON, medium","close, calling into the lane (lane room -16)"),
("04","3","BETA",25,[(20.76,21.66)],(20.72,21.80),21.84,"(laughs) Bilkul nahi!","అస్సలు కుదరదు!","Assalu kudaradu!","No way!","ON, cab window","-2 dB, LP 11 > 9 kHz, lane -15"),
("05","3","BETA",25,[(21.90,23.48),(23.59,24.60)],(21.80,25.30),26.5,"Jab tak daantogi nahi, ungli nahi hataunga!","నువ్వు తిట్టేదాకా, వేలు తియ్యను!","Nuvvu tittedaakaa, velu tiyyanu!","Till you scold me, I will not take my finger off!","off: the cab far, then her face","going away: -3 > -6.5 dB, LP 9 > 5 kHz, lane -12 > -10.5, pan 0 > -0.2"),
("06","4","BETA",25,[(30.90,31.51),(31.80,32.48)],(30.7,32.85),32.90,"Mummy! Pahunch gaya!","అమ్మా! చేరిపోయాను!","Ammaa! Cheripoyaanu!","Amma! I've reached!","ON, airport","direct, dry, open-air snow room -22"),
("07","4","BETA",25,[(33.86,34.56),(34.68,35.80)],(33.3,36.2),36.4,"Aur haan, khaana bhi kha liya!","అన్నట్టు, అన్నం కూడా తినేశాను!","Annattu, annam koodaa tineshaanu!","Oh, and I've eaten too!","off: her listening","PHONE 320-3300 Hz"),
("08","5","MUMMY",55,[(38.34,38.84),(39.28,40.58)],(38.1,40.95),41.20,"Beta, is saal toh aaoge na?","నాన్నా, ఈ ఏడాదైనా వస్తావుగా?","Naannaa, ee edaadainaa vastaavugaa?","Son, this year at least you'll come, right?","off: him listening","PHONE 320-3300 Hz, pan 0.08"),
("09","5","BETA",30,[(41.34,42.67),(42.92,44.08),(44.36,44.90)],(41.1,45.3),45.40,"Dekhta hoon, Mummy... meeting shuru ho rahi hai, kal karta hoon.","చూస్తానమ్మా... మీటింగ్ స్టార్ట్ అవుతోంది, రేపు చేస్తా.","Choosthaanammaa... meeting start avutondi, repu chesthaa.","I'll see, Amma... a meeting is starting, I'll call tomorrow.","ON, close","close, office room -24"),
("10","5","MUMMY",55,[(46.84,48.62),(49.00,50.40)],(46.73,50.75),51.50,"(laughs softly) Haan haan, tum kaam karo. Main kahan bhaagi ja rahi hoon.","సరే సరే, నువ్వు పని చూసుకో. నేనెక్కడికి పోతాలే.","Sare sare, nuvvu pani choosuko. Nenekkadiki pothaale.","Okay, okay, you see to your work. Where would I go.","ON, close, to 50.70","close, hall -20"),
("11","6","MUMMY",68,[(53.05,53.92)],(52.9,54.2),54.10,"Aa rahi hoon! (hook echo)","వస్తున్నా!","Vastunnaa!","Coming!","off: the bell, her feet","same audio as 01 (no glue)"),
("12","6","LANEBOY",10,[(55.70,56.55),(56.80,57.84)],None,57.90,"Aa rahi hai! Bhaag, bhaag!","వస్తోంది రా! పారిపో, పారిపో!","Vastondi raa! Paaripo, paaripo!","She's coming! Run, run!","ON, wide (3 boys)","porch -16, pan 0.1 (inside the scene 6 hook mix)"),
("13","7","MUMMY",68,[(60.52,61.32)],(60.35,61.80),61.90,"(exhales) Beta...?","నాన్నా...?","Naannaa...?","Son...?","ON, wide floor","-2 dB, hall -15"),
("14","8","MUMMY",68,[(67.89,68.45)],(67.70,68.52),68.60,"Suno!","పిల్లలూ!","Pillaloo!","Children!","ON, close","close, lane -15"),
("15","8","MUMMY",68,[(68.58,70.05)],(68.52,70.12),70.05,"Mera Beta nahi dikha?","మా అబ్బాయి కనిపించాడా?","Maa abbaayi kanipinchaadaa?","Have you seen my boy?","off: on the boys","-3.5 dB, LP 8 kHz, lane -12, pan -0.15"),
("16","8","MUMMY",68,[(70.20,71.73)],(70.12,72.08),72.05,"Tumhare saath hi padhta hai.","మీతోనే చదువుతాడు.","Meethone chaduvuthaadu.","He studies with you.","ON, close","close, lane -16"),
("17","8","LANEBOY",10,[(72.94,73.89)],(72.87,74.30),74.30,"(laughs) Pagal Dadi!","పిచ్చి బామ్మా!","Picchi baammaa!","Mad granny!","ON, wide","-1.5 > -4 dB, LP 12 > 8 kHz, lane -14, pan 0 > 0.15"),
("18","9","BETA",45,[(76.24,77.64),(78.10,78.53)],(76.0,78.70),78.70,"Mummy, office mein hoon. Kaisi ho?","అమ్మా, ఆఫీసులో ఉన్నా. ఎలా ఉన్నావ్?","Ammaa, aafeesulo unnaa. Elaa unnaav?","Amma, I'm at the office. How are you?","ON, medium","close, office -20"),
("19","9","MUMMY",68,[(78.81,79.52),(79.84,81.31)],(78.70,81.60),81.75,"Beta! School ki chhutti ho gayi?","నాన్నా! స్కూల్ అప్పుడే అయిపోయిందా?","Naannaa! School appude ayipoyindaa?","Son! Is school over already?","ON, close","close, hall -20"),
("20","9","MUMMY",68,[(81.90,83.02),(83.34,85.88)],(81.60,86.05),86.00,"Seedha ghar aana... aur ghanti aaram se bajana!","తిన్నగా ఇంటికి వచ్చెయ్... బెల్లు మాత్రం, మెల్లగా కొట్టు!","Thinnagaa intiki vaccheyi... bellu maathram, mellagaa kottu!","Come straight home... and the bell, ring it gently!","ON, close (83.57-84.57 the door)","PHONE 320-3300 Hz, pan 0.08, as posted"),
("21","9","BETA",45,[(87.04,87.74)],(86.9,88.0),88.0,"...Mummy?","అమ్మా?","Ammaa?","...Amma?","ON, close","close, office -22"),
("22","10","MUMMY",68,[(92.32,93.00),(93.08,94.88)],(92.1,95.2),95.30,"Aa gaya! Mera Beta aa gaya!","వచ్చేశాడు! మా అబ్బాయి వచ్చేశాడు!","Vaccheshaadu! Maa abbaayi vaccheshaadu!","He's come! My boy has come!","ON, full figure","close, hall -17"),
("23","10","BETA",45,[(97.60,98.48)],(97.53,98.75),98.63,"(laughs softly) Daantogi nahi?","నన్ను తిట్టవా?","Nannu tittavaa?","Won't you scold me?","ON, close","close, porch -22"),
("24","10","MUMMY",68,[(99.10,100.00),(100.44,101.14)],(98.95,101.5),102.0,"Ji... aap kaun?","చెప్పండి... ఎవరు మీరు?","Cheppandi... evaru meeru?","Yes... who are you?","ON, close","close, porch -22"),
("25","10","BETA",45,[(102.44,102.97),(103.62,104.36),(104.93,105.46),(106.01,106.90)],(102.2,107.2),107.25,"Mummy... pehchaana nahi? Sourabh... tumhara Beta.","అమ్మా... గుర్తుపట్టలేదా? Saurabh... నీ కొడుకుని.","Ammaa... gurthupattaledaa? Saurabh... nee kodukuni.","Amma... don't you know me? Sourabh... your son.","ON, close","close, porch -22"),
("26","10","MUMMY",68,[(108.47,109.64),(110.14,111.64)],(108.40,111.95),111.95,"(laughs softly) Mera Beta? Woh toh itna sa hai.","మా అబ్బాయా? వాడు ఇంతే ఉంటాడండీ.","Maa abbaayaa? Vaadu inthe untaadandee.","My boy? He's only this big.","ON, close then two-shot","-1 dB, porch -17"),
("27","10","MUMMY",68,[(112.20,114.65),(115.14,116.64)],(111.98,117.0),117.6,"Aur aap ghanti aise mat bajaya kijiye... mujhe laga woh aa gaya.","అయినా మీరు, బెల్లు అలా కొట్టకండీ... వాడే వచ్చేశాడనుకున్నా.","Ayinaa meeru, bellu alaa kottakandee... vaade vaccheshaadanukunnaa.","But please, don't ring the bell like that... I thought it was him, come home.","ON, close","close, porch -22"),
("28","10","MUMMY",68,[(122.14,123.34),(123.90,126.05)],(121.95,126.5),126.5,"Ghar jaiye, Beta. Aapki Maa raah dekh rahi hogi.","ఇంటికి వెళ్ళండి, బాబూ. మీ అమ్మ మీ కోసం ఎదురుచూస్తూ ఉంటుంది.","Intiki vellandi, baaboo. Mee amma mee kosam eduruchoosthoo untundi.","Go home, young man. Your mother must be waiting for you.","ON, close two-shot","close and dry, porch -22"),
]
K = "id scene speaker age phrases mute room_end hindi te roman gloss camera treatment".split()
D = [dict(zip(K, l)) for l in L]
for d in D:
    d["start"], d["end"] = d["phrases"][0][0], d["phrases"][-1][1]; d["slot_s"] = round(d["end"] - d["start"], 2)
KEEP = [("her breaths on the floor", 2.03, 5.08), ("Chhota's giggle", 10.62, 12.26), ("Beta 25's laugh", 20.22, 20.74),
        ("her soft laugh (call)", 45.68, 46.69), ("her floor breath (scene 6)", 54.86, 55.29), ("the boys laugh and giggle (scene stem)", 55.33, 55.66),
        ("her exhale", 59.76, 60.22), ("the lane boy's laugh", 72.14, 72.85), ("his soft laugh", 95.96, 97.48),
        ("her soft laugh (door)", 107.54, 108.32), ("his sobs", 118.83, 120.72), ("a 40 ms breath (his run, wordless)", 89.46, 89.51), ("his low sob, last picture", 129.29, 130.12)]
json.dump(dict(lines=D, keep=KEEP), open(ME / "lines.json", "w"), ensure_ascii=False, indent=1)
t = ["# Darwaza line slots, from the POSTED audio (r14p)", "", "Times in seconds. Room = free time after the Hindi before the next line, sound or cut. All from the r14n voice stem",
     "(r14p's audio is byte-identical to r14n's mix). `script-roman.txt` of the Hindi project is out of date.", "",
     "| id | sc | start | end | slot | room | who | Hindi (roman) | camera | treatment |", "|---|---|---|---|---|---|---|---|---|---|"]
for d in D:
    t.append(f"| {d['id']} | {d['scene']} | {d['start']:.2f} | {d['end']:.2f} | {d['slot_s']:.2f} | {d['room_end']-d['end']:.2f} | {d['speaker']} {d['age']} | {d['hindi']} | {d['camera']} | {d['treatment']} |")
t += ["", "Phrase starts and ends inside each line are in `lines.json` (`phrases`).", "", "## Wordless voice kept from the Hindi (not replaced)", ""]
t += [f"- {a:.2f} to {b:.2f}: {n}" for n, a, b in KEEP]
t += ["", "Line 12 (the lane boy, scene 6) is not in the voice stem: it was baked into the SCENE stem. `bed/build_bed.py` takes it out."]
open(ME / "slots.md", "w").write("\n".join(t) + "\n")
open(ME / "script-te.txt", "w").write("\n".join(f"{d['id']} [{d['speaker']} {d['age']}] {d['te']}" for d in D) + "\n")
r = ["# Darwaza Telugu script v1. Hindi / Telugu in roman / English / slot seconds", ""]
for d in D: r += [f"{d['id']}  scene {d['scene']}, {d['speaker']} {d['age']}, slot {d['slot_s']:.2f} s (room {d['room_end']-d['end']:.2f})", f"    Hindi:   {d['hindi']}", f"    Telugu:  {d['roman']}", f"    English: {d['gloss']}", ""]
open(ME / "script-te-roman.txt", "w").write("\n".join(r))
