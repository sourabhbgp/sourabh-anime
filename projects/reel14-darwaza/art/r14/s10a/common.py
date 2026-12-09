P = "projects/reel14-darwaza/"
REF = P + "board/frames/S0-mummy68-lost.png"
CHAR = ("The old woman is EXACTLY the character in image 1 (the approved character sheet): same face, same long thin face, "
        "same nose and thin lips, same small ear studs, same build, same thin white hair, same faded dusty-rose cotton saree "
        "with maroon border and maroon short-sleeved blouse; same anime cel style: clean dark outlines, flat colour, one or two "
        "shade tones, same line weight. About a week after a fall, her mind has gone (gentle dementia): lost, gentle, never "
        "comic, never frightening. ")
LOOK = ("Her neglected look, as image 1: the white bun has slipped low and loose at the nape and sags to one side, many loose "
        "thin white strands across the edge of her forehead and hanging down over her cheek, unbrushed (but no hair standing up "
        "in a wild halo); the pallu sliding off her LEFT shoulder; the blouse neckline pulled a little crooked; the same saree, "
        "creased. ")
AGE = ("AGE 68 to 72, as old as image 1 or older, NEVER smoother or younger: deep forehead lines, crow's feet, nasolabial "
       "folds, sagging cheeks and jowls, loose neck skin, brown age spots, bony veined hands; realistic eye size, small dull "
       "eye highlights. Under the eyes only soft warm-brown shading: no dark strokes, no red under or around the eyes, no red "
       "rims, no blush. Eyes dry: no tears, no wet shine. No bindi, no sindoor. Never a cackle, wild eyes, a scary grin, bared "
       "teeth, drool. ")
def BRUISE(side):
    return ("THE BRUISE, exactly as image 1: on HER LEFT forehead just above HER LEFT eyebrow (" + side + "): a healing bruise "
            "the size of a large coin, purple-brown centre, yellow-green edges, a small dark dried scab in the middle; flat, no "
            "blood, no bandage, no hair covering it; clearly visible even when the picture is small. ")
def LAYOUT(what):
    return ("Image 2 is the SHOT: keep its camera, framing, " + what + ", light, colours and composition exactly. The flat grey "
            "oval in image 2 is only a placeholder that marks where her head is: it is not a thing in the picture; draw her "
            "head there at the same size. Redraw her whole figure from scratch from image 1 (face, hair, clothes), never copy "
            "her clothes or tidy pallu from image 2. ")
END = ("Same anime style as image 1 and image 2. Vertical 9:16 frame. No text, no labels, no logos, no watermark, no borders.")
