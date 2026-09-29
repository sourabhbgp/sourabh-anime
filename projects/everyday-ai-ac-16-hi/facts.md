# Facts: everyday-ai-ac-16-hi

Every prompt, answer and claim on screen or in the voice, with where it came from.
AI output shown on screen is from a real run, saved in media/runs/.

| Claim or on-screen content | Value | Source |
|---|---|---|
| Prompt Beta types and reads | "AC 16 pe chalane se kamra jaldi thanda hota hai kya? Ya 24 pe rakhna sahi hai? Simple Hindi mein, chhota jawab do." (voice reads the first sentence, "16" said as "solah") | media/runs/2026-09-29-ac-16.md, prompt 1, typed by Claude |
| 16 does not cool faster; same cooling speed at 16 and 24 | Narrator: "Nahi. AC ki thandak ki speed solah pe bhi wahi, chaubees pe bhi wahi." | run, answer 1: "AC generally apni capacity ke hisaab se hi cooling karta hai" + "16°C par AC chalane se room jaldi thanda nahi hota" |
| At 24 the AC rests once the room is cool | Narrator: "Chaubees pe kamra thanda hote hi AC aaram kar leta hai." | run, answer 3: "24°C par room jaldi target temperature tak pahunchta hai, phir compressor slow/stop hota rehta hai, isliye bijli kam lagti hai" |
| At 16 the AC keeps running trying to reach 16, and the bill keeps growing | Narrator: "Par solah pe, AC kamre ko solah tak laane ki koshish mein chalta hi rehta hai, aur bill badhta hi rehta hai." | run, answer 3: "16°C par AC ko room ko bahut zyada thanda karna hota hai, isliye compressor zyada der tak chalta hai"; bill: answer 2, each degree up saves about 3 to 6 percent, so a lower setting uses more electricity |
| 24 gives comfort and saves electricity | Beta: "Matlab chaubees pe aaram bhi, aur bijli ki bachat bhi!" | run, answer 1: "24°C: comfortable + bijli ki bachat" |
| Best setting 24 to 26 | On-screen stamp (not spoken): "24 se 26 best" | run, answer 1: "24°C–26°C best setting hai normal use ke liye" |
| Each degree up saves about 3 to 6 percent electricity | On-screen sticker (not spoken): "1 degree upar = lagbhag 3 se 6% bijli bach sakti hai" | run, answer 2 (it adds: depends on model and room; put that in the caption) |
| Voices | NARRATOR Yatin (deep), PAPA Mohan, MUMMY Kahani, BETA Raunak M (ElevenLabs Voice Library, Eleven v3 Text to Dialogue, Starter plan) | brand/voice/cast.json |
| Display note | The run's answers use en-dashes ("24°C–26°C", "3–6%"); on screen show them as "24 se 26", "3 se 6" (no dashes rule) | display change only |
| "Speed same!" sticker | restates answer 1: "AC generally apni capacity ke hisaab se hi cooling karta hai" and "16°C par AC chalane se room jaldi thanda nahi hota" | run, answer 1 |
| Story and comic labels (not AI claims) | "45°C", "Dopahar 2 baje", "AC: 16!", "Phas gaya!", "ChatGPT ka faisla final", "Bill ab Beta ka", "Solah wale dost ko bhejo!", "Remote kiske paas?", "Follow karo" | story, written by us |
| Art | media/art/grid01 to grid10 (p01 to p40), location sheet, Papa sheet; ChatGPT image in the art chat https://chatgpt.com/c/6aba54d7-1154-83e8-8dfc-fba52ad5cc4f; generic characters; upscaled with Real-ESRGAN (scripts/upscale_art.sh) | ChatGPT image, 2026-09-29 |
| Sound and music | media/sfx/CREDITS.md (CC0, public domain and made here); music "Scheming Weasel (faster)" and "Cheery Monday" by Kevin MacLeod, CC BY 4.0 (credit in caption) | media/sfx/CREDITS.md |
| Bill amount "₹ 4,860" with "BIJLI BILL" (scenes 03 and 13) | fictional prop amount so the bill reads on mute; not a real person's money | story, written by us |
| Bill line "Beta ka room: 16°C, raat bhar" (scenes 03, 13, 14) | story plant so the ending pays off (Beta secretly runs his AC at 16); not an AI claim | story, written by us |
| Narrator closing lines (call to action) | "Beta toh phas gaya. Aap bach jao: ye video solah wale dost ko bhejo." and "Aapke ghar remote kiske paas rehta hai? Comment karo, aur follow karo." | story, written by us; our call to action, not AI output (ending approved by Sourabh 2026-09-29) |
