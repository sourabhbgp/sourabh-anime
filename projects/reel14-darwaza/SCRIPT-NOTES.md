# Reel 14 "Darwaza": script notes (v1, 2026-12-04)

## Wording changes vs story v4 (every one)

His story and lines are otherwise word for word.

| Scene | v4 | Script | Why |
|---|---|---|---|
| 2 | "Ghanti tod doge kya! Ruko!" (in the hall) + "Pata hai, pata hai! Ungli toh hatao!" (at the door) | one line at the open door: "Ghanti tod doge kya! Ungli hatao!" | his note 1 (she opens, he is still pressing, she scolds, then he lets go) |
| 2 | Boy: "Mummy! Main aa gaya!" | a giggle as he jumps, no words (Bholu) | his note 2 |
| 2, 8, 10 | tiny rubber chappals (flying off in scene 2) | his small school shoes; scene 2 ends on a slow push-in on them | his notes 3 and 4 |
| 6 | Boy: "Dadi, aapko pata hai hum hain. Phir daudti kyun hain?" | "Dadi, aapko pata hai na, hum hi bajate hain? Phir bhi aap daud ke kyun aati hain?" | "pata hai hum hain" is not how a child says it; Codex also found the question too composed for a scared small boy |
| 6 | Mummy: "Jis din sach mein wahi hua toh?" | "Kisi din sach mein woh aa gaya toh?" | stiff about a person arriving (Codex gave the same fix); "aa gaya" now rhymes with scene 10's "Mera Beta aa gaya" |
| 9 | "Mummy, do minute hain bas." | "Mummy, two minute hain bas." | gate: numbers spoken in English |
| 10 | "Mummy... main hoon. Sourabh. Tumhara Beta." | "Mummy... pehchaana nahi? Sourabh... tumhara Beta." | do-not-repeat: "Mummy... main hoon." is a line in reel nine (Anjaan aadmi), in the same "parents treat him as a stranger" beat |

Kept on purpose, though a rule could flag them:
- "ghanti aaram se bajana" is heard twice (scene 3 tease, scene 9 to the "school boy"). The skill says no line
  twice, but here the exact words are the point: his own goodbye tease comes back to him on the phone, and that is
  what stops him walking. A deliberate callback, not filler.
- "Ek baar gale toh..." uses "ek": an idiom ("just once"), not a count, so the English-number rule does not apply.
- She says "aap" to him in scene 10 after "tum" all reel: the switch is the story (she does not know him).
- "Pagal Dadi!": cruel, but it is the boys' cruelty in the story, not a joke at her.

## Gates (sad reel: no laughs, no AI moment, no CTA yet)

| Gate | Result |
|---|---|
| Do-not-repeat (every `projects/*/script-roman.txt`, plus Thoda Waqt, reel 13, Chhota Sourabh ep 01, Nani scripts) | 1 hit, fixed (reel nine "Mummy... main hoon."). Theme overlap noted: Thoda Waqt and the Nani reel also have a busy son on the phone; no line or prop is shared |
| Em or en dashes | none (script and SCENES) |
| tum / aap | Mummy "tum" to son and lane boys, "aap" only to the "stranger" at the door (intended); Beta "tum" to Mummy; small boy "aap" to Dadi. No "tu" |
| "Sourabh" once | yes, scene 10 only |
| Numbers in English | "two minute" (scene 9) |
| Mood tags | all in the TAG map of `scripts/eleven_dialogue.py`; tags only where words do not carry it; inline cues: laughing, giggles, laughs, laughs softly, laughs nervously, exhales, crying, pause |
| No narrator, no CTA | none written (CTA decided later) |
| Mummy never adds guilt | every line makes it easy for him; "Main kahan bhaagi ja rahi hoon" now carries a small laugh so it never reads as a dig |
| Length | about 2:14 (target 2:00 to 2:10, max 2:30); cuts ready in SCENES.md |

## Codex blind read (one round): 7.5/10

Full answer: `codex-critic.md`. Biggest flaw named: some lines explain instead of arising from the moment, mainly the
small boy's question.

Fixed (real flaws):
1. The small boy's question was too composed for a scared child: reworded (table above).
2. "Jis din sach mein wahi hua toh?" was stiff: reworded (table above).
3. The boy's question showed understanding, but the picture said "the boy does not understand": now "he does not
   know what to say".
4. Her "itna sa" hand was "against his chest", which reads as a tall child: now low, at his waist.
5. Scene 10 Mummy tagged `amused` read as mocking and broke her steady tone: now `warm` with a soft laugh, so her scene
   is one warm tone after the opening joy.
6. "Main kahan bhaagi ja rahi hoon" could read as a guilt dig: a soft laugh and a delivery note (no hurry, I am right
   here).
7. Time between the fall and the trunk was unclear: scene 8 now opens "the same evening" (the bump also says it).
8. Scene 3 "flight chhoot jayegi": delivery note "cutting in, breathless hurry, cheerful, not cold" (Codex: excited
   alone misses the hurry). "Pagal Dadi!" gets a nervous laugh to match "half scared, half laughing".

Not changed (not real flaws, or his lines):
- "Ek baar gale toh..." to "gale toh lag jao": his line reads naturally when he cuts in, which the script now marks.
- "Itni lambi ghanti...", "Mera Beta nahi dikha?", "two minute hain bas", "Aapki Maa raah dekh rahi hogi": Codex
  itself calls them valid spoken Hindi; "Maa" suits a woman of 68; his words stay.
- "Ghar jaiye, Beta..." called the most authored line: it is his ending and the emotional close; the note is to play
  it plainly, which the director's read says.
- Tone shifts in scenes 3, 9 and 10 are reactions inside one register (light in 3; his stop in 9), not happy to very
  sad jumps.
- Length 2:14: under the 2:30 max; the cut order is in SCENES.md if it runs long.

## Still weak (honest)

The first 9 s have no son and no bond on screen; the hook runs on shock. Cheapest fix if it tests weak is visual: a
framed photo of a small boy in school uniform beside Papa's garlanded photo, behind her in frame 0.
