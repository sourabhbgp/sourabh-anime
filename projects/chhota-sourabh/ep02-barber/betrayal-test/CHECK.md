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
