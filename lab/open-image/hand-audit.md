# Hand audit, open image tests (2026-10-15)

Method: each image viewed whole to find every hand, then each hand region cropped at full
resolution and upscaled 2x to 6x (PIL Lanczos). Crops are in the session scratchpad (`handaudit/`).
Left/right means the character's own side unless written "viewer-left/right".

Verdicts: PASS (main-character hands clean, background only minor), MINOR (small flaw a viewer
would not notice on a phone), FAIL (a main-character hand a viewer would notice).

## A1-klein-recreate: FAIL
- son, right hand (viewer-left sleeve): FAIL, missing. The sleeve ends in an empty hollow cuff, no hand.
- son, left hand (viewer-right sleeve): FAIL, missing. Sleeve ends, no hand at all.
- mother, right hand gesturing: MINOR, fingers smeared together and blurred into the seated man's head behind.
- mother, left hand holding packets: PASS, four fingers on the packet, clean.
- background seated man: PASS, hand hidden at the counter.
- background couple right: PASS, hands hidden.
- Note: the oversized kurta may be the story gag. If the sleeve swallowing both hands is intentional, this drops to MINOR; as drawn the cuffs read as empty.

## A2-zimg-img2img-70: FAIL
- son, right hand (viewer-left): PASS, hand hangs from sleeve, fingers fine.
- son, left hand (viewer-right sleeve): FAIL, missing. Sleeve ends over the seated man's leg with no hand.
- mother, right hand gesturing: PASS, open palm, four fingers and thumb.
- mother, left hand holding packets: PASS.
- background seated man, background couple: PASS, hands hidden.

## B1v2-closeup-zoom: FAIL
- mother, hand over mouth: FAIL. Its forearm runs down to the same elbow as the hand holding the packets (viewer-right side). One upper arm carries two forearms and two hands, while her other arm (viewer-left) hangs down behind the shoulder bag. Extra arm.
- mother, left hand holding packets (gold bangle): hand shape itself PASS, but it shares the elbow above.
- mother, right arm (viewer-left): PASS on its own, hand hidden behind the bag.

## B2v3-son-mirror: FAIL
- son (real), near hand holding cloth: MINOR, a closed blob fist with almost no finger detail.
- son (real), far hand: hidden by body, fine.
- son (mirror), both hands: FAIL as a pair with the real son. The reflection shows both hands pinching a wide kurta across the chest; the real son holds a small hanging cloth with a tag in one hand at his side. The reflection does not match the pose.
- background shopper: PASS, blurred, hand reaching to rack.

## B3v2-reverse-two-refs: MINOR
- son (back view), right hand: MINOR, a small mitten blob peeking under the sleeve, no fingers.
- son, left hand: out of frame, fine.
- mother, right hand gesturing: PASS, palm up, slightly busy crease lines.
- mother, left hand on packets: PASS.
- background man at counter: PASS, hand behind counter.

## C1-edit-angry: PASS
- mother, right hand gesturing: PASS, palm up, thumb and curled fingers read correctly.
- mother, left hand on packets: PASS.
- background man: PASS, hand hidden behind cloth stack.

## C2v2-phone: PASS
- mother, right hand holding phone up: PASS, thumb on one edge, four fingers across the back, phone back faces us while she reads the screen (correct).
- mother, left hand at side pinching dupatta: PASS, thumb down, fingers tucked; slightly odd but plausible.
- background man: PASS, hidden.

## C3v2-dupatta: PASS
- mother, right hand gesturing: PASS (same as C1).
- mother, left hand on packets: PASS.
- background man: PASS.

## C4-edit-night: PASS
- mother, right hand gesturing: PASS.
- mother, left hand on packets: PASS.
- background man: PASS, dark, hidden.

## C5v2-remove-bag: PASS
- mother, right hand gesturing: PASS.
- mother, left hand on packets: PASS.
- background man: PASS.
- Note (not hands): the shoulder bag is still there.

## C6-edit-side-view: PASS
- mother, near (right) hand hanging: PASS, relaxed fingers, bangle.
- mother, far hand holding packets to chest: PASS, only fingertips show around the packet edge, plausible grip.
- background man, woman, man behind counter: PASS, hands hidden or tiny.

## D1v2-kitchen: FAIL
- son, viewer-left arm: FAIL. From one shoulder the arm splits at the elbow into two forearms: one goes to the phone, one goes down into the trouser pocket. Extra arm.
- son, hands on phone: two hands hold the phone (one from the split arm, one from the far arm), so three hands in total. Fix: remove the near (viewer-left) forearm and hand on the phone; it has no own shoulder. Keep the near hand in the pocket and the far hand on the phone.
- mother, raised hand with ladle: PASS, clean fist around the handle.
- mother, other hand with spoon: PASS, fist around the handle.

## D2-multiref-family: PASS
- father, clasped hands with watch: PASS, slightly soft but readable.
- mother, right hand on cup handle: PASS.
- mother, left hand under saucer: PASS.
- son, both hands on phone: PASS, fingers on the phone back, correct for reading the screen.

## E1-zimg-complex: PASS
- father, both hands on newspaper: PASS, fingers in front, grip reads.
- mother, both hands under tray: PASS.
- son, typing hand: PASS; other hand behind the laptop screen.

## E2-klein-complex: PASS
- father, both hands on newspaper: PASS.
- mother, both hands on tray: PASS, thumbs on top, fingers under.
- son, typing hand: PASS; other hand behind the laptop screen.

## F4-sourabh-expressions: PASS
- panel 4, hand scratching head: PASS, fingers in the hair, arm from the correct shoulder.
- panels 1 to 3: no hands.

## G3-zimg-anime-from-ref-35: MINOR (borderline, three soft hands on main characters)
- son, right hand (viewer-left): PASS, loose fist.
- son, left hand (viewer-right): MINOR, thin tapered stub, fingers barely formed.
- mother, hand under the cloth stack: MINOR, a skin smudge with no finger shape.
- mother, hand on the pink bag: MINOR, fingers mushy where they meet the bag.

## H2-zimg-adult-seed1: PASS
- son, both hands in pockets: PASS, wrists enter the pockets cleanly.

## H2-zimg-adult-seed2: PASS
- son, both hands in pockets: PASS.

## Count
PASS 12 (C1, C2, C3, C4, C5, C6, D2, E1, E2, F4, H2 seed1, H2 seed2)
MINOR 2 (B3, G3)
FAIL 5 (A1, A2, B1, B2, D1)
