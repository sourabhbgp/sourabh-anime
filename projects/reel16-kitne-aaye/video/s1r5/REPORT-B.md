# Builder B, stage 2: his hands on the bat (self-check only, a fresh checker has not looked)
Files: `S1-04-r5.mp4` (495 to 566, 72 frames), `S1-05-r5.mp4` (567 to 615, 49 frames), 1080x1920, 30 fps, silent. `strip-B.jpg` = the film order; `workB/stills-sheet.png` = states and hands.
Checker's list: A1 far sleeve band is back in `slip`. A2 new `S1-05-slip2`. B1 almirah slivers are wall. B2 one line on the handle down to the fist. C left.
**Different from the order:** slip2 stands 585 and 586, and 587 is one more drawing, lower (`slip3`). slip2 came out at y 961, not 980, so the last step would have been 99 px. Now the hand goes 905, 961, 1025, 1060 (941 still). Without it: remove `(587,'slip3')` in `workB/shots.py`.
Also fixed, not on the list: table and wall behind his back and Papa's hem changed with each drawing in 05; the rug lost its weave round the toe in `stand`. Both now come from the plate.
Proof before compression: 588 to 615 equal r4 558 to 585 (difference 0). 495 to 587 equal r4 + 30 outside one fixed area round bat, arms and shirt (0 pixels); push at the bottom edge.
Inside that area, looked at pair by pair: room, faces and collar stand still; bat, hands, arms, sleeves and shirt folds change. The sister's hand leaves the blade at 537 (r4: 552), as planned.
Bat length in the five 04 pictures measured: 838 to 843 px (0.6 %). No frozen frame.
At 360 px, as frames in order, not as running video: taken, stood up, lifted, Papa's hand, both hold it, he lets go. All six read.
Weak: 1. Shirt folds change at 537, 540, 543, 561 and at 582, 585, 587, 588. 2. `take1` already touches the handle, so "about to take it" is short. 3. The turn 536 to 543 is fast: three drawings on threes.
4. 566 to 567: the bat's shoulders go from square to sloped, as in r4. 5. Thin gap in the ink of his far shoulder at 578 to 584, as in r4.
Rebuild, from the project root with `.venv-parler`: `final.py` (in workB), `publish.py`, `shots.py 04|05 write`; proofs `prove.py`, `after.py`.
