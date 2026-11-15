
# The lead (name to come): master face, LOCKED 2026-10-16

> Branch `character/main-character-development`. Not on `main` until Sourabh merges it.

`master-face.png` is the single source of truth for his face. Sourabh made the final pass in ChatGPT
and locked it: eye colours, face, hair and skin shade, everything. Attach it to every image prompt and
derive every new image (sheets, expressions, LoRA training set) from it. Do not redesign any of it.

## Fixed traits

- **Eyes (his signature):** right eye (on the LEFT of the picture) bright honey gold `#EAA81A`, left eye
  (on the RIGHT of the picture) dark brown `#663928`. Both always visible. Never swap sides, never cover
  the gold eye with hair. Story idea (his): both eyes can turn gold when something happens.
- **Skin:** warm brown, light tone `#D69467`, shadow `#A96540`. Never lighter.
- **Hair:** short, messy, lifted anime hair, jet black `#141412`; side-swept fringe falling across the
  forehead with one strand between the eyes; short at the back and sides; slightly spiky tips.
- **Face:** slim face, pointed soft chin, thick straight black brows, small nose, friendly closed
  half smile, ears that stick out a little. 19, slim, not muscular.
- **Style:** sharp anime cel shading, clean dark outlines, flat colour with one shadow tone.
- **Outfit, LOCKED 2026-10-18 (Sourabh):** navy oversized ringer tee with mustard yellow ribbed collar and
  sleeve cuffs, black knee-length shorts. Relatable home clothes; the mustard echoes the gold eye. Prompt clause and
  all rounds: `lab/open-image/outfits/outfits.py` (`V1-ringer-tee`). Wrap top/sash, kurtas, Nehru vest dropped.
  FIT (locked 2026-10-19, Sourabh noticed drift): oversized drop-shoulder tee, sleeves end just above the elbow,
  hem at the hips just covering the shorts' waistband; shorts end just above the knee. Fit reference: v2 image 39.
  Colour: NAVY, chosen by Sourabh after the dim-room test (charcoal also held up; navy kept him crisper).
  Mystery mark: PARKED 2026-10-23 (Sourabh). Do NOT draw it on new art; it comes in later with the story. Design kept below.
  Mystery mark design (was locked 2026-10-18): a keyhole-shaped BIRTHMARK on the BACK OF HIS RIGHT HAND (round top, short
  tapered stem, warm brown ~25% darker than skin, soft natural edges; not a tattoo). It is skin and TURNS WITH THE HAND (Sourabh): round top toward the fingers,
  stem toward the wrist; upside down on screen when the hand hangs down. Refs: `birthmark-ref.png` (placement +
  orientation), `birthmark-shape.png` (shape). Day to day: no glow, never explained.
  Payoff (isekai or shonen, undecided): the mark and both eyes glow honey gold (`lab/open-image/out/G4-mark-glow.png`).
  No other accessories. The Mac model cannot draw it from text; v2 training images must include it.

## Next

1. Character sheet from this face: front, three-quarter, side, back + 6 expressions (ChatGPT, this image attached).
2. Pick ~20 clean images, train his LoRA on the Mac (mflux), test it.
3. Redraw Mummy and Papa in this same style so they belong to one show.

## Selection (live in `selection.json`, page: https://claude.ai/artifact/TfZRiZAPWDyxstdYKyDq5S)
- **Locked** = selected for training; **Parked** = kept, not used for now. Nothing is deleted.
- Angles locked (11): front, 3/4 both sides, profile both sides, back, look up, high 3/4, low 3/4, head tilt.
  A true "eyes lowered, looking down" is still missing.
- Happy/laugh locked (7): huge grin, mischief grin, loud laugh, grin with eyes closed, nervous laugh, smug
  chuckle, belly laugh. Parked: warm smile, big laugh (soft), cheeky grin, shy smile, giggle.
- Grid panels are ~620 px: for choosing only. Each locked image is regenerated alone at full size before training.
- He wants him VERY expressive (exaggerated anime faces) from here on.
- Eye physics: nose pointing to the RIGHT of the picture shows the gold eye nearer; nose to the LEFT shows brown nearer.
- NEVER: the cross-shaped anger vein mark (or any symbol) on his forehead/head (Sourabh 2026-10-16). No fangs or pointed teeth; normal flat human teeth always. Angry should include SERIOUS shonen-hero anger (heavy eye shadow, hard glare), not only comic.
- NO STICKERS / comic effects on him at all: no steam puffs, sweat drops, shock lines, sparkles, marks or symbols (Sourabh 2026-10-16). Expression comes from the face only.

## Face LoRA v1 (started 2026-10-16 ~05:05)
- Data: 36 locked images upscaled to 1254 then 1024 (`brand/characters/lead/full/`, local), captions in
  `lab/open-image/train/lead/data/` (trigger word `leadboy`, placeholder until he is named; identity left to the
  trigger, captions describe only what varies).
- Mac (mflux) test: ~40 s/step at 768 px, swap to 9 GB, free memory dipped to 11%: too slow for real training.
- Kaggle (free, T4 15 GB) with ai-toolkit, Z-Image-Turbo + Ostris training adapter, qfloat8, low_vram:
  768 px ran out of memory; 512 px fits at ~24 s/step. v1 = 1500 steps, 512 px, checkpoint every 250,
  ~10 h, kernel `sourabhbgp/leadboy-lora-train-v1`. RunPod 24 GB (~$0.50/run) is the faster option if needed.
- Next: download checkpoints (`kaggle kernels output sourabhbgp/leadboy-lora-train-v1`), test each on the Mac
  (z-image-turbo + LoRA), pick the best. Rotate the Kaggle token after this run.
- v1 results (Mac, z-image-turbo 8bit + LoRA, prompt "leadboy, ..."): the face, hair and skin come from the
  trigger alone in new scenes and outfits. Without eye colours in the prompt, both eyes go gold; WITH
  "his right eye is honey gold and his left eye is dark brown" they come out right at steps 750 to 1250.
  Step 1500 drifts the brown eye to amber in daylight (over-trained on gold). Pick: step 1000 or 1250.
- Laugh test (step 1000/1250, 2026-10-16): loud laugh and wink+thumbs-up work (eyes correct, teeth normal,
  thumb clean). Big grins make him look ~12, not 19; red tee + huge grin drifts toward a famous straw-hat
  hero, so avoid red with that grin. Two-hand poses fail (merged hands): the training set had no hands.
  For v2: add waist-up/full-body images with clear hands and an older face, once the outfit is decided.
- AGE FIX works (2026-10-16): add "He is a 19-year-old young adult man, adult proportions, mature face, defined
  jawline, slim but grown-up build, broad shoulders, long neck, not a child." Big grins and laughs then read 19,
  eyes stay correct. The stronger wording adds nothing; LoRA at 0.8 weakens his face. Use LoRA 1.0 (step 1000).
  STANDARD PROMPT = "leadboy, <action/scene/outfit>." + age line + eye line + "Normal flat teeth. Anime cel
  shading, expressive anime acting, no stickers, no text." No red tee with the huge grin.
