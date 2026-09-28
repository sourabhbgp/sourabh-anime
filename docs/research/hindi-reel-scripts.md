# Hindi reel scripts: how relatable Hindi shorts are written

Researched 2026-09-28 for the Hindi "आज खाने में क्या बनाऊँ?" fridge reel. Sampled surface:
YouTube Shorts (Instagram was not attempted: no login). Transcripts are YouTube's own Hindi
captions (`hi-orig`) where they existed, else mlx-whisper `hi` (large-v3-turbo). Whisper
hallucinated badly on clips with loud music, so captions are the source of truth for quotes.
Audio and subtitle files stayed in the session scratchpad, not the repo.

## Sources

| Creator | Short | Views | Why relevant |
|---|---|---|---|
| Ashish Chanchlani | [7YbvfI4tijM](https://www.youtube.com/shorts/7YbvfI4tijM) "your hunger depends on what food mom makes", 27 s | 9.0M | Same-dish grievance (दाल चावल) with a one-line reversal |
| Ashish Chanchlani | [NePREIAqsyE](https://www.youtube.com/shorts/NePREIAqsyE) "Whenever i try dieting", 81 s | 14.9M | Resolution, list of three, collapse (Whisper only, partial) |
| Rudra Ranwa | [SF798QOlHYM](https://www.youtube.com/shorts/SF798QOlHYM) "Khane me Aaj Kya banau", 16 s | 279K | Our exact problem as a 16 s joke |
| Ekta (@ItsEkta-thisside) | [ZDuJUVmvVlE](https://www.youtube.com/shorts/ZDuJUVmvVlE) "Aaj toh mummy tension free ho gye", 100 s | 38.7M | Mom's "what to make" worry narrated as a story, solved by the narrator |
| Aditi's Kitchen | [-BTSNMsYxe4](https://www.youtube.com/shorts/-BTSNMsYxe4) "Mummy khane mai kya banaya hai", 20 s | 10K | Coming-home moment, family dialogue retold in past tense |
| Techno Ruhez | [TPDZSnyBbjs](https://www.youtube.com/shorts/TPDZSnyBbjs) "ChatGPT HACK", 69 s | 136K | Hindi tech explainer register for a ChatGPT feature |
| Abhi and Niyu | [PpcUtXcvjsE](https://www.youtube.com/shorts/PpcUtXcvjsE) "Indian AI will make you FIT", 57 s | 242K | Pain-first AI explainer, Hindi/English mix, clean CTA |
| Viral Khan Sir (clip) | [VK5mm8JUUJQ](https://www.youtube.com/shorts/VK5mm8JUUJQ) ChatGPT explained, 136 s | 1.1M | Classroom Hindi explaining a chatbot through an everyday example |

Checked and dropped: Ishan Sharma's shorts (rkbacGroezI, Wyua2N1icmk) are almost all English.
Searches for "mummy vs ChatGPT" style Hindi shorts found only videos with 34 to 328 views: the
Hindi mom-plus-AI story niche is close to empty, which supports the campaign angle.

## Excerpts (verbatim; YouTube captions except Ranwa and Ruhez's closing line, which are Whisper)

**Ashish Chanchlani, 7YbvfI4tijM** (grievance, then reversal in one line):
> आशु खाना तैयार है बेटा।
> नहीं मम्मी मुझे भूख नहीं है। वही सड़े हुए दाल चावल बनाए होंगे।
> अरे पर मैंने तेरे लिए बटर चिकन बनाई थी।
> आया मम्मी।

**Rudra Ranwa, SF798QOlHYM** (a list of "नहीं है", then the twist):
> आज क्या बनाऊं? आलू है? नहीं है। भिंडी है? नहीं है। राजमा है? नहीं है। छोले है? नहीं है।
> ताला है? हाँ है। तो किचन में ताला लगवा दो।

**Ekta, ZDuJUVmvVlE** (story opener in the middle of a recipe):
> अब आज हुआ ऐसा था ना कि मम्मी सुबह-सुबह परेशान हो गई कि हम तीन लोगों के लिए वो ऐसा क्या
> नाश्ता बना के तैयार करें जिसमें कम टाइम भी लगे और जल्दी भी बन जाए।
> ...
> अब आप मुझे कमेंट्स में जरूर बताना कि आप यह मसाला पूरी अचार के साथ खाते हैं या फिर आलू की तीखी सब्जी के साथ।

**Aditi's Kitchen, -BTSNMsYxe4** (coming home, told like gossip):
> कल मेरा छोटा भाई स्कूल से आया और मम्मा से पूछने लगा, मम्मी खाने में क्या बनाया है?
> तो मम्मी ने कहा शिमला मिर्च की सब्जी बनाई है ... मतलब कि अब तो उसके रोज के नखरे हो गए हैं।
> और फिर 10 मिनट बाद मेरे पास आया, उसने भोली सी शक्ल बना ली और मुझे कहता, भैया कुछ आप ही बना दो।

**Techno Ruhez, TPDZSnyBbjs** (Hindi tech explainer):
> भाई हैकर हैकर, चैट जीपीटी ने कमाल कर दिया। ... कोई प्रॉम्प्ट का झगड़ा नहीं, कोई लफड़ा नहीं।
> क्या है अभी बताता हूं। बस आपको कुछ नहीं करना है। चैट GPT ओपन करना है।
> ... आप मज़े थोड़ा कम लीजिए, दूसरों को शेयर करके उनके भी मज़े कराइए, मज़ा आ जाएगा।

(Ranwa: punctuation added, and Whisper's "बिंदी" read as भिंडी. Khan Sir's
captions spell ChatGPT as "चाट गुप्त", a caption error, so it is not quoted.)

## What the transcripts show

- **Hook in the first line, no intro.** Every clip opens mid-situation: a mom calling "खाना
  तैयार है", a question "आज क्या बनाऊं?", a past-tense "कल मेरा छोटा भाई स्कूल से आया", or an
  exclamation "भाई हैकर हैकर". Abhi and Niyu open with the benefit plus the pain: "Fit और Healthy
  बनना है, तो भारत का AI आपकी मदद करेगा". Nobody says hello or names the topic abstractly.
- **Characters by role, not name.** मम्मी, मम्मा, छोटा भाई, भैया, बेटा. The name used (आशु) is the
  creator's own. Fits our "no real names" rule.
- **The coming-home beat exists, for school, not office.** Aditi has arrive, ask, react
  (भाई स्कूल से आया, "खाने में क्या बनाया है?"); Chanchlani has announce, react ("खाना तैयार है"). None of
  the sources has an office-return version; ours would borrow this exact shape.
- **Register split.** Characters talk तू/तेरे among family ("मैंने तेरे लिए", "ना खा"). The
  narrator speaks आप to the viewer but with casual imperatives mixed in: Ruhez says "आप खुद देखो"
  and "ये देखो भाई" next to "कर सकते हैं"; Abhi and Niyu stay fully आप ("try कीजिए", "बनिये").
- **English load depends on the half.** Family comedy: almost zero English (टाइम, स्पाइसेस,
  कमेंट्स). Tech half: English nouns, Hindi verbs ("upload कीजिए", "tap करके", "photo upload
  कीजिए", "prompt का झगड़ा"). Abhi and Niyu even drop one full English sentence ("And the best
  part is, all of this is free") as the payoff line.
- **Sentence length.** Comedy lines run 3 to 8 words ("आया मम्मी।", "नहीं है।"). Narrated
  stories run long but are chained with अब / तो / फिर / और, so they sound like one breath of
  speech, not written paragraphs. Explainers chop into short commands: "चैट GPT ओपन करना है।"
- **Spoken markers.** ना as a softener ("हुआ ऐसा था ना कि", "तेल गरम हुआ ना"), मतलब कि,
  अरे, भाई, यार ("वेट बहुत बढ़ गया है यार", Chanchlani), ये देखो, बस, "क्या है अभी बताता
  हूं" (the tease before the how-to), तो for turns.
- **Pain before tool.** Abhi and Niyu name a habit first ("Symptoms Google करने की बिमारी"),
  then the tool. Ekta spends her story on mom's worry (कम टाइम, जल्दी बन जाए) before the dish.
- **Payoff is small and concrete.** "सिर्फ 15 मिनट लगे थे और ज्यादा सोचना भी नहीं पड़ा" (Ekta).
  "सिंगल टैप में सारा काम हो रहा है" (Ruhez). One number, one relief.
- **CTA forms.** A binary comment question (अचार या आलू की सब्जी? Ekta, 38.7M views), a plain
  "try कीजिए" (Abhi and Niyu), or share framed as generosity ("दूसरों को शेयर करके उनके भी मज़े
  कराइए", Ruhez).

## Humour patterns (for the setup)

1. **List, then twist.** Ranwa: four "है? नहीं है।" then "ताला है? हाँ है।" Chanchlani dieting:
   "हरे salad, हरी चाय, हरी जूस" then he breaks. Rule: two or three straight beats, the third
   (or fourth) flips. For us: "दाल? कल बनी थी। राजमा? परसों। आलू? रोज़।"
2. **Grievance, then reversal.** Chanchlani refuses "वही सड़े हुए दाल चावल", mom says butter
   chicken, he is at the table in two words ("आया मम्मी"). The joke is the speed of the flip,
   so the reversal line is the shortest line in the clip.
3. **Exaggerated solution to a small problem.** "तो किचन में ताला लगवा दो।" The bigger and more
   deadpan the fix, the better. Our cousin: "बस, आज से घर में खाना बंद।"
4. **Mom's deadpan one-liner.** "अगर नहीं खानी तो ना खा" (Aditi). Mom is not a victim; she wins
   the exchange with a flat line. Viewers' moms talk exactly like this.
5. **Kid-like face turn.** "भोली सी शक्ल बना ली ... भैया कुछ आप ही बना दो" (Aditi). The
   complainer comes back needing help, which hands the narrator the solving role. That is where
   ChatGPT enters in our reel.
6. **Everyday words, not jokes.** None of these use wordplay. The laugh is recognition: दाल
   चावल again, नखरे, the fridge full but "कुछ है ही नहीं". Keep jokes in the family's own words.
7. **Overstatement for the tech moment.** "भाई हैकर हैकर", "कमाल कर दिया", "मज़ा आ जाएगा".
   One burst of hype at the reveal, not throughout.

## Checklist for our script

- [ ] Line one is a character's line or a question in the moment ("आज खाने में क्या बनाऊँ?"),
      under 2 s, no greeting, no "आज मैं आपको बताऊंगा".
- [ ] Roles, not names: मम्मी, मैं, भाई/भैया. Past-tense retelling ("कल ऑफिस से आया तो...")
      is the proven frame for a faceless voice-over.
- [ ] Family dialogue in तू/तुम; narrator to viewer in आप with casual imperatives (देखो, बस).
- [ ] Setup uses one humour pattern above (list-then-twist fits best: दाल, राजमा, आलू, फिर वही).
- [ ] Setup lines 3 to 8 words. Chain story lines with अब / तो / फिर, never full stops every clause.
- [ ] Two or three spoken markers per 30 s: ना, अरे, यार, मतलब, बस. Not every line.
- [ ] Family half: near zero English. Tech half: English nouns only (फ्रिज, फोटो, ChatGPT,
      upload), Hindi verbs ("फोटो खींचो", "पूछ लिया").
- [ ] "क्या किया, अभी बताता हूं" style tease before the how-to, so the viewer waits.
- [ ] One short hype line at the reveal ("और भाई, कमाल हो गया"), then calm steps.
- [ ] Payoff is one concrete relief: the dish name, a time ("15 मिनट"), "सोचना भी नहीं पड़ा".
- [ ] End on a binary comment question tied to food ("आपके घर में रोज़ क्या बनता है, दाल या
      आलू?") or a share line ("मम्मी को भेजो").
- [ ] Read it aloud: if a line sounds like a translation (किया गया है, कृपया, आपको बताना चाहूंगा),
      rewrite it the way मम्मी would say it.
