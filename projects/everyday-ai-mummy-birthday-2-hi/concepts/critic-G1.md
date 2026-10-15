# Critic G1 on concept D3 "Iss baar sach mein", 2026-10-05

Independent critic. Read only: WRITER-BRIEF.md, part 1 script-roman.txt, script-rules.md, the run
`media/runs/2026-10-05-card-no-glue.md`, and D3.md. The creator's fixed decisions (the overheard lie, the silent
middle with her awake, the hall cupboard box, the recreated class 2 card, the lock screen unknown to him until she
shows it, the funny song) are not penalised; only how they are executed is scored.

Checked mechanically: every mood key is in the `TAG` map of `scripts/eleven_dialogue.py`; there are no em-dashes or
en-dashes in D3; no "tu"; every AI word on screen is a verbatim subset of the run (steps 1, 3, 4; the dash shown as
a full stop; the emoji dropped).

## Scores (harsh)

| Area | Score | Why |
|---|---|---|
| Opening (new viewers) | 8.0 | Neha's "sach sach batao" at 0.2 s is a line with conflict, "Part 2" on frame 0, no music, and the lie tells the whole situation by 6 s. A new viewer still never sees the actual crime (the shout) until S7 explains it in words. |
| Opening (returning) | 8.0 | The protective lie is a new wound and "reply bhi nahi kiya" links to the voice note. The recap cuts (twirl, mithai box) are the weaker part 1 images; the spoon drop, the posted hook, is missing. |
| Emotion and earned redemption | 8.5 | He switches off the game, searches, works with his hands for 30 minutes, names the shout in his sorry, and only then does she give. "Khaana kha liya, beta?" first is the best line in the draft. Redemption is earned, not bought. |
| Reveal | 8.0 | Dramatic irony is set up properly (lock screen at 11 s, card in the box, he does not know). "Ye... aapke phone pe?" / "Roz dekhti hoon." lands. The reveal is the right size: short, silent push, then two lines. |
| Song as relief | 7.0 | Well placed: after the sorry, the kheer and the compliment, motivated (making her laugh for the photo). "Sur galat hai... par baat ekdum sahi!" agrees with the audience who hate him: a good laugh. "ji / ji" is a lazy rhyme, and `[sings]` on v3 is a recording risk (the fallback is noted). |
| Ending image | 7.5 | The two lock screens at 12:00 (hers: him alone; his: the two of them) is a strong mirror. But it is the fifth closer in a row (palm, kheer, photo click, Neha message, two phones); the last 30 s keep ending. |
| Logic | 7.0 | Three holes: (1) why he does not just knock at 11:06 is answered only by an abstract narrator line ("haan sach karna"; a wish at the door would already make "wish kiya" true); (2) the empty chart paper tube and dried glue are shown in S3 while he is "looking for any gift", before the card idea exists, so they read as random inserts; (3) the clang works. The rest holds: the clock, her being awake, the door order, Neha closed by Mummy's own message. |
| AI scene | 5.5 | Natural reason and a seen problem, the AI does not write his words (good). But it is silent and text-only: a 35-word prompt held 1.5 s and three 12 to 15 word step cards at 1.5 s each will not be read on a phone, so the viewer gets "he typed something" and nothing useful. The trick itself (wedding card as card, ribbon in place of glue) is modest; the narrator close carries the whole benefit. This is the scene most likely to repeat part 1's "AI did not land". |
| Hindi naturalness | 8.0 | Line by line below. Most lines are natural spoken Delhi Hindi; the narrator lines and the sorry are the stiff ones. |
| Rules | 8.0 | Near-reuse: "birthday khatam hone mein, ek ghanta bhi nahi bacha tha" is part 1's narrator line "Mummy ka birthday khatam hone mein bas ek ghanta bacha hai" with one word changed. "Baad mein nahi... abhi." and "Aaj toh..." are deliberate inversions, fine. Narrator close has all three asks. |
| Buildable from stills | 7.5 | About 30 panels, mostly simple. Hard ones: two feeding two-shots (spoon at her mouth, kaju katli at his), palm on cheek with thumb moving (needs a drawn second pose, no warp), the scissors fall (insert plus her head lift, fine). The timer photo needs two poses (stiff, then laughing on his shoulder). |
| Length | 7.0 | About 2:08 is fine against part 1's 2:21, but 66 s sit after the knock (S7 to S10). The silent middle (about 33 s) is the creator's call and has the clock and the clang to move it. |

