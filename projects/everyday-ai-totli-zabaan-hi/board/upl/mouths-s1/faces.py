"""Scene 1 mouth faces: boxes in ekonte panel px (x, y, W); crops are taken from the builder's plate
(build/up-clean if present, else build/up), so box.json is in that plate's pixel space."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
FACES = {  # panel: (x, y, W) in board/ekonte px
 'S1-05a': (48, 331, 128), 'S1-05b': (56, 323, 128), 'S1-05c': (48, 320, 128),
 'S1-06Ra': (83, 281, 120), 'S1-06Rb': (82, 285, 120),
 'S1-08a': (63, 371, 120), 'S1-08b': (53, 363, 120),
 'S1-13a': (285, 202, 150), 'S1-13b': (280, 230, 150),
 'S1-03a': (262, 203, 60), 'S1-06a': (221, 170, 88), 'S1-09b': (211, 239, 152),
 'S1-09M': (254, 190, 60), 'S1-11b': (305, 204, 56), 'S1-06b': (229, 160, 88),
}
def plate(p):
    for d in ('build/up-clean', 'build/up'):
        f = os.path.join(PROJ, d, p + '.png')
        if os.path.exists(f):
            return f
def factor(p):
    from PIL import Image
    return Image.open(plate(p)).size[0] / Image.open(os.path.join(PROJ, 'board/ekonte', p + '.png')).size[0]
