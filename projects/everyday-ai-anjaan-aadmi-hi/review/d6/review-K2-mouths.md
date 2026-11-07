# Check 1: K2-v2 vs K-v3

**Frame and room:** These mostly line up. The window, curtain, plant, bookshelf, lamp base, photo frame, cup, throw blanket and chair arms all sit in the same place (within about 1–2 px at composite scale). Things to fix or verify:
- **Legs (main fault):** In 1 his legs are side by side with the folded paper across the thighs. In 2 they are crossed, with the knee raised to about y≈1150 at full scale, copied from the old plate 3. This will pop during a 2–6 frame wipe, because the change happens below the wipe line.
- **Lamp shade:** It may be slightly narrower in 2 (left edge roughly 15 px further right at full scale). Run a pixel diff or A/B flip to confirm.
- **Hair height:** The top of the hair sits about 20 px lower at composite scale (about 55 px at full scale). That works if he ducks behind the paper. It is not an error, but you'll see a small dip.

**Hair:** Consistent with 1. It's the same dark, grey-streaked curly hair, in the same x-span, and not bald. ✔

**Art:** The hands and fingers look plausible (four fingers wrapped over the front edge, thumbs behind), but recheck the left hand's finger count at full size. The newspaper "text" is clean grey bars and blocks, with no garbled letterforms. ✔

**Verdict: FAIL (minor).** Fix the legs to match 1's uncrossed pose (minus the lap paper), then confirm the lamp. Everything else passes.

**Paper top edges (941×1672):**
- **In 2:** y ≈ 360 at the centre fold, about 370–380 at the corners.
- **In 1 (folded paper on lap):** y ≈ 1150 on the right side, sloping to about 1200 at the left.

# Check 2: K-v3 mouths

The moustache is identical across the plate and all four patches. The order is correct and all four shapes are distinct. No boxes, colour steps or double lines are visible.

- **mouth0: PASS.** Closed, with a soft lower-lip line and a slight polite smile, very close to the plate.
- **mouth1: PASS.** Slightly parted, as a thin dark line. Blends cleanly.
- **mouth2: PASS.** Open, showing teeth and tongue. The added shadow under the lip is natural.
- **mouth3: PASS.** Wide and clearly larger than mouth2. One note: the chin doesn't drop, so it reads a little stretched. A few px of jaw lowering would help if your patch area allows it.