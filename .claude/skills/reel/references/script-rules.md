# Script rules (Sourabh's feedback, collected from reels one and two)

Read before writing or approving any script. Every rule here came from something he had to
correct once; he should never have to say it again.

## Process

1. **The script is the most important part.** Spend real time on it: research
   (`docs/research/comedy-scripts.md`, `hindi-reel-scripts.md`, `hooks-and-length.md`), write
   several different concepts, have independent critics score them, then refine one.
2. **Show Sourabh the script (romanized, in chat) before any voice is recorded.** He approves
   words; he often has his own plot. When he gives a plot, write HIS plot well, do not replace it.
3. **Never copy his words verbatim when he gives a direction** ("do not copy me, I just gave you
   direction"): turn his idea into better, natural lines of your own.
4. Hindi is written by subagents into files, never printed in the terminal (Devanagari garbles
   it). Show him romanized text.

## Story

- A real family moment first: a hot, sweaty problem, a fight, a person trapped in the middle.
  The character who uses AI must have a NATURAL reason to (reel two: Beta holds the remote,
  both parents shout at him, he asks ChatGPT to save himself).
- **Show the problem before any rule or twist, and who does what.** The fridge remake opened on
  the narrator saying "kuch bhi bolna mana hai" and Sourabh found it confusing: why is it banned,
  who put the note up? The fix: Mummy asks, Beta says "kuch bhi", she is fed up and makes the rule
  herself, saying she is writing it on the fridge. Every prop that matters gets a line or an
  action that shows who made it.
- **Let time pass before a repeat.** Asking again right after the rule made Beta look dumb; a
  narrator time jump ("Agle din shaam...") plus a sticker made the repeat a habit, and funny.
- **A remake is allowed when Sourabh asks for one** (reel one's plot became reel three): keep the
  plot spine, write every line new, and apply every rule here.
- **Every twist needs a planted reason.** Reel two's "bill tum bharoge" read as random to
  reviewers until the bill showed "Beta ka room: 16°C, raat bhar" earlier.
- **Never reuse a line, joke or beat from an earlier reel** (reel two's first draft had "ab phone
  sikhayega AC chalana", a copy of reel one's "phone sikhayega khana banana"). Keep a
  do-not-repeat list in `docs/research/comedy-scripts.md` and check it.
- **Explain the fact so a normal person gets it: the reason AND the benefit**, in everyday
  words, no jargon (no "compressor", "capacity"). Reel two: "zyada der chalta hai" confused him;
  the fix: "Chaubees pe kamra thanda hote hi AC aaram kar leta hai. Par solah pe, AC kamre ko
  solah tak laane ki koshish mein chalta hi rehta hai, aur bill badhta hi rehta hai." If the
  clearer line says more than the AI run said, ask ChatGPT a real follow-up in the same chat and
  base the line on that answer (everything the AI "says" is real).
- **Lines sound like real people talking, never clipped to fit a word count** (Sourabh,
  2026-10-01: "you are trying to forcefully fit the script"). "Kahin ja rahi ho?" became "Haan,
  achhi. Kahin ja rahi ho kya?"; "Birthday bhoolna maaf, par ye gaana kabhi nahi" became
  "Birthday bhoolna toh maaf hai... lekin ye gaana, kabhi mat gaana!". If the reel runs long, cut
  a whole beat, not words from lines. And length is secondary (Sourabh, same day): "it's okay to
  make it longer if the story is interesting; forcing it to fit makes the whole story useless."
  Cut only beats that are slack or confusing, never just for time.
- **Guilt and panic must make sense.** Asking Mummy for chai on her birthday is normal, not a
  crime; a "maine chai mangwa li!" panic line read as nonsense (birthday reel, 2026-10-01). The
  character feels bad about the real miss (forgetting), nothing else.
- **The family is comfortable middle class, not poor.** No "Rs 47 in the wallet", no "aakhri
  roti" sacrifice memories (birthday reel, 2026-10-01).
- **A joke prop stays a joke.** The re-gifted soan papdi ("teen ghar ghoom ke aayi hai") is
  rejected; making it the gift box later undid the joke.
- Put the silent beats in the script too: pauses, a character looking left and right, a
  reaction with no words (`# HOLD n` lines, `# SEE:` notes).

## Language (plain spoken Hindi a non-technical viewer follows)

- **"Tum", never "tu"**, with the verbs to match ("Tum remote do", "Tum mat dena", "bill tum
  bharoge").
- Commands to elders or in a family: "AC **chalao**", not "AC chala".
- Numbers as Hindi words in Devanagari in the voice script (solah, chaubees) so the voice says
  them right; Latin digits on screen.
- English words people really say stay in Latin letters: AC, bill, remote, ChatGPT, video,
  comment, follow.
- A word the voice keeps mispronouncing gets a clearer word, not a fight: "bijli bach sakti hai"
  was heard as "badh sakti hai" (the opposite), so it became "bijli ki bachat".
- No em-dashes or en-dashes anywhere. No real names, numbers, addresses, money or health data
  (a clearly fictional prop amount like "₹ 4,860" on a cartoon bill is fine, listed in facts.md).

## Emotion (Sourabh, 2026-09-30: "emotion is important, remember this")

- Emotion is written into the script, line by line, before he sees it. A take with no emotion
  "looks very bold" and gets rejected (fridge remake take one).
- Each line's mood must be a real Eleven v3 tag (the `TAG` map in `scripts/eleven_dialogue.py`);
  unknown words like "stern", "flat" pass through weakly.
- **Tags only where needed** (Sourabh, 2026-10-01: "you are always adding a tag at the start; only add a
  tag when necessary"). A mood tag or a [sighs]/[gasps] at the start of every line puts sounds before
  the words. Use mood `plain` (no tag) when the words carry the emotion; keep a cue only where the
  moment needs it (one sigh before a sad line, a laugh inside a tease). Eleven v4 drops a [laughs] at
  the very end of a line: put it inside the line.
- Add inline reaction cues where a real person would make them: `[sighs]`, `[gulps]`,
  `[laughs softly]`, `[gasps]`. `split_take.py` ignores them when matching words.
- The narrator is a warm, amused storyteller (amused, warm, playful, friendly), not "confident"
  on every line.
- Cast only the characters the story needs; mom and son alone is fine.

## Length and pace

- Dialogue comedy lands at about 2 words per second. Short lines, one idea each.
- Angry lines are fast; calm and explaining lines slower (the pace tag sets playback speed:
  fast 1.0, normal 0.95, slow 0.92, see `scripts/split_take.py`). Too slow is as bad as too fast.
- Pauses go AFTER a punchline (0.6 to 1.2 s), never before it.

## Ending (standing rule)

- Characters end on the punchline. **The NARRATOR always speaks the closing ask**: a named share
  ask ("ye video solah wale dost ko bhejo"), one open comment question tied to the story
  ("Aapke ghar remote kiske paas rehta hai?"), then follow. Never "comment a word or number"
  (Instagram demotes it). Hold the end card about 1 s after the last word so "Follow" reads.
