# Emotional expressions: sad mothers, careless sons, stroke faces (2026-11-02)

Reusable rules for drawing and prompting faces. Researched for reel eight (hook review in
`projects/everyday-ai-totli-zabaan-hi/board/reviews/expressions-s1.md`).

## 1. Principles

- **Thought first, then face, then body** (Ed Hooks). Write what the character is thinking; the face
  follows. A face that matches no thought reads as "acting".
- **Small and held beats big** (Ghibli, Up's wordless montage). Realism comes from well-observed small
  gestures and posture, not extreme faces. One clear change per panel.
- **The brows carry the feeling, the mouth carries the volume.** A loud line opens the jaw; whether it
  is angry or careless is decided by the brows and the gaze.
- **Status:** low status = looking down, smaller body, hands pulled in; high status = stillness, ease.

## 2. Sad and hurt (the mother)

FACS sadness = AU1 + AU4 + AU15 (+AU17): inner brow ends lifted and pulled slightly together, upper
lids heavy, lip corners pulled down, chin a little pushed up so the lower lip pouts. Anime guides add:
eyes a touch narrower, lower lids curving up slightly. **Hurt** is sadness plus a quick look away:
she looks at him, then the eyes drop and stay down. **Shame** (Keltner): head tilts down, gaze down,
no smile, hand hides (her shaking hand under the blanket).

## 3. The apologetic smile (and the smirk trap)

Ekman's "miserable smile": a small smile laid over a sad face, not trying to look happy. Keltner's
embarrassment display: lips pressed together, corners only slightly up, gaze down, head down.
**Trap:** a one-sided lip lift is the FACS code for contempt. A lopsided smile reads as a smirk unless
three things are drawn with it: inner brows up, lips pressed (no teeth), eyes dropped. All three, always.

## 4. Scolding vs irritated vs careless (the son)

| | Scolding | Irritated | Careless (what Beta is) |
|---|---|---|---|
| Brows | pulled down and in, hard | slightly together | level, slack, maybe one a bit up |
| Eyelids | wide, lower lid tense, staring | narrowed | half-lowered, hooded, bored |
| Gaze | locked on her | on her, then an eye roll | flicks to her, mostly on the phone |
| Mouth | wide, square, teeth | pressed, sigh, one corner tight | open for the loud words, loose, no tension |
| Head | pushed forward toward her | tilted back, exhale | only half turned to her, chin level |
| Shoulders, body | squared to her, leaning in | stiff | angled to the door, weight on the door-side foot |
| Hands | pointing, jabbing | hand on hip, rubbing forehead | loose flick toward the object, phone hand up |

Careless is the absence of attention, not the presence of anger.

## 5. Stroke face (central facial palsy), medically

- **Lower face only, on the paralysed side:** mouth corner lower at rest, nasolabial fold (smile line)
  flattened, cheek slack, lips not fully sealed at that corner (a tiny gap, saliva possible).
- **Forehead is spared.** Both brows move. Sad brows lift on both sides.
- **Eye closure is spared** in nearly all cases. A drooping upper eyelid is Bell's palsy (or a rare
  "cerebral ptosis"), not the typical stroke face. A slightly softer, lax lower lid on the weak side is
  acceptable; "eyelid half shut" is not.
- **Smile:** a voluntary or polite smile lifts only the good side. A real felt smile can move the weak
  side more (emotional vs voluntary dissociation), so a moment of true joy may look nearly symmetric.
- **Speech effort:** jaw and good-side lips do the work, weak corner lags, brows furrow with effort,
  eyes may squeeze shut on the push, the word breaks, she presses her lips shut. Saliva at the weak corner.
- **Body:** arm on the paralysed side curled and still; she uses the good hand for everything.

## 6. Writing it into a ChatGPT prompt

- Use body parts, not emotion labels. Not "sad", but "inner ends of both eyebrows raised, eyes looking
  down, lips pressed, corners pulled down".
- ChatGPT draws tears for "sad" and a whole-side droop for "stroke". Always add: "eyes dry, no tears,
  no wet shine under the eyes" and "both eyebrows move normally, forehead even on both sides, both eyes
  open the same".
- Name the stroke side in picture terms: "her RIGHT side (picture-left when she faces us)".
- Stroke template: "the right corner of her mouth sits lower and slack, the smile line beside it is
  flat, her right cheek hangs slightly, lips not quite closed at the right corner; both eyes open
  normally".
- One emotion, one gaze direction, one hand action per panel.

## Sources

1. WikEM, Facial paralysis: https://wikem.org/wiki/Facial_paralysis
2. Wikipedia, Central facial palsy: https://en.wikipedia.org/wiki/Central_facial_palsy
3. Emotional facial palsy review (PMC): https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9616739/
4. Mime evaluation in post-stroke facial paralysis (SciELO): https://www.scielo.br/j/pfono/a/C8Nrg97694g5YN5cGFx49zs/?lang=en
5. Supranuclear ptosis after cerebral infarction (AAN 2026): https://index.mirasmart.com/AAN2026/PDFfiles/AAN2026-003779.html
6. STARs, Effects of facial weakness: https://www.chsselearning.org.uk/core-competencies/7-muscle-weakness/effects-of-facial-weakness/
7. Wikipedia, Facial Action Coding System: https://en.wikipedia.org/wiki/Facial_Action_Coding_System
8. Keltner 1995, embarrassment display: https://greatergood.berkeley.edu/dacherkeltner/docs/keltner.embarrassment.jpsp.1995.pdf
9. Penn State, Negative self-conscious emotions (secondary): https://psu.pb.unizin.org/psych425/chapter/facial-expressions-3/
10. Ekman and Friesen 1982, Felt, false and miserable smiles: https://www.doi.org/10.1007/BF00987191
11. Ed Hooks, Acting for Animators: https://www.routledge.com/Acting-for-Animators/Hooks/p/book/9781032266473
12. Nausicaa.net, Miyazaki on facial and body detail: https://nausicaa.net/miyazaki/sen/breathing.html
13. Rotoscopers, Up's married-life opener: https://rotoscopers.com/2014/05/06/how-the-married-life-opener-elevates-up-to-animations-greatest-heights/
14. AnimeOutline, Sad anime eyes: https://www.animeoutline.com/how-to-draw-sad-anime-manga-eyes/
