# shared edit list for film-FINAL / film-UNCUT (frames at 30 fps; S4-5 frames are render/e6-pic.mp4 frames, film old = 49.90 + f/30)
FAST2_S12 = [98, 282, 468]            # J2 = C17 frames there: son rushes past her bed -> her hand; her bai.. bai.. -> him; box knocked -> box on the floor
FIX_S45 = (958, 962)                  # S13 -> S14: E6's 3-frame dip put an 82 % dark frame at 960: frames 959..961 become a plain 3-frame dissolve 958 -> 962
# picture excisions in e6-pic: (name, A, B, dissolve frames) remove frames [A, B); audio removed at the same time with xf seconds equal power
CUTS_S45 = [('S01 night wide', 24, 39, 4, 0.08),
            ('MED button press 1 (hand5 and its click)', 290, 335, 4, 0.12),
            ('S11 silence tail', 784, 800, 3, 0.06),
            ('N5-03 settle on her door', 1606, 1625, 3, 0.08)]
# the dark dip S15 -> N5-01 (frames 1460..1482) runs at double speed: 23 frames -> 11, 0.4 s out; audio 0.4 s out inside the dip
DIP_S45 = dict(f0=1460, f1=1483, keep=list(range(1460, 1473, 2)) + list(range(1475, 1482, 2)), audio_t=98.58 - 49.9, xf=0.15)
