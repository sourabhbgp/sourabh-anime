# Film 02 thumbnail: thinking and six concepts (2026-11-15)

## What makes this audience click

The viewer is a daughter or son, 18 to 34, Hindi, on a phone. The thumbnail is about 168 px wide in the feed. She
decides in under a second, so the picture must do three things:

1. **One face, one feeling, big.** A neutral face disappears; a clear feeling stops the thumb. For this film the
   feeling is a mother's quiet hurt or a son's guilt, never crying loudly (small and held beats big).
2. **Self-recognition.** Our own numbers say this story travels because people see their own home in it (5.9M on
   Instagram, top comments on our sad reels blame the children). The strongest words are lines every viewer has said
   or heard at home ("Kya hai yaar, Mummy!", "Khaana rakh diya, beta"). She clicks because it is about her.
3. **An open question the title closes only halfway.** Thumbnail words and title must not say the same thing: the
   picture shows the feeling, the words raise the question, the title names the day (her birthday).

Rules I am holding myself to: three elements at most (face, one story object or second person, words); 2 to 4 words
in 2 or 3 short lines; warm face against a dark or cool side for contrast; bottom-right corner empty for the
timestamp. Designed only from the film's story, approved frames and character sheets (Sourabh, 2026-11-15: the
Instagram cover is not a reference).
The film opens on the kitchen scold, so a thumbnail that promises that moment is paid off in the first seconds.

**No tears in any of the six.** The film has none; the hurt reads from brows, lowered eyes and a pressed mouth.

## Web check (short, and thin)

General guides agree with the above; I found nothing specific to Hindi family-emotion channels, so our own data is
the better evidence.
- Emotional faces get noticed, neutral ones blend in; large bold high-contrast text:
  https://entreresource.com/youtube-thumbnail-best-practices/ and https://awisee.com/blog/youtube-thumbnail-best-practices
- Thumbnail text should add a hook the title does not already say; high clicks with fast drop-off means the
  thumbnail over-promised: https://vidiq.com/blog/post/youtube-thumbnail-tips/
- Two or three visual elements; YouTube Test & Compare picks the winner by watch time share, not clicks alone:
  https://growthos.in/blog/youtube-thumbnail-best-practices
- Keep it minimal and readable on every surface: https://thumbnailtest.com/guides/best-practices-youtube-thumbnail/
- Closest format (moral-dilemma short films, Dhar Mann): a face at the peak of the feeling, little text:
  https://rizzle.com/blog/post/consistent-thumbnail-perfection-what-creators-can-learn-from-dhar-mann
- I did not find a source for a hard "3 words" rule; it is a working limit set by the 168 px size, not a proven number.

## The six concepts

| # | Picture (one line) | Words | Why someone clicks | Title idea |
|---|---|---|---|---|
| T1 | Kitchen at night: Mummy's face close on the right, eyes dropped, mouth pressed, just after being shouted at | Kya hai yaar, **Mummy!** | Every viewer has said this to her own mother; seeing the face it lands on stings. Pays off in the film's first seconds (the scold hook) | Maa Ka Birthday Tha... Aur Bete Ne Chilla Diya |
| T2 | Morning: Mummy dressed up in the pink Banarasi and gajra, smile gone, glancing at the son blurred on the sofa with his phone | **Beta,** dekho na... | The brightest, prettiest frame; the gap is "what did he not look at?" Dressed up for someone who never looked up | Mummy Taiyaar Hokar Aayi, Bete Ne Dekha Tak Nahi |
| T3 | Night: her face on the pillow lit only by her phone, waiting, the dark room behind | Bas ek **wish...** | Loneliness in one image; "from whom?" is the question. Phone glow on a face in the dark is the highest-contrast picture of the six | Raat 11 Baje Tak Maa Intezaar Karti Rahi |
| T4 | The son (the lead) at night, hand gripping his hair, staring at the kheer and kaju katli she left him | Maine kya kar **diya?** | Guilt and "what did he do?"; the lead's gold eye is our most recognisable face and builds him | Jab Bete Ko Yaad Aaya, Bahut Der Ho Chuki Thi |
| T5 | Split: little him beaming with his crayon card (warm) against him today in headphones lit by the screen (cold) | **Bachpan** / **Aaj** | The simplest read at 168 px: two faces of one boy, warm against cold. "What changed?" needs no reading | Bachpan Mein Card Banata Tha, Aaj Birthday Hi Bhool Gaya |
| T6 | His room at night: she sets down the covered plate beside him, tender tired face; he is a dark shape in headphones in front | Khaana rakh diya, **beta** | The line every Indian child has heard after a fight; the mother who serves even after being shouted at | Bete Ne Chillaya, Phir Bhi Maa Ne Khaana Rakh Diya |