**Overall: 7.6.** A real, earned redemption with two great lines ("Khaana kha liya, beta?", "Roz dekhti hoon") and a
good mirror ending. It is held back by an AI scene nobody will read, a soft motive for walking away from the door,
and an ending that ends four times.

## Hindi, line by line

- NEHA "Mummy, sach sach batao... Bhaiya ne aaj aapko wish kiya ya nahi?" Natural.
- MUMMY "Haan... haan, kiya na! Subah subah, sabse pehle." Natural; the escalation of the lie is good.
- NEHA "Pakka? Mujhe toh Bhaiya ne reply bhi nahi kiya." Natural.
- MUMMY "Arre, busy hoga... bachcha hai woh. Chalo, so jao, raat ho gayi." Natural, very Mummy.
- NARRATOR "Mummy ne uski taraf se haan bol diya tha... ab Sourabh ko woh haan sach karna tha." Stiff. "Haan sach
  karna" is written Hindi, not spoken. Fix below.
- NARRATOR "Aur birthday khatam hone mein, ek ghanta bhi nahi bacha tha." Near copy of part 1. Fix below.
- MUMMY "Khaana kha liya, beta?" Perfect.
- BETA "Abhi nahi, Mummy." Fine, but "Mummy" is then said three times in three lines. Drop it here.
- BETA "Sorry, Mummy. Shaam ko aap poochh rahi thi kya banaun... aur maine game ke chakkar mein aap pe chilla diya.
  Aapki baat bhi poori nahi hone di." Reads like a recap for the viewer; "game ke chakkar mein" is fine, "kya banaun"
  inside reported speech is clumsy. Shorten.
- BETA "Aaj toh aapka birthday hai, Mummy. Happy birthday." Good; it finishes her cut-off "Aaj toh...".
- MUMMY "Bura laga tha, beta... bahut." Natural, honest, does not make her look bad.
- BETA "Ye... aapke phone pe?" Natural.
- MUMMY "Roz dekhti hoon." Perfect.
- BETA "Pehla chammach aapka. Banayi bhi toh aapne hai." Natural.
- MUMMY "Baad mein nahi... abhi." Natural, good inversion.
- BETA "Mummy, wahi photo phir se lete hain? Iss baar aap bhi saath mein." Natural.
- MUMMY "Arre, aise kaise? Baal bikhre hain, saree bhi purani pehni hai..." Natural.
- BETA "Aap bahut achhi lag rahi ho, Mummy." Natural; strong payoff of "theek lag rahi ho".
- BETA sung "Happy birthday, Mummy ji... aapka beta, nalaayak ji!" Fits the tune; funny.
- MUMMY "Sur galat hai... par baat ekdum sahi!" Natural, the best laugh.
- On screen "Bhaiya ne wish kiya. Iss baar sach mein." Good.
- NARRATOR "...woh bata dega ki usi se kaam kaise chalega. Baaki, apne haathon ka kamaal hai." The first half is
  slightly off ("usi mein kaam kaise chalaana hai" is how people say it); "apne haathon ka kamaal hai" sounds like
  a craft ad and misses the theme (AI helps, the love is his).
- NARRATOR "Ye video apni Mummy ko bhejo. Aur comment mein batao, aapke phone ke wallpaper pe kaun hai? Aur aisi
  kahaniyon ke liye follow karo." Good; the question is tied to the story and to the 5.4k comment.

## Remaining fixes, most important first

