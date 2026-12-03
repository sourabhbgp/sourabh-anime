#!/usr/bin/env python3
"""Telugu dub, job 1: one data table -> slots.md, script-te.txt, script-te-roman.txt, review.html.

Slots are the posted reel's times (out/final-instagram-c.mp4): hook lines at hook time, every other line at
13.90 + its time in video-v9b/voice/assembly-b.json. Speech start/end and inner pauses were measured on
video-v9b/voice/voice-full-b.wav (-40 dB, 10 ms frames, pauses >= 0.2 s) and match the posted audio (bed/proof.json:
per-line voice level in posted minus bed equals the voice stem's).
Estimate (est): Telugu syllables x the Hindi take's own seconds per syllable (speech minus pauses) + the Hindi pauses.
A rough guide for the writer, not a promise: the real take decides. Run: python3 build_review.py"""
import html, json, os, re

D = os.path.dirname(os.path.abspath(__file__)) + "/"
H = 13.90  # hook length in the posted reel

# id, speaker, mood, pace, start, end (posted s), pauses (s, inside the Hindi take), next_start, hindi roman,
# telugu roman, telugu script, english gloss, note
L = [
 ("H1", "MUMMY", "hopeful", "normal", 0.15, 0.65, [], 0.80, "Beta!",
  "Nanna!", "నాన్నా!", "Son!",
  "Hook: cut from the Telugu take of S5-09 (its first word). She calls toward his room, on camera (lip flap)."),
 ("H2", "MUMMY", "hopeful", "normal", 0.80, 2.74, [], 2.66, "Aaj kheer banaun ya gajar ka...",
  "Payasama, carrot...", "పాయసమా, క్యారెట్...", "Payasam, or carrot...",
  "Hook: cut from S5-09, faded out mid-word where his shout cuts in (overlap 0.08 s, as in Hindi)."),
 ("H3", "BETA", "angry", "fast", 2.66, 5.16, [], H, "Kya hai yaar Mummy! Subah se dimaag kha rahi ho!",
  "Abba, entamma! Podduti nunchi burra tintunnav!", "అబ్బా, ఏంటమ్మా! పొద్దుటి నుంచి బుర్ర తింటున్నావ్!",
  "Ugh, what is it, Amma! You've been eating my brain since morning!",
  "Hook: first two sentences of the S5-10 take, off screen (camera on her). 'Burra tinadam' = the same idiom as 'dimaag khana'."),
 ("01", "NARRATOR", "plain", "normal", H + 0.00, H + 5.33, [1.04], H + 6.83,
  "Aaj Sourabh ki Mummy ka birthday hai... aur Sourabh ko yaad hi nahi.",
  "Ivvala Sourabh valla Amma birthday... Sourabh ki gurte ledu.",
  "ఇవాళ సౌరభ్ వాళ్ళ అమ్మ బర్త్‌డే... సౌరభ్‌కి గుర్తే లేదు.",
  "Today is Sourabh's Amma's birthday... and Sourabh doesn't remember.", "Off screen (calendar, then him on the sofa)."),
 ("02", "MUMMY", "excited", "normal", H + 6.83, H + 9.63, [0.35], H + 10.23, "Beta! Dekho na... kaisi lag rahi hoon?",
  "Nanna! Choodu... ela unnanu?", "నాన్నా! చూడు... ఎలా ఉన్నాను?",
  "Son! Look... how do I look?", "On camera, the twirl (lip flap). Echo e1 is cut from this take: 'ela unnanu?'"),
 ("03", "BETA", "distracted", "fast", H + 10.23, H + 11.99, [], H + 14.59, "Haan haan... theek lag rahi ho.",
  "Haa haa... baagunnav le.", "హా హా... బాగున్నావ్ లే.", "Yeah yeah... you look fine.", "On camera, never looks up."),
 ("04", "MUMMY", "hopeful", "normal", H + 14.59, H + 16.67, [0.34], H + 19.17, "Beta, mujhe mandir tak le...",
  "Nanna, gudiki teesuke...", "నాన్నా, గుడికి తీసుకె...", "Son, take me to the temple...",
  "Stops mid-word, like the Hindi. 'Gudi' (temple) in her own talk; the place keeps its name in S2."),
 ("05", "MUMMY", "sweet", "normal", H + 19.17, H + 24.98, [0.53, 0.53, 0.20], H + 25.38,
  "Birla Mandir jaana hai. Raaste mein mithai ki dukaan batao, aur paidal kaise jaaun?",
  "Birla Mandir, please. A sweet shop on the way, and the walking route?",
  "Birla Mandir, please. A sweet shop on the way, and the walking route?",
  "(English, spoken to Ask Maps)",
  "SPOKEN TO ASK MAPS, IN SIMPLE ENGLISH (recommended): Ask Maps in India is announced in English and Hindi only, not Telugu (see Ask Maps check). Three phrases, as the three word-by-word caption cards. ALT-05 below if a real run proves Telugu."),
 ("06", "ASKMAPS", "warm", "normal", H + 25.38, H + 31.91, [0.44, 0.28], H + 33.41,
  "Paidal lagbhag ikkees minute lagenge. Aapke raaste mein Gole Market padega, jahan mithai ki dukaanein hain.",
  "About twenty-one minutes on foot. On your way is Lakdikapul, which has sweet shops.",
  "About twenty-one minutes on foot. On your way is Lakdikapul, which has sweet shops.",
  "(English, the assistant's answer)",
  "21 min stays (on screen). Gole Market (Delhi) becomes Lakdikapul (Hyderabad, near Birla Mandir, has a metro exit like the picture): the map label is code-drawn. To confirm in a real Maps run before the voice."),
 ("07", "MUMMY", "happy", "normal", H + 33.41, H + 38.71, [0.27, 0.42], H + 39.01,
  "Lo beta, mandir ka prasad. Tumhari pasand ki kaju katli bhi laayi hoon.",
  "Idigo, gudi prasadam. Nee kaju katli kuda techaanu.",
  "ఇదిగో, గుడి ప్రసాదం. నీ కాజు కట్లీ కూడా తెచ్చాను.",
  "Here, prasadam from the temple. I brought your kaju katli too.",
  "On camera with the box. Echo e2 is cut from this take: 'nee kaju katli...'."),
 ("08", "BETA", "distracted", "fast", H + 39.01, H + 40.88, [0.24], H + 54.28, "Mummy, baad mein! Rakh do wahin.",
  "Amma, tarvata! Pettey.", "అమ్మా, తర్వాత! పెట్టెయ్.", "Amma, later! Just put it down.",
  "'Tarvata!' must end by the cut where Hindi 'baad mein!' ends (posted 54.01); 'Pettey' is voice-over on the box insert."),
 ("09", "MUMMY", "hopeful", "normal", H + 54.28, H + 59.33, [0.42, 0.51], H + 59.38,
  "Beta! Aaj kheer banaun ya gajar ka halwa? Aaj toh...",
  "Nanna! Payasama, carrot halwana? Ivvala...",
  "నాన్నా! పాయసమా, క్యారెట్ హల్వానా? ఇవాళ...",
  "Son! Payasam, or carrot halwa? Today...",
  "Kheer becomes payasam (the bowl in S7 reads as payasam). He cuts her off 0.05 s after. Hook H1 and H2 are cut from this take."),
 ("10", "BETA", "angry", "fast", H + 59.38, H + 64.46, [0.31, 0.36, 0.33], H + 70.46,
  "Kya hai yaar Mummy! Subah se dimaag kha rahi ho! Jo banana hai bana lo, abhi game chal raha hai!",
  "Abba, entamma! Podduti nunchi burra tintunnav! Edo okati chey, game lo unna ippudu!",
  "అబ్బా, ఏంటమ్మా! పొద్దుటి నుంచి బుర్ర తింటున్నావ్! ఏదో ఒకటి చెయ్యి, గేమ్‌లో ఉన్నా ఇప్పుడు!",
  "Ugh, what is it, Amma! You've been eating my brain since morning! Make anything, I'm in a game right now!",
  "On camera at his PC. Careless raised voice, not a growl. Echo e3 and hook H3 come from this take."),
 ("11", "MUMMY", "tender", "slow", H + 70.46, H + 74.34, [0.51, 0.26], H + 89.34,
  "Khaana rakh diya hai, beta... jab time mile, kha lena.",
  "Annam pettaanu, kanna... time unnappudu, tinu.",
  "అన్నం పెట్టాను, కన్నా... టైమ్ ఉన్నప్పుడు, తిను.",
  "I've kept your food, dear... when you get time, eat.", "'Kanna' (dear one) instead of 'nanna' here: softer, and no word repeated in a row."),
 ("12", "NEHA", "friendly", "normal", H + 90.14, H + 93.45, [0.27, 0.39], H + 94.35,
  "Bhaiya! Mummy ko birthday wish kiya na? Kya gift diya?",
  "Annayya! Ammaki wish chesaava? Gift enti?",
  "అన్నయ్యా! అమ్మకి విష్ చేశావా? గిఫ్ట్ ఏంటి?",
  "Big brother! Did you wish Amma? What gift?", "Phone voice note (band-limited), off screen."),
 ("e1", "MUMMY", "echo", "", H + 94.65, H + 95.91, [], H + 96.44, "kaisi lag rahi hoon",
  "ela unnanu?", "ఎలా ఉన్నాను?", "how do I look?", "Grey flash. Cut from the Telugu 02 take (lowpass + echo, as in Hindi)."),
 ("e2", "MUMMY", "echo", "", H + 96.44, H + 98.27, [], H + 98.88, "kaju katli bhi laayi hoon",
  "nee kaju katli...", "నీ కాజు కట్లీ...", "your kaju katli...", "Grey flash. Cut from the Telugu 07 take, faded on 'katli' (the full phrase runs about 0.5 s over this slot)."),
 ("e3", "BETA", "echo", "", H + 99.17, H + 100.55, [], H + 101.70, "Subah se dimaag kha rahi ho",
  "Podduti nunchi burra tintunnav", "పొద్దుటి నుంచి బుర్ర తింటున్నావ్", "you've been eating my brain since morning",
  "Grey flash, louder. Cut from the Telugu 10 take."),
 ("14", "NARRATOR", "plain", "normal", H + 106.20, H + 114.06, [0.43, 0.58], H + 115.06,
  "Gyarah baj chuke hain... dukaanein bhi band ho gayi hain. Aur Mummy ka birthday khatam hone mein bas ek ghanta bacha hai.",
  "Eleven daatipoyindi... shops kuda moosesaaru. Amma birthday ayipovadaniki okka gante undi.",
  "ఎలెవెన్ దాటిపోయింది... షాపులు కూడా మూసేశారు. అమ్మ బర్త్‌డే అయిపోవడానికి ఒక్క గంటే ఉంది.",
  "It's past eleven... the shops have shut too. Only one hour is left of Amma's birthday.",
  "Clock shows 11:05: 'past eleven' stays true. Number spoken in English, as people say it."),
 ("15", "NARRATOR", "plain", "normal", H + 115.06, H + 125.86, [0.39, 0.53, 0.50, 0.26, 0.38], H + 126.87,
  "Aap Sourabh hote, toh kya karte? Comment mein batao. Ye video us bhai ya behen ko bhejo jo Mummy ka birthday bhool jaata hai, aur part 2 ke liye follow karo.",
  "Meeru Sourabh aithe, em chestaru? Comment lo cheppandi. Amma birthday marchipoye mee intlo vaallaki ee video pampandi, part two kosam follow avvandi.",
  "మీరు సౌరభ్ అయితే, ఏం చేస్తారు? కామెంట్‌లో చెప్పండి. అమ్మ బర్త్‌డే మర్చిపోయే మీ ఇంట్లో వాళ్ళకి ఈ వీడియో పంపండి, పార్ట్ 2 కోసం ఫాలో అవ్వండి.",
  "If you were Sourabh, what would you do? Tell us in the comments. Send this video to the one at home who forgets Amma's birthday, and follow for part 2.",
  "'Bhai ya behen' becomes 'mee intlo vaallaki' (whoever at home): shorter, and fits every viewer. Cards change with it. Next start = reel end (126.87 B time)."),
]
ALT = [  # only if a real Ask Maps run in Telugu works (unproven today)
 ("ALT-05", "MUMMY", "sweet", "normal", "Birla Mandir ki vellali. Daarilo sweet shop cheppu, nadichi ela vellali?",
  "బిర్లా మందిర్‌కి వెళ్ళాలి. దారిలో స్వీట్ షాప్ చెప్పు, నడిచి ఎలా వెళ్ళాలి?",
  "I have to go to Birla Mandir. Tell me a sweet shop on the way, how do I walk there?"),
 ("ALT-06", "ASKMAPS", "warm", "normal", "Nadichi vellite sumaru twenty-one minutes. Mee daarilo Lakdikapul vastundi, akkada sweet shops unnayi.",
  "నడిచి వెళ్తే సుమారు ట్వంటీ వన్ మినిట్స్. మీ దారిలో లక్డీకాపూల్ వస్తుంది, అక్కడ స్వీట్ షాపులు ఉన్నాయి.",
  "On foot, about twenty-one minutes. Lakdikapul comes on your way, there are sweet shops there."),
]

