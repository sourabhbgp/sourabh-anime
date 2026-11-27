# Betrayal test: blind checks (Codex gpt-6-astra, read-only, no context), 2026-11-28

## Sequence (check/sheet.png, 15 frames of out/betrayal-test.mp4)
Prompt: "Describe in two lines what happens in this sequence, as a viewer would."
> The boy watches eagerly as the stern barber picks up a fluffy brush, then looks shocked when the barber uses it to dust hair off his own arm.  
The barber sets the brush back on the counter, and the boy looks up at him before slumping in disappointment.  

## Faces (check/faces.png: the frame of each face state as it plays, 360 px wide)
Prompt: "For each frame: what does the boy feel, and what is he looking at?"
1. Excited and delighted, looking at the fluffy brush in front of him.
2. Shocked and alarmed, looking at the brush in the barber’s hand.
3. Sad and disappointed, looking down at the brush being placed on the counter.
4. Confused and startled, looking up at the barber’s face.
5. Dejected and wistful, looking down at the brush on the counter.

Intended: 1 happy at the brush (pickup), 2 stunned at the barber dusting his own arm, 3 watching the brush go back,
4 looks UP at the barber, 5 looks back DOWN at the brush. All five read as intended (2 says "looking at the brush in
the barber's hand", which is right: the brush is on the barber's arm).

# v2 blind checks (fix brief, 2026-11-28), out/betrayal-test-v2.mp4

## Face hair (v2/check/hair.png: 6 face states as they play, phone size)
Prompt: "Does the hair on his face look natural (like real clippings after a haircut) or arranged (an even pattern)? ... same places across the frames?"

Round 1 (cross-hatched clumps):
> The face clippings look arranged: tidy, crisscrossed clusters rather than randomly scattered hairs after a haircut. They stay in essentially the same places across all six frames.

Round 2 (final: loose strands lying one way, ragged clumps, stray strands):
> The clippings look more arranged than natural—distinct little clusters on the forehead and cheeks, rather than randomly scattered loose hairs.
> They stay in roughly the same places across all six frames, shifting with his face angle and expression.
Reading: the even-pattern problem is gone (no one calls it a pattern now) and the map holds across all faces. The checker still says "arranged" because it expects randomly scattered hairs, while Sourabh's note asks for exactly these clusters. His eye decides.

## Sequence (v2/check/sheet.png, 15 frames)
Prompt: "Describe in two lines what happens ... where does the brush end up compared with where it was at the start?"
> The boy smiles as the barber picks up the brush, then looks shocked when the barber dusts hair off his own forearm toward him.
> The barber puts the brush back on the counter, leaving the boy looking down sadly before glancing up at him.
> The brush ends upright on the counter in front of the boy, roughly where it started.
## Faces (v2/check/faces.png)
Prompt: "For each frame: what does the boy feel, and what is he looking at?"
Left to right:

| Frame | What the boy feels | What he’s looking at |
|---|---|---|
| 1 | Delighted and curious, with an open smile. | The fluffy brush the barber is holding in front of him. |
| 2 | Cheerful and interested. | The barber brushing his own forearm. |
| 3 | Shocked and alarmed. | The brush and the loose hairs falling from the barber’s arm. |
| 4 | Disappointed and uneasy; his expression has fallen. | Down toward the brush being placed on the counter. |
| 5 | Bewildered and apprehensive, as if seeking an explanation. | Up at the barber’s face. |
| 6 | Sad and dejected, perhaps feeling betrayed. | Down at the brush standing on the counter. |
All six read as intended (2 is the happy hold just before the stroke lands; 3 is the stunned take).
