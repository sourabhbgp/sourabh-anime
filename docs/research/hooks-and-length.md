# Hooks, script length and endings for the Hindi fridge reel

Researched 2026-09-28. Adds to `reel-craft.md` (Mosseri quotes, skip rate, generic hook patterns,
safe zones) and `hindi-reel-scripts.md` (Ranwa, Aditi, Ekta ZDuJUVmvVlE, Ruhez TPDZSnyBbjs, Abhi
and Niyu PpcUtXcvjsE excerpts). Nothing from those two files is repeated here.

**Method.** Instagram needs a login, so the sample is YouTube Shorts. Titles, durations and view
counts come from `yt-dlp` metadata (pulled 2026-09-28, exact). Quotes and timings come from
YouTube's own Hindi auto captions (`hi-orig`, word-level timestamps). Source labels: **[measured]**
= computed by us from caption timings, **[primary]** = platform or peer-reviewed, **[blog]** =
third-party, no dataset. Caveat: most clips are from one creator (Ekta), and tone is read from the
wording and pace, not from careful listening.

## 1. How high-view Hindi shorts open on a grievance

| Creator, short | Views | First line (verbatim, captions) | Words in first 2 s |
|---|---|---|---|
| Ekta, [5ro7lw1rcCA](https://www.youtube.com/shorts/5ro7lw1rcCA) "Ek Aloo se kese banau Fries?" 78 s | 18.9M | आलू एक और खाने वाले तीन। | 6 |
| Ekta, [xLPrUdwxmc0](https://www.youtube.com/shorts/xLPrUdwxmc0) "Galti Mummy ki or Naam mera" 91 s | 9.3M | गलती मम्मी ने की होती है लेकिन नाम मेरा लगता है। | 9 |
| Ashish Chanchlani, [7YbvfI4tijM](https://www.youtube.com/shorts/7YbvfI4tijM) 27 s | 9.0M | (silent visual first, voice after 3 s) ... वही सड़े हुए दाल चावल बनाए होंगे। | 0 |
| Ekta, [kuA0AQgo24c](https://www.youtube.com/shorts/kuA0AQgo24c) "Koi nhi sunta meri" 114 s | 6.6M | मेरे इतना मना करने के बाद भी कोई नहीं माना | 8 |
| Ekta, [Eax_41f_9jw](https://www.youtube.com/shorts/Eax_41f_9jw) "5 min me problem Solve" 69 s | 5.7M | अच्छा मुझे अगर कोई बोलता है ना कि 5 मिनट में जल्दी से कुछ बनाके लाओ। | 10 |
| Techno Ruhez, [tWV_GObiEvs](https://www.youtube.com/shorts/tWV_GObiEvs) "Abe Yaar Chuna Lag Gaya" 78 s | 3.3M | तो भाई ऐसा चूना लगा है। ऐसा चूना लगा है कि मैं आपसे क्या बताऊं। (captions: "चू चुना", a stutter, cleaned) | 7 |
| Techno Ruhez, [yL-jIgYLJA0](https://www.youtube.com/shorts/yL-jIgYLJA0) "Aadhar Ka Sabse Bada UPDATE" 77 s | 2.7M | भाई क्या अपडेट आ गया है आधार ऐप में। | 5 |
| Ekta, [BvQ_O__Y-N0](https://www.youtube.com/shorts/BvQ_O__Y-N0) "Aaj phir 2 Min wala scam" 73 s | 2.6M | इस काम में आज मुझे दो मिनट तो नहीं लगने वाले थे, लेकिन फिर भी आज मैंने इसको बना दिया। | 10 |
| Ekta, [rutA22uIbz8](https://www.youtube.com/shorts/rutA22uIbz8) "Yeh mene phele kyu nhi kiya" 93 s | 2.3M | कल रात को जब मम्मी फोन पे बात कर रहे थे ना ... | 10 |
| Abhi and Niyu, [qW5YX9St6Jk](https://www.youtube.com/shorts/qW5YX9St6Jk) "99% Indians Don't Know This" 102 s | 1.9M | व्हाट द... यह कंपनी इंडियन है। मुझे भी पता नहीं था। | 5 |
| Ekta, [ZdMyCE0Jf60](https://www.youtube.com/shorts/ZdMyCE0Jf60) "Kuch nhi mila phir bi yeh ban gya" 85 s | 459K | आज शाम को मैंने किचन का एक-एक कोना देख लिया, लेकिन मुझे खाने के लिए कुछ भी नहीं दिखा। | 8 |

The last row is our exact problem (kitchen searched, "nothing to eat") as a first line.

**What this shows**

- **Grievance plus "लेकिन" twist is the house style of the biggest Hindi kitchen shorts.** Not a
  shout: a wry, fast complaint in first person ("गलती मम्मी ने की ... लेकिन नाम मेरा"), then
  straight into the story. The frustration is comic and slightly self-mocking, never whiny.
- **Loud exasperation ("भाई ऐसा चूना लगा है", repeated twice) is the tech-YouTuber register**
  (Ruhez, 2.7M to 3.3M). Repetition of the pain phrase is the energy device, not volume alone.
- **Voice starts at 0.0 to 0.16 s** in every Ekta and Ruhez clip [measured]. No music-only intro.
  Chanchlani is the exception because his opening is an acted visual scene, not narration.
- **Titles carry the pain pattern even when the first line does not**: "Aaj phir 2 Min wala scam",
  "Koi nhi sunta meri", "Bhar gye phir bi kuch nhi khaya" (1.9M), "Sun liya ab se No alooo" (4.9M).
  The "phir" / "koi nahi" grievance works as on-screen text and cover text.
- **Title-level "roz" pattern in long-form cooking**: "मैं रोज़ नाश्ते में क्या बनाऊं, बहुत झंझट लगता
  है??" (Bristi Home Kitchen, [3O96DMybooo](https://www.youtube.com/watch?v=3O96DMybooo), 564 s,
  872K). Evidence that the phrase "रोज़ ... क्या बनाऊं ... झंझट" is how viewers name the problem.
- **Hindi AI plus kitchen is still empty.** Searches for Hindi ChatGPT/AI food shorts found nothing
  over 250K in under 90 s. No pain-hook AI explainer example to copy; Ruhez is the nearest.
- Not verified, not used: Instagram and Facebook reels titled "Khane me kya banau" (no view counts
  or transcripts reachable without login) and a search snippet crediting the meme to a "Sajid
  Shahid".

## 2. Hook mechanics: what has evidence

- **[primary]** Mosseri (Oct 2024): first three seconds are "super important", "experiment with
  different types of hooks". He named no winning hook type and gave no thresholds.
  ([Silma, collecting the quotes](https://silma.app/blog/instagram-hook-advice-is-made-up))
- **[primary, indirect]** Berger and Milkman, *Journal of Marketing Research* 2012: content that
  evokes **high-arousal** emotion (awe, **anger, anxiety**) is shared more; **low-arousal** emotion
  (sadness) is shared less; practical usefulness also raises sharing.
  ([SAGE](https://journals.sagepub.com/doi/10.1509/jmr.10.0353), [PDF](http://jonahberger.com/wp-content/uploads/2013/02/ViralityB.pdf)).
  Data are New York Times articles, not reels. Reading for us: exasperated and energetic is fine,
  tired and sad is not. Our reel also has practical utility, the other proven share driver.
- **[measured] Words in the first 2 s**: 5 to 10 in narrated shorts, median about 8, at 4 to 5
  Hindi words a second. At Aman's current pace (section 3) that becomes **5 to 6 words**.
- **[blog] Pattern interrupt, open loop, question hook**: widely taught, no public dataset.
  OpusClip's own "60% hold = 5 to 10x reach" is admitted to be its unsourced analysis
  ([OpusClip](https://www.opus.pro/blog/instagram-reels-hook-formulas)).
- **Do not cite**: "1.7 seconds to hook" (a 2016 Facebook ads study, misapplied), "8 second
  attention span", "hooks are 80% of performance", "1 send = 15 likes", "60% hold = 5 to 10x reach".
  [Silma](https://silma.app/blog/instagram-hook-advice-is-made-up) traces each one to nothing.
- **Open loop in our sample**: Ekta always states the outcome or grievance first, then "तो आज हुआ
  ऐसा था ना / आज क्या हुआ था ना" to open the story; Ruhez uses "क्या है अभी बताता हूं". Both
  promise the answer is coming without saying it.

## 3. Speech rate and word count

| Source | Pace |
|---|---|
| Ekta, 9 clips [measured] | 4.3 to 5.1 words/s (about 260 to 300 wpm) |
| Techno Ruhez, 3 clips [measured] | 3.8 to 4.8 words/s |
| Abhi and Niyu, 2 clips [measured] | 2.5 to 3.2 words/s (calmer, English-heavy) |
| Chanchlani skit [measured] | 1.5 words/s (acting, pauses) |
| **Aman, our first take** (`brand/voice/README.md`) | **138 words / 56 s = 2.5 words/s** |
| [blog] "Hindi 100 to 110 wpm" ([speechminutes](https://speechminutes.com/hindi-speech-reading-time-calculator/)) | 1.8 words/s. Unsourced, formal speech; 2.5x slower than real shorts. Ignore |

Caveat: caption tokens split Hindi into many short words (का, में, है, ना), so Hindi counts run
higher than English for the same time. Count our script the same way (split on spaces).

Creators speak about 1.8x faster than Aman's first take. That gap, not the platform, sets the
length:

| Aman pace | 35 s | 40 s | 45 s |
|---|---|---|---|
| As is, 2.5 words/s | 88 | 100 | 113 |
| Tightened ("slightly fast", shorter pauses), 3.0 words/s | 105 | 120 | 135 |

**Target: 95 to 115 words for a 40 s reel** (hook plus CTA included). Go to 120 to 130 only if a
faster Aman take still passes the Hindi pronunciation gate. Hook line: 5 to 6 words so it lands by
2 s. "आज फिर से वही दिक्कत... खाने में क्या बनाऊँ?!" is 9 words, about 3.5 s at 2.5 words/s:
split it into two beats (text slams on beat one) or cut it to 5 to 6 words.

## 4. Endings

What the sample ends on [measured, verbatim]:

- **Boilerplate share plus subscribe** (Ekta, most clips): "चैनल पर पहली बार हो तो शेयर और
  सब्सक्राइब करके जरूर जाना।" About 11 words, 2.5 to 3 s.
- **Binary or open comment question**: the 38.7M Ekta clip (अचार या आलू की सब्जी?, in
  `hindi-reel-scripts.md`); "आपके पास कोई वन पॉट रेसिपी हो तो मुझे कमेंट करके जरूर बताना"
  (459K); "आपको इन टॉप 10 में से कितने पता थे? सच-सच मुझे कमेंट में बता दो।" (Abhi and Niyu, 1.9M).
- **Share framed as helping someone specific** (Ruhez, 2.7M and 3.3M): "इस वीडियो को शेयर करिए।
  दूसरों को भी बताइए कि ..." About 4 to 5 s.
- **Punchline, no CTA** (Chanchlani 27 s, 9.0M): ends on "आया मम्मी।" plus a tag line.
- **CTA length in the sample: 2.5 to 5 s, 10 to 20 words**, always the last sentence only.

Rules and evidence:

- **[primary]** Sends per reach is a top-three signal and weighs most for non-followers
  (`reel-craft.md`). So the ending should earn a send.
- **[primary, Facebook page]** Meta's engagement bait rule: posts that "explicitly request
  engagement (such as votes, shares, comments, tags ...) for purposes other than a specific call
  to action" are demoted ([Meta Transparency Centre](https://transparency.meta.com/en-gb/features/approach-to-ranking/content-distribution-guidelines/engagement-bait)).
  The page does not say it covers Instagram. Safe reading: a send line tied to a real person and
  a real use ("जो रोज़ पूछता है, उसे भेजो") is a specific CTA; "share karo, like karo" is bait.
- **[blog]** A hard end card or CTA right before the loop point kills the replay
  ([influencers-time](https://www.influencers-time.com/loop-optimized-reels-the-seamless-cut-that-boosts-rewatch-ra/)).
  Unmeasured, but it argues for a CTA that is still part of the story, not a separate card.
- No source found, for or against, on "send this to mom" in India specifically. WhatsApp is used by
  80.8% of Indian internet users ([Meltwater](https://www.meltwater.com/en/blog/social-media-statistics-india)),
  so a reel that looks useful to forward to a family group fits how Indians already share.

**Recommendation**: end on the punchline (mom's flat one-liner or the family eating), then one
spoken send line of 6 to 9 words, about 3 s, aimed at a specific person ("जो रोज़ पूछता है 'आज क्या
बनाऊँ?', उसे ये भेज दो"). Put the comment question in the caption, not the voice. Make the last
frame's words echo the first line so the loop reads as an answer to the hook. No subscribe or
follow line.

## 5. Beat template, 40 s at 2.5 to 2.8 words/s (about 100 to 110 words)

| Beat | Seconds | Words | Job |
|---|---|---|---|
| Hook | 0 to 2.5 | 5 to 6 | Grievance in the family's words; voice at 0.0 s; text slams on the same words |
| Escalate | 2.5 to 9 | 16 to 18 | List-then-twist (दाल? राजमा? आलू? फिर वही) and mom's question; frustration peaks |
| Turn | 9 to 12 | 7 to 8 | "तो आज मैंने क्या किया, देखो" style tease: open loop |
| Demo | 12 to 24 | 30 to 33 | Fridge photo, ChatGPT, the real prompt on screen; calm, short commands |
| Reveal | 24 to 32 | 20 to 22 | Three dishes; one hype line only ("और भाई, कमाल हो गया") |
| Punchline | 32 to 37 | 10 to 12 | Mom's flat reaction or the family eating; relief in one concrete detail |
| CTA | 37 to 40 | 6 to 9 | One specific send line, echoing the hook |

Energy curve: high and exasperated for 0 to 9 s, drop to calm for the demo, one spike at the
reveal, warm and light for the ending. For Aman, set the hook lines to an exasperated, fast
description and the demo lines to calm.