1. **S5, the AI scene cannot be read.** A silent 35-word bubble at 1.5 s and three long cards at 1.5 s each is
   about 80 words in 6 s. Fix: keep the full prompt bubble, but put one big Latin sticker over it for the whole hold:
   "Na chart paper, na glue... ab?" (the only sticker in the quiet section, it is the practical beat). On the step
   cards, hold each 2.2 s and highlight only the key words in colour: "Purana shaadi card", "ribbon se baandh do",
   "sketch pen se likho". Take the time from S6 (cut the 11:33 panel to 1 s).

2. **S2, why he walks away from her door.** "Haan sach karna" does not explain why he does not just knock and wish
   her. Make the motive shame, not a riddle, and fix the part 1 near-copy at the same time:
   - `[NARRATOR, plain, normal] Mummy ne uski taraf se haan bol diya tha... aur Sourabh ki himmat nahi hui, sirf ek sorry le ke andar jaane ki. (Mummy had said yes on his behalf... and Sourabh could not bring himself to go in with just a sorry.)`
   - `[NARRATOR, plain, normal] Baarah bajne mein, bas baavan minute bache the. (Only fifty-two minutes were left before twelve.)`
   (Numbers as Hindi words in the voice script; 11:08 on screen.)

3. **S3 and S4, the plants come before the idea.** The empty chart paper tube and the dried glue stick mean nothing
   while he is "looking for any gift". Move both inserts to the end of S4, after the idea arrives: he props the old
   card on the desk, digs through the pile on his bed, finds the empty tube, twists the glue stick and it cracks. The
   problem is then seen one second before he types it. S3 keeps only the wedding cards, gift paper, ribbon and the
   box.

4. **S8 to S10, the ending ends five times.** Cut "he sets tonight's photo as his lock screen and sends it" and "he
   reads over her shoulder" as separate shots. One shot: her thumb types to Neha "Bhaiya ne wish kiya. Iss baar sach
   mein." and sends, then cut straight to the two phones at 11:59 to 12:00 (his already showing the new photo). Saves
   about 3 s and keeps the bookend.

5. **S1 recap, the crime is missing.** Swap the twirl cut for the spoon cut under her lie: (a) the mithai box held
   out and waved away, (b) her hand letting go of the spoon in the kitchen. New viewers then see what the sorry names,
   returning viewers recognise the posted hook, and the steel spoon in S8 pays off visually.

6. **S7, the sorry is a recap and "Mummy" repeats.**
   - `[BETA, emotional, slow] Abhi nahi. (Not yet.)`
   - `[BETA, emotional, slow] [gulps] Sorry, Mummy. Shaam ko aap kuch poochh rahi thi... aur maine game ke liye aap pe chilla diya. Baat bhi poori nahi karne di. (Sorry, Mummy. In the evening you were asking me something... and I shouted at you for a game. I didn't even let you finish.)`

7. **S7, the card's inside goes unread.** 2.0 s is too short for the child's line plus two of his lines, and the
   line is the emotional key. Hold 2.8 s, and let her read the start softly before her honest line (TALK: her):
   - `[MUMMY, tender, slow] Tab bhi... ab bhi... (Then too... now too...)`
   - then `[MUMMY, hurt, slow] Bura laga tha, beta... bahut.` unchanged.

8. **S11, the tip line.** Make it spoken and on theme (AI for the practical bit, love by hand):
   - `[NARRATOR, plain, normal] Dukaanein band hon, toh ChatGPT ko batao ghar mein kya rakha hai... woh bata dega usi mein kaam kaise chalaana hai. Baaki, pyaar toh apne haathon se hi dikhana padta hai. (If the shops are shut, tell ChatGPT what you have at home... it'll tell you how to manage with just that. The love, though, you have to show with your own hands.)`

9. **S9, the song take.** Keep the lyric. Record `[sings]` as its own take with the half-chanted fallback ready, and
   pick the take where his voice cracks on the last "ji"; a clean sung take kills the joke. Do not change the rhyme;
   the crack carries it.

10. **S7, the thumb on his face.** Draw it as two poses (palm on cheek; thumb moved), never a warp of one still; the
    doorway background must not move.