def syl(s):
    s = s.lower().replace("2", "two")
    return len(re.findall(r"[aeiou]+|(?<=[b-df-hj-np-tv-z])y\b", s))  # vowel groups; a final consonant+y (Mummy) is one more

rows = []
by = {x[0]: x for x in L}
for x in L:
    i, spk, mood, pace, s, e, pauses, nxt, hi, te, tes, en, note = x
    slot = round(e - s, 2); room = round(nxt - e, 2)
    p = x  # each line at its own Hindi take's speed (echoes and hook lines carry their own measured speech length)
    rate = ((p[5] - p[4]) - sum(p[6])) / syl(p[8])  # s per syllable of the parent Hindi take
    est = round(syl(te) * rate + sum(pauses), 2)
    usable = min(max(room - 0.3, 0), 0.5)  # at most 0.5 s into the free room, keeping 0.3 s before the next line
    fit = "fits" if est <= slot else ("tight: uses %.2f s of the free room" % (est - slot) if est <= slot + usable else "OVER")
    rows.append(dict(id=i, spk=spk, mood=mood, pace=pace, start=round(s, 2), end=round(e, 2), slot=slot, room=room,
                     hi=hi, te=te, tes=tes, en=en, note=note, est=est, fit=fit, hsyl=syl(hi), tsyl=syl(te)))
