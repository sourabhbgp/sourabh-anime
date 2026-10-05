# Critic H on script D4 "Iss baar sach mein" (2026-10-05)

Independent critic, first read. Did not read concepts/. Watched it twice in my head: as a 32-year-old woman who cried
at part 1, and as a stranger who lands on part 2 cold.

## Overall: 7.6 / 10

The door scene (S7) and the payoffs after it are the best writing in the project so far: "Khaana kha liya, beta?" /
"Abhi nahi, Mummy." is a knife; "Bura laga tha, beta... bahut." stops the redemption from being cheap; "Roz dekhti
hoon." is perfectly understated; "Baad mein nahi... abhi." and "Aap bahut achhi lag rahi ho, Mummy." pay off part 1
without a word of explanation. The woman who cried at part 1 cries again here and smiles at the click. That part is
8.5+.

What holds it under 8: a stranger does not know WHY he is guilty until 1:30 (the recap shows a twirl and a spoon,
not the scold); the S2 narration is muddy Hindi and frames the need as "a sorry is not enough, I need a gift",
which is the exact opposite of what 1,096 comments said; the almirah search has no clear motive (what gift is he
looking for in his mother's cupboard?); the AI scene is accurate but thin on everyday benefit; and the reel runs
about 2:55, with roughly 55 s (0:17 to 1:15) carrying only two narrator lines.

Do not let the callbacks inflate this. Fix the MUSTs and it is about 8.4.

## Sub-scores

| Area | Score | Why |
|---|---|---|
| Opening (0 to 10 s) | 7.0 | Neha's "sach sach batao" at frame 0 is real conflict, "Part 2" and time on frame 0, no music: all right. Mummy's lie is a great hook. But the two silent recap cuts (twirl, spoon) tell a stranger nothing about the shout. |
| Earned redemption | 8.0 | PC off, 40 min of his own hands, a specific sorry, he takes "bura laga" with no defence, feeds her first, looks at her, puts her in the photo, new lock screen. Earned. Only gap: S2 says he could not go in "with just a sorry", which argues against the audience's own value. |
| Reveal | 8.0 | Dramatic irony works: viewer knows the photo, he does not; his face is the payoff. "Ye... aapke phone pe?" / "Roz dekhti hoon." is clean. Thumb-on-cheek mirrors the thumb-on-screen: strong. |
| Song | 7.0 | One line, off key, voice crack, rhyme on "ji": light and fits the timer gag. Mummy's "Sur galat hai... par baat ekdum sahi!" is the real laugh and gives the haters their satisfaction. The lyric itself is thin. |
| Ending image | 8.5 | Two lock screens side by side, hers the old boy alone, his the new photo with her laughing, both clocks to 12:00. Says the whole story with no words. "Bhaiya ne wish kiya. Iss baar sach mein." pays off her lie with grace. |
| Logic | 6.5 | Almirah motive unclear; S2 motive ("not with just a sorry") fights the audience; he leaves her lying awake and hurt 40 more minutes (fixed decision, but S6 underlines it). Rest holds: Neha's call follows her unanswered voice note, plate on the hall table to free a hand, "wahi photo" after he saw the lock screen. |
| AI scene | 6.5 | Natural trigger (cracked glue stick, no chart paper, 11:24 pm, shops shut), short (about 9 s), every screen word traces to the run (prompt verbatim, "Bilkul.", steps 1, 3, 4, dash to full stop, emoji dropped). But a viewer may think "ribbon se baandh do, ye toh khud soch leta"; the everyday benefit is only spoken in the close. |
| Hindi naturalness | 7.5 | Dialogue is natural Delhi Hindi throughout. Weak: S2 "uski taraf se haan bol diya tha" (stiff, unclear), "Aaj toh aapka birthday hai" (sounds like he is informing her), "Banayi bhi toh aapne hai" (odd reason for the first spoon), S11 line one long and explainy. |
| Rules | 9.0 | All 11 moods are in the TAG map; zero dashes; NEHA, NARRATOR, MUMMY, BETA in cast.json; numbers as words; no "tu"; no tears; our own UI; Mummy says "Beta"; narrator close has named share, open story question, follow; banned v5 beats avoided. |
| Buildable from still panels | 7.0 | All two-pose moves listed; phones, chat, clock flips are easy UI. Heavy panel count (about 35 to 40), and S6 "moving panels" of hands cutting and drawing plus the scissors fall need careful pose pairs. |
| Length | 6.5 | Rough count: S1 17, S2 12, S3 9, S4 14, S5 10, S6 11, S7 40, S8 12, S9 22, S10 8, S11 16: about 2:50 to 3:00, longer than part 1's 2:21, with the long quiet stretch early. |

## Fixes, most important first

### 1. MUST. S1 recap: the stranger never sees the shout
Problem: under her lie, a twirl and a falling spoon with no sound mean nothing to someone who did not see part 1. They
must know he SHOUTED at her on her birthday before the 55 s quiet stretch, or they leave.
Replacement: split her line and put the cuts in the gap, with his shout as a low, muffled echo (recap, not a new line):
- `[MUMMY, plain, normal] Haan... haan, kiya na!` (Yes... yes, he did!)
- `# SEE:` cut 1 (1.0 s): morning, she twirls in the silk saree, he never looks up from the phone. Cut 2 (1.2 s): his
  room, headphones, mouth wide, shouting at the door; his "dimaag kha rahi ho!" low and muffled, part 1 audio. Cut 3
  (1.0 s): her hand lets go of the spoon, silence. Back to her, smile held.
- `[MUMMY, plain, normal] Subah subah, sabse pehle.` (First thing in the morning, before anyone.)

### 2. MUST. S2 narration: muddy Hindi, and the motive fights the audience
Problem: "uski taraf se haan bol diya tha" is stiff and does not say "she lied for him". "Himmat nahi hui, khaali haath
sirf ek sorry le ke" tells the 630-like crowd that a sorry is not enough, the opposite of their value, and it is
telling, not showing. It also leaves the almirah search with no motive (see fix 3).
Replacement:
- `[NARRATOR, plain, normal] Mummy ne Neha se uske liye jhooth bol diya tha... aur Sourabh kis munh se andar jaata?`
  (Mummy had lied to Neha for him... and with what face could Sourabh go in?)
- `[NARRATOR, plain, normal] Baarah bajne mein pachaas minute the... aur Sourabh ko kuch apne haathon se bana ke dena
  tha.` (Fifty minutes to midnight... and Sourabh wanted to give her something made with his own hands.)
Bonus: "jhooth" now pays off directly in S10's "Iss baar sach mein."

### 3. MUST. S3 almirah: give the search a motive
Problem: "looking for anything to give" in his mother's own cupboard reads as "regift her own stuff", which makes him
look worse. With fix 2 he is looking for paper to make something; the box turns "a card" into "THAT card".
Replacement SEE line: "looking for paper, anything to make something with: wedding cards in a rubber band; gift paper
folded flat as if ironed; a ribbon roll." In S4 change "the idea arrives" to "now he knows exactly what to make: he
props the old card on the desk." Everything else in S3 and S4 stays.

### 4. MUST. Trim the quiet stretch (whole beats, not words)
Problem: 0:17 to about 1:15 is two narrator lines and silent inserts; at about 2:55 total the stranger drops here.
Replacement: S3 inserts down to three quick ones (wedding cards, gift paper, the box) at about 0.8 s each; S4 HOLD 2.5
on his face to 2.0; S6 cut the 11:24 snipping panel and keep only the drawing panel plus the CLANG near miss (the
CLANG is the tension that holds the middle, keep it). Aim for S2 to S6 under 50 s together.

### 5. NICE. S7 "Aaj toh aapka birthday hai, Mummy" sounds like he is informing her
Make it finish the sentence he cut off in part 1 (she said "Aaj toh..." and he shouted):
`[BETA, emotional, slow] Shaam ko aap keh rahi thi, "aaj toh"... Aaj toh aapka birthday hai na, Mummy. Happy birthday.`
(In the evening you were saying "today is"... Today is your birthday, isn't it, Mummy. Happy birthday.)

### 6. NICE. AI scene: put the everyday benefit inside the scene
Problem: the reason and benefit only arrive in the S11 close. Add one Latin sticker of our own over the step cards
(not an AI line): "Glue nahi? Ribbon se baandh do." Keep the ribbon card the longest, as written.

### 7. NICE. S11 close line one is long and sounds like a disclaimer
`[NARRATOR, plain, normal] Card banane ka tareeka ChatGPT ne bataya... par andar ke shabd, Sourabh ke apne the.`
(ChatGPT showed how to make the card... but the words inside were Sourabh's own.)

### 8. NICE. S8 first spoon: clearer, warmer reason
`[BETA, tender, normal] Cake toh nahi hai, Mummy... par pehla chammach birthday wali ka.` (There's no cake, Mummy...
but the first spoon goes to the birthday girl.)

### 9. NICE. Neha's grace at the end
"Wallpaper mein bas beta hi hai" was the top reply. The comment question "kiski photo lagi hai?" will reopen it (good
engagement, some sting). Give Neha one reply bubble in S10 after the send, Latin on screen: "Agli photo mein main
bhi!" (Next photo, me too!). Sets her up as the recurring character and softens the sibling sting.

### 10. NICE. Unopened mithai box
Planted in part 1, never paid off. In S7 he can set the still-sealed box beside the plate on the hall table; in S8 he
opens it with the plate. No line needed.

## Risks I am not scoring as fixes (fixed decisions)

- The silent middle means she lies awake and hurt for 40 more minutes while he crafts; S6's "hurt, awake" shot makes
  this visible. Some viewers will say "pehle sorry bol deta". Fix 2's "kis munh se" makes the delay human.
- The viewer already knows the lock screen, so the reveal is his face, not a twist. That works, but only if his
  reaction panel is drawn well (brows up, chin tight, eyes moving phone to her).
