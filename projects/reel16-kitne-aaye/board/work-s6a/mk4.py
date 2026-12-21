from mk2 import *
J.clear()
br="Edit image 1, a close crop of an anime film frame: a little girl asleep with a bat. This is the SECOND drawing of one calm breath: she has breathed IN. Keep the crop, her head, face, hair, ear, plait, ribbon, pillow, neck, both fists, the whole bat, both forearms, the man's hand and the ball, the bed, the people behind and all colours in EXACTLY the same place to the pixel. THE ONLY CHANGE: %s Everything else the same drawing, same folds, same dots, same line weight."
j('breath-1',['src-bat2.png'],br%"the top outline of her body rises a very little, about one and a half percent of the picture height at the highest place: the outline of her upper arm and shoulder, from the elbow to the collar, and the back edge of her nightsuit and the quilt over her hip stand slightly higher and rounder; the fold lines on that sleeve follow it."+FL)
j('breath-2',['src-bat2.png'],br%"her ribs and the quilt swell gently: the back outline of her nightsuit, her shoulder outline and the upper outline of the quilt over her hip lie a little higher and rounder (about 18 pixels of the 1254 at the middle, nothing at the ends), clearly but softly."+FL)
dump('j4.json',J)