Type: Baloo 2 ExtraBold (OFL, the brand's cover font), white with one yellow word, dark stroke and shadow.

## Built (2026-11-15)

- `T1.png` to `T6.png` (1280x720), `sizes.png` (each at 1280, 320 and 168 px wide with a stand-in timestamp).
- Source frames (the live page's left column): T1 `s5k-hurt`, T2 `s1b-odd`, T3 `s6a-bed-sad`, T4 `endcard-regret`,
  T5 `s6-photo`, T6 `s5r-door` (all in `copy/new/w/`).
- Pictures: `raw/T<n>.png`, prompts in `raw/jobs-raw.json` (`scripts/codex_image.py`; T3 is the second take, the first
  read too young with an oversized hand). T5's left half is the approved film frame `copy/new/w/s6-photo.png`.
- Words: `make_thumbs.py` (rerun from the repo root to change wording, size or position).
- Checked at 168 px: every face and every word reads. T2 and T3 were re-set after the first pass ("dekho na..." and
  "chahiye thi" were too small; T3 is now "Bas ek wish...").
- Known weak points: T6 has the smallest face and her hand sits under the timestamp; T3's face reads the youngest of
  the Mummy pictures; T4's face is drawn a little sharper than the film frames and leans toward shock.

**My picks:** T1 first, T4 second; run T1, T4 and T5 in YouTube Test & Compare (it takes three).

## Round 2 (2026-11-15): T4 is the base, plus a little T1

Sourabh on round 1: not happy as a whole; "something T4 and a little T1, combine both, few options", then "T4 is best
among all previous". So every option keeps T4's core (the son's regret face at T4's size, hand in his hair, the kheer)
and adds T1's element (Mummy's hurt face, or his shout) in a different way. The combination is cause and result in one
picture: his shout, her hurt, his regret.

| # | Picture (one line) | Words | How T1 comes in | Why someone clicks |
|---|---|---|---|---|
| V1 | Split frame: her hurt face in the warm kitchen, his regret in the cold night, the kheer bowl on the seam | Kya hai yaar, **Mummy!** | Her face, as big as his, plus the shout | The shout, the face it landed on and the boy who now knows, all at once; warm against cold reads at any size |
| V2 | T4 in front, her hurt face behind him as a dim warm memory | Maine kya kar **diya?** | Her face as what he sees in his head | T4 as he liked it, now with the reason for the regret |
| V3 | T4 with the steel dome lid big in front, her hurt face reflected in the steel | Sorry, **Mummy...** | Her face inside the object he stares at | The quietest one: he looks at the food and sees her; two words, the biggest type |
| V4 | T4 big in front; behind him she stands small in his lit doorway, head bowed, holding her pallu | Kya hai yaar, **Mummy!** | Her whole figure, small, plus the shout | His face stays the whole picture; she is the small warm figure he has not turned to see |
| V5 | Two close faces in one dark frame: she is turned away and silent, he stares at the kheer between them | Mummy chup **ho gayi...** | Her face, as big as his, turned away | The silence after shouting at your mother; a line every viewer knows from home |
| V6 | T4's picture untouched, her hurt eyes (cut from T1) as an anime cut-in panel above the words | Maine kya kar **diya?** | Her eyes only | Both pictures he liked, pixel for pixel, nothing redrawn; the eyes read at 168 px |

Title ideas (the title names the day, the thumbnail does not): "Maa Ka Birthday Tha... Aur Bete Ne Chilla Diya" for the
shout options (V1, V4); "Jab Bete Ko Yaad Aaya, Bahut Der Ho Chuki Thi" for V2, V3, V6; "Us Raat Mummy Ne Kuch Nahi
Kaha" for V5.

### Built

- `V1.png` to `V6.png` (1280x720), `sizes-v.png` (each at 1280, 320 and 168 px wide with a stand-in timestamp).
- Pictures V1 to V5: `raw/V<n>.png`, prompts in `raw/jobs-raw-v.json` (`scripts/codex_image.py`, refs = `raw/T4.png` and
  `raw/T1.png`, "keep him exactly as image 1"). V3 is the second take (`V3b`): the first drew her as a small woman under
  a glass dome, not a reflection.
- V6 has no new drawing: `raw/T4.png` unchanged plus a crop of her eyes from `raw/T1.png`, built in `make_thumbs_v.py`.
- Words: `make_thumbs_v.py` (reuses `make_thumbs.py`; rerun from the repo root, optionally with names: `... V1 V6`).
- No tears in any of the six. Bottom-right is his plain t-shirt in all six.
- Checked at 168 px: his face and the words read in all six. Her face reads in V1, V2, V5 and V6 (eyes); in V3 and V4
  she is small (V4 reads as a bowed figure in a lit door, V3 as a face in the dome, which can still look like a head
  under a lid at a glance).
- Known weak points: V2's and V1's words are smaller than T4's (her face took the space); V2's memory face reads a
  little younger than the film Mummy; V3 and V4 as above.

**My pick:** V2 first (T4 kept whole, plus the one thing it lacked: why he feels this), V5 second (two big faces and
the line "Mummy chup ho gayi..."). V6 is the safe third for YouTube Test & Compare: nothing in it is redrawn.