json.dump(rows, open(D + "lines.json", "w"), ensure_ascii=False, indent=1)

# ---- slots.md
md = ["# Line slots: posted reel 4 part 1 (final-instagram-c.mp4), Hindi vs Telugu draft", "",
      "Times in posted-reel seconds. slot = the Hindi line's speech length; room = silence before the next line.",
      "est = Telugu syllables x the Hindi take's own s/syllable + the Hindi pauses (a guide; the real take decides).", "",
      "| id | speaker | start | end | slot s | room after s | Hindi (roman) | Telugu (roman) | est s | fit |",
      "|---|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    md.append(f"| {r['id']} | {r['spk']} | {r['start']:.2f} | {r['end']:.2f} | {r['slot']:.2f} | {r['room']:.2f} | {r['hi']} | {r['te']} | {r['est']:.2f} | {r['fit']} |")
open(D + "slots.md", "w").write("\n".join(md) + "\n")

# ---- scripts (same shape as the Hindi script-hi.txt / script-roman.txt: [SPEAKER, mood, pace] line)
head = ["# PART 1 of 2, TELUGU DUB DRAFT (job 1, 2026-12-03). Same picture, music and room sound as the posted Hindi",
        "#   reel (final-instagram-c.mp4); only the voices change. Every line sized to the Hindi line's slot.",
        "# Format per line: [SPEAKER, mood, pace] telugu-in-roman | Telugu script | English gloss | slot s | est s",
        "# Cast: NARRATOR, MUMMY (Amma), BETA (the son, Sourabh; calls her Amma), ASKMAPS, NEHA (his sister, calls him Annayya).",
        "# Ask Maps lines (05, 06) are in simple English: Telugu is not announced for Ask Maps in India (REPORT-JOB1.md)."]
scene = {"H1": "HOOK (her call, his shout, the spoon)", "01": "S1 Morning, the hall", "05": "S2 Ask Maps",
         "07": "S3 Home, the sweets", "09": "S5 Evening, the scold (S4 before it is silent)",
         "12": "S7 His room, the voice note (S6 before it is silent)", "14": "S8 Cliffhanger and the ask"}
for fname, col in (("script-te.txt", "tes"), ("script-te-roman.txt", "te")):
    out = head[:]
    for r in rows:
        if r["id"] in scene: out += ["", f"# ===== {scene[r['id']]} ====="]
        tag = f"[{r['spk']}, {r['mood']}, {r['pace']}]" if r["pace"] else f"[{r['spk']}, {r['mood']}]"
        if fname == "script-te.txt":
            out.append(f"{tag} {r['te']} | {r['tes']} | {r['en']} | slot {r['slot']:.2f} | est {r['est']:.2f}")
        else:
            out.append(f"{tag} {r['te']} ({r['en']}) | slot {r['slot']:.2f} | est {r['est']:.2f}")
        out.append(f"#   {r['id']}: {r['note']}")
    out += ["", "# ===== ALTERNATIVE for S2, only if a real Ask Maps run in Telugu works (unproven today) ====="]
    for a in ALT:
        out.append(f"[{a[1]}, {a[2]}, {a[3]}] {a[4]}" + (f" | {a[5]} | {a[6]}" if fname == "script-te.txt" else f" ({a[6]})"))
    open(D + fname, "w").write("\n".join(out) + "\n")

# ---- on-screen text (time = posted reel seconds; scene starts: S1 13.90, S2 33.07, S3 47.31, S4 56.18, S5 68.18,
#      S6 89.24, S7 103.24, S8 120.10)
OS = [
 ("~14 to 19", "S1 calendar, red ink under the heart", "Mummy", "Amma", "code (s1.html #s1-mummy)"),
 ("~34 to 45", "S2 sticker", "Maps kholo > Ask Maps > bolke poocho", "Maps open cheyyandi > Ask Maps > maatlaadi adagandi", "code (b-s2.html)"),
 ("~33 to 45", "S2 Ask Maps cards, her words (word by word)", "Birla Mandir jaana hai. / Raaste mein mithai ki dukaan batao, / ...aur paidal kaise jaaun?",
  "Birla Mandir, please. / A sweet shop on the way, / ...and the walking route?", "code (b-s2.html), word timings follow the new take"),
 ("~39 to 46", "S2 Ask Maps cards, its answer (word by word)", "Paidal lagbhag 21 minute lagenge. / Aapke raaste mein Gole Market padega, / jahan mithai ki dukaanein hain.",
  "About 21 minutes on foot. / On your way is Lakdikapul, / which has sweet shops.", "code (b-s2.html)"),
 ("~42 to 46", "S2 map labels", "Gole Market; Mithai ki dukaanein; Birla Mandir", "Lakdikapul; Sweet shops; Birla Mandir", "code (b-s2.html)"),
 ("~44 to 47", "S2 route card", "21 min paidal", "21 min walk", "code (b-s2.html); 21 stays true"),
 ("~56 to 62", "S4 lock-screen wishes", "Neha: Happy birthday Mummy! / Mausi: Janamdin mubarak ho didi / Padosan: Happy birthday bhabhi ji",
  "Neha: Happy birthday Amma! / Pinni: Happy birthday akka! / Pakkinti aunty: Happy birthday vadina garu", "code (s4.html)"),
 ("~59 to 66", "S5 game HUD", "SQUAD: 1 LEFT, 24 | 120", "unchanged (English game UI)", "code (b-s5.html)"),
 ("~80 to 95", "S6 lock screen photo, the crayon card", "Happy Birthday Mummy (child's crayon)", "keep (urban Telugu kids say Mummy too); changing it means a redraw", "BAKED in art (s6-photo.png)"),
 ("~103 to 107", "S7 phone", "Neha / voice note", "unchanged", "code (b-s7.html)"),
 ("~103 to 115", "S7 game HUD", "1 LEFT, KILLS 7, ELIMINATED", "unchanged", "code (b-s7.html)"),
 ("~128 to 140", "S8 CTA cards", "Aap Sourabh hote toh kya karte? / Comment karo / Us bhai ya behen ko bhejo / Part 2 jald aa raha hai / Follow",
  "Meeru Sourabh aithe em chestaru? / Comment cheyyandi / Intlo vaallaki pampandi / Part 2 tvaralo / Follow", "code (s8.html)"),
 ("0 to 13.9", "Hook", "no text (the rewind mark is two triangles)", "nothing to change", "code (hook-c.html)"),
]
json.dump(OS, open(D + "onscreen.json", "w"), ensure_ascii=False, indent=1)

# ---- review.html
proof = json.load(open(D + "bed/proof.json"))
e = html.escape
tr = "".join(
    f"<tr class='{ 'over' if r['fit']=='OVER' else ('tight' if r['fit'].startswith('tight') else '') }'><td>{r['id']}</td><td>{r['spk']}<br><small>{r['mood']} {r['pace']}</small></td>"
    f"<td>{r['start']:.2f}</td><td>{e(r['hi'])}</td><td><b>{e(r['te'])}</b></td><td class='te'>{e(r['tes'])}</td><td>{e(r['en'])}</td>"
    f"<td>{r['slot']:.2f}<br><small>{('+%.2f free' % r['room']) if r['room'] >= 0 else ('overlaps %.2f' % -r['room'])}</small></td><td>{r['est']:.2f}<br><small>{e(r['fit'])}</small></td><td><small>{e(r['note'])}</small></td></tr>"
    for r in rows)
alt = "".join(f"<tr><td>{a[0]}</td><td>{a[1]}</td><td><b>{e(a[4])}</b></td><td class='te'>{e(a[5])}</td><td>{e(a[6])}</td></tr>" for a in ALT)
ost = "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td><td><b>{e(d)}</b></td><td>{e(f)}</td></tr>" for a, b, c, d, f in OS)
pl = "".join(f"<tr><td>{x['line']}</td><td>{x['t']}</td><td>{x['posted_dB']}</td><td>{x['bed_dB']}</td><td>{x['voice_in_posted_dB']}</td><td>{x['rebuild_residual_dB']}</td></tr>" for x in proof["per_line"])
# ---- job 2: the recorded Telugu dub (audio/dub-te-v1.json from build_dub.py, check from check_dub.py)
DUB = json.load(open(D + "audio/dub-te-v1.json")) if os.path.exists(D + "audio/dub-te-v1.json") else None
job2 = ""
if DUB:
    by = {b["id"]: b for b in DUB["beats"] + DUB["echoes"]}
    hk = {"H1": "beta", "H2": "aaj", "H3": "shout"}
    hp = {h["piece"]: h for h in DUB["hook"]}
    HEARD = {h["id"]: h["heard"] for h in json.load(open(D + "audio/check-v1.json"))["heard"]} if os.path.exists(D + "audio/check-v1.json") else {}
    lt = ""
    for r in rows:
        if r["id"] in hk:
            h = hp[hk[r["id"]]]; src = f"voice/mp3/hook-{hk[r['id']]}.mp3"
            timing = f"{h['at']:.2f} to {h['ends']:.2f}"; size = f"{h['dur']:.2f}"; heard = HEARD.get("hook-" + hk[r["id"]], "")
        else:
            b = by[r["id"]]; src = f"voice/mp3/{r['id']}.mp3"
            timing = f"{b['posted_start']:.2f} to {b['posted_end']:.2f}"; heard = HEARD.get(r["id"], "")
            size = f"{b['dur']:.2f} / {b['slot']:.2f}"
        lt += (f"<tr><td>{r['id']}</td><td>{r['spk']}</td><td><audio controls preload='none' src='{src}'></audio></td>"
               f"<td>{e(r['hi'])}</td><td><b>{e(r['te'])}</b></td><td>{e(r['en'])}</td><td>{timing}</td><td>{size}</td>"
               f"<td class='te'><small>{e(heard)}</small></td></tr>")
    mx = DUB["mix"]
    job2 = f"""<h2>Job 2: the complete Telugu dub audio (v1)</h2>
<div class="v">The whole reel, 0:00 to 2:20, Telugu voices on the posted music and room sound. Length {mx['dur']} s (posted {mx['bed_dur']} s).
Loudness {mx['I_LUFS']} LUFS, true peak {mx['TP_dBTP']} dBTP (posted {mx['posted']['I_LUFS']} LUFS, {mx['posted']['TP_dBTP']} dBTP).</div>
<p><audio controls preload="auto" src="audio/dub-te-v1.mp3" style="max-width:100%"></audio></p>
<p><small>Per line below: the dry voice (no music). H1 to H3 are the hook (cut from the S5 take), e1 to e3 the grey-flash echoes.
Times are posted-reel seconds; size = Telugu length / Hindi slot. "Heard" = what Whisper heard (its spelling, a sanity check only).</small></p>
<table><tr><th>id</th><th>speaker</th><th>listen</th><th>Hindi (roman)</th><th>Telugu (roman)</th><th>English</th><th>plays at</th><th>size s</th><th>heard</th></tr>{lt}</table>
<h2 style="margin-top:48px">Job 1 (text, bed and slots), kept for reference</h2>"""
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Telugu dub: Mummy ka Birthday part 1</title>
<style>
body{{font:15px/1.45 -apple-system,system-ui,sans-serif;margin:24px auto;max-width:1500px;padding:0 20px;color:#1d1d1f;background:#fafaf7}}
h1{{font-size:24px}} h2{{margin-top:36px;border-bottom:2px solid #ddd;padding-bottom:4px}}
table{{border-collapse:collapse;width:100%;background:#fff}} td,th{{border:1px solid #e2e2e2;padding:6px 8px;vertical-align:top;text-align:left}}
th{{background:#f0efe9;position:sticky;top:0}} .te{{font-family:"Noto Sans Telugu","Telugu Sangam MN","Kohinoor Telugu",sans-serif;font-size:17px}}
tr.tight td{{background:#fff8e0}} tr.over td{{background:#ffe5e0}} small{{color:#666}}
.v{{padding:12px 16px;border-radius:8px;background:#e9f6ec;border:1px solid #9bd3a8}} .w{{background:#fff4e0;border-color:#f0c070}}
audio{{width:100%;max-width:700px}}
</style></head><body>
<h1>Telugu dub of "Mummy ka Birthday" part 1</h1>
<p>Same picture, music and room sound as the posted reel; only the voices change.</p>
{job2}

<h2>1. Voice-free bed: YES</h2>
<div class="v">The whole 2:20 has a clean voice-free bed (music + foley + room + hook sounds). Every Hindi voice in the posted audio,
including the hook's voices, the three grey-flash echoes, Neha's voice note and the Ask Maps reply, sits only in the voice stem.
Proof: re-running the build gives the original files bit for bit (hook {proof['hook_rebuilt_vs_hook.wav']['residual_dB']} dB residual,
version B mix {proof['b_rebuilt_vs_mix-full.wav']['residual_dB']} dB), and the rebuilt reel matches the posted MP4's AAC audio to
{proof['posted_c_vs_hook+B_rebuilt']['residual_dB']} dB (signal {proof['posted_c_vs_hook+B_rebuilt']['signal_dB']} dB: only codec noise left).
Bed loudness {proof['loudness_bed-full']['I_LUFS']} LUFS (posted {proof['loudness_posted']['I_LUFS']}).</div>
<p>Listen to the bed alone (no voice): <br><audio controls preload="none" src="bed/bed-full.mp3"></audio></p>
<details><summary>Per-line check (dB RMS in each Hindi line's window)</summary>
<table><tr><th>line</th><th>posted t</th><th>posted</th><th>bed</th><th>posted minus bed</th><th>posted minus rebuild</th></tr>{pl}</table></details>

<h2>2. Line table</h2>
<p>Yellow = runs a little into the free room after it; red = over. Slot = the Hindi line's speech length. Estimate = Telugu syllables
at the Hindi take's own speed plus its pauses (a guide only).</p>
<table><tr><th>id</th><th>speaker</th><th>start s</th><th>Hindi (roman)</th><th>Telugu (roman)</th><th>Telugu</th><th>English</th><th>slot</th><th>estimate</th><th>note</th></tr>{tr}</table>
<p><b>Alternative S2, only if a real Ask Maps run in Telugu works:</b></p>
<table><tr><th>id</th><th>speaker</th><th>Telugu (roman)</th><th>Telugu</th><th>English</th></tr>{alt}</table>

<h2>3. On-screen text</h2>
<table><tr><th>posted time s</th><th>where</th><th>now (Hindi/Hinglish)</th><th>Telugu dub (Latin Tenglish)</th><th>how it is made</th></tr>{ost}</table>

<h2>4. Ask Maps in Telugu: NOT PROVEN</h2>
<div class="v w">Google's own India posts name only English (launch, 12 Mar 2026) and Hindi (6 Aug 2026) for Ask Maps. No source names Telugu.
Gemini in Maps (Nov 2025) is said to support nine Indian languages, but no page found lists them. So a Telugu question to Ask Maps cannot
be shown as real today. Draft: she asks Ask Maps in simple English (real, supported); her own lines stay Telugu.
Sources: <a href="https://blog.google/intl/en-in/products/explore-communicate/ask-anything-about-any-place-on-maps-with-gemini/">Google India, 12 Mar 2026</a>,
<a href="https://blog.google/intl/en-in/products/ask-maps-gets-more-helpful-in-india/">Google India, 6 Aug 2026</a>,
<a href="https://blog.google/intl/en-in/products/explore-communicate/google-maps-in-india-supercharged-with-gemini/">Google India, 6 Nov 2025</a>,
<a href="https://cxotoday.com/news-analysis/google-maps-taps-into-gemini-for-more-accurate-real-time-alerts-smarter-voice-navigation-in-indian-languages/">CXOToday, 7 Nov 2025</a>.</div>
</body></html>"""
open(D + "review.html", "w").write(page)
for r in rows: print(r["id"], r["slot"], r["est"], r["fit"])
