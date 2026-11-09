"""Reel eight, Scene 1 EMOTION TEST (2026-11-03): render/s1-test-emotion.mp4, its own HyperFrames project video-s1test/
(v2 in video/ stays intact).

Sourabh on v2: "too fast, no emotion... not focusing on the face... like in a train". Fix (Opus + Codex reviews): the
picture is planned by HER reactions, not by who speaks. He gets short shots, she gets long ones. No dive; her face from
frame 0. Audio: audio-s1-test/mix-S1T.wav (same takes, gaps inserted, room only, no music).

Run from the repo root:
  lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/make_hf_s1test.py A|B [--mid]
then: cd projects/everyday-ai-totli-zabaan-hi/video-s1test-A (or -B) && npx --yes hyperframes@0.8.78 lint
      npx --yes hyperframes@0.8.78 render --quality high --output ../render/s1-test-A.mp4 (or s1-test-B.mp4)
or all of it (audio, both pictures, both renders, QA): bash projects/everyday-ai-totli-zabaan-hi/build/s1test_all.sh
A = the coordinator's brief (SHOTS_A). B = the same audio re-timing cut by docs/research/camera-and-cutting.md
(SHOTS_B, RULES_B).
--mid writes crossfade midpoint stills (build/s1test-mid/) to check for double hands.
"""
import json, os, shutil, sys
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import render_s1s3 as R

PRJ = R.PRJ
VAR = next((x for x in sys.argv[1:] if x in ('A', 'B', 'A2', 'B2', 'C', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8', 'C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17')), 'B2')
PASS2 = VAR.endswith('2') or VAR.startswith('C')
VID = os.path.join(PRJ, f'video-s1test-{VAR}')
IMG = os.path.join(VID, 'assets/img'); AUD = os.path.join(VID, 'assets/audio')
CLEAN = os.path.join(HERE, 'up-clean')
WAV = os.path.join(PRJ, f'audio-s1-test/mix-S1S2{VAR}M8-final.wav' if VAR in ('C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17') else f'audio-s1-test/mix-S1T{VAR}M8-final.wav' if VAR in ('C7', 'C8', 'C9') else f'audio-s1-test/mix-S1T{VAR}.wav')
SID = 's1test'
FPS = 30
DUR = {'A': 30.25, 'B': 33.00, 'A2': 32.50, 'B2': 32.50, 'C': 33.90, 'C2': 34.85, 'C3': 35.30, 'C4': 37.70, 'C5': 35.90, 'C6': 33.25, 'C7': 35.30, 'C8': 37.50, 'C9': 38.50, 'C10': 52.90, 'C11': 54.10, 'C12': 53.90, 'C13': 56.67, 'C14': 51.00, 'C15': 49.90, 'C16': 69.25, 'C17': 83.70}[VAR]
GRADE_END = {'A': 28.6, 'B': 30.5, 'A2': 30.5, 'B2': 30.5, 'C': 31.9, 'C2': 32.85, 'C3': 33.30, 'C4': 35.70, 'C5': 34.10, 'C6': 31.45, 'C7': 33.50, 'C8': 35.70, 'C9': 36.70, 'C10': 36.70, 'C11': 36.70, 'C12': 36.70, 'C13': 37.70, 'C14': 37.70, 'C15': 37.70, 'C16': 37.70, 'C17': 37.70}[VAR]     # the dim and cool settles on the half smile
K = 4.0 / 3.0                                  # assets at 1440x2560
DOOR = {'C': 25.35, 'C2': 26.30, 'C3': 26.75, 'C4': 29.15, 'C5': 29.15, 'C6': 26.50, 'C7': 28.55, 'C8': 29.15, 'C9': 30.15, 'C10': 30.15, 'C11': 30.15, 'C12': 30.15, 'C13': 30.15, 'C14': 30.15, 'C15': 30.15, 'C16': 30.15, 'C17': 30.15}.get(VAR) or (23.95 if PASS2 else 23.45)               # the door creak: the grade starts to dim and cool here
LIP = os.path.join(PRJ, 'video-lip', 'mouths')

# ---------------------------------------------------------------- shots (mix seconds of mix-S1T.wav)
# name, registration cut (v1 CUTS), start, [(panel, land s, crossfade s)], crop (x cover), look (x, y of the ref panel,
# 0..1), z0, z1, move end (None = whole shot), join in ('cut' or 'diss'), beat
# Built on docs/research/camera-and-cutting.md "Rules for our reels" (Sourabh, 2026-11-03): camera still except two
# slow pushes on a realisation (her shame, the half smile); cut on a new thought; straight cuts (continuous time);
# lengths varied, quick before the hurt, then two long holds; 4 setups reused.
DISS = 0.33 if VAR in ('C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17') else 0.17          # C10: Scene 2's pose changes between shots (10 frames); else unused, every join is a straight cut
SHOTS_A = [   # version A: the coordinator's original brief (gentle push on every shot). Joins: straight cuts (the brief's
              # other option): 0.17 s dissolves were built first and their midpoints laid a plate over her face (QA)
    ('A', 'S1-06R', 0.00, [('S1-06Ra', 0, 0)], 1.30, (0.36, 0.40), 1.00, 1.04, None, 'cut',
     'her face, his earbud and phone: line 1 (Khana kyun nahi...)'),
    ('B', 'S1-04', 2.80, [('S1-04b', 0, 0), ('S1-04c', 3.55, 0.0)], 1.06, (0.45, 0.55),
     1.00, 1.03, None, 'cut', 'her weak push (scrape 3.10) and the pat beside her (3.55, cut on the pat)'),
    ('C', 'S1-05', 4.05, [('S1-05b', 0, 0)], 1.18, (0.36, 0.42), 1.00, 1.04, None, 'cut',
     'her try: Be.. be.. bai.. bai.. (pat 2 at 6.05 on her hand)'),
    ('D', 'S1-05', 7.75, [('S1-05c', 0, 0)], 1.60, (0.31, 0.40), 1.00, 1.03, None, 'cut',
     'closer on her face: Ab kya chahiye aapko? Kya be-be...'),
    ('E', 'S1-06R', 9.95, [('S1-06Rb', 0, 0)], 1.22, (0.40, 0.44), 1.00, 1.04, None, 'cut',
     'her face, her open hand toward him: kya bol rahi ho? Kuch samajh nahi aa raha!'),
    ('F', 'S1-07', 11.20, [('S1-07a', 0, 0)], 1.06, (0.45, 0.50), 1.00, 1.04, None, 'cut',
     'her reach, the knock (12.13)'),
    ('G', 'S1-07F', 12.41, [('S1-07Fa', 0, 0), ('S1-07Fb', 12.75, 0.0)], 1.00, (0.5, 0.5), 1.00, 1.04, None, 'cut',
     'THE HIT (12.41, hard cut): box lands, tablets at his feet (07Fb cut on the bounce 12.75)'),
    ('H', 'S1-08', 13.50, [('S1-08a', 0, 0)], 1.70, (0.30, 0.36), 1.00, 1.04, None, 'cut',
     'her shame, close: 3.3 s of room only, then Haan bhai, aa raha hoon (16.80)'),
    ('I', 'S1-08', 18.15, [('S1-08b', 0, 0)], 1.30, (0.36, 0.40), 1.00, 1.02, None, 'cut',
     'she looks up at him: Yahan toh roz ka yahi hai (18.23)'),
    ('J', 'S1-10', 19.35, [('S1-10c', 0, 0)], 1.04, (0.5, 0.5), 1.00, 1.05, None, 'cut',
     'the button in her palm (19.67), her fingers hold his finger (2.05 s): Kuch chahiye toh ye button dabao'),
    ('J2', 'S1-10', 21.40, [('S1-10e', 0, 0)], 1.30, (0.48, 0.62), 1.00, 1.03, None, 'cut',
     'released: her empty hand round the button, cut in closer: Nurse didi aa jayengi'),
    ('K', 'S1-11', 23.20, [('S1-11c', 0, 0)], 1.00, (0.5, 0.5), 1.05, 1.00, None, 'cut',
     'he goes, the door creaks (23.45); her back, the button in her hand'),
    ('L', 'S1-12', 24.45, [('S1-12b', 0, 0)], 1.04, (0.45, 0.45), 1.00, 1.04, None, 'cut',
     'alone: she pats the empty bed (24.95, 25.37, 25.80)'),
    ('M', 'S1-13', 26.35, [('S1-13a', 0, 0)], 1.75, (0.42, 0.27), 1.00, 1.04, None, 'cut',
     'her waiting look toward the door (room only)'),
    ('N', 'S1-13', 28.10, [('S1-13b', 0, 0)], 2.50, (0.33, 0.17), 1.00, 1.02, 29.30, 'cut',
     'cut in: the half smile, closer on her face and the empty mattress; a small push, then it settles'),
]
SHOTS_B = [
    ('A', 'S1-06R', 0.00, [('S1-06Ra', 0, 0)], 1.30, (0.36, 0.40), 1.00, 1.00, None, 'cut',
     'her face, his earbud and phone: line 1 (Khana kyun nahi...)'),
    ('B', 'S1-04', 2.80, [('S1-04b', 0, 0), ('S1-04c', 3.55, 0.0)], 1.06, (0.45, 0.55),
     1.00, 1.00, None, 'cut', 'her weak push (scrape 3.10) and the pat beside her (3.55, cut on the pat)'),
    ('C', 'S1-05', 4.05, [('S1-05b', 0, 0)], 1.18, (0.36, 0.42), 1.00, 1.00, None, 'cut',
     'her try: Be.. be.. bai.. bai.. (pat 2 at 6.05 on her hand)'),
    ('D0', 'S1-06', 7.75, [('S1-06a', 0, 0)], 1.35, (0.55, 0.32), 1.00, 1.00, None, 'cut',
     'him, for the first words only: Ab kya chahiye aapko?'),
    ('D', 'S1-05', 9.00, [('S1-05c', 0, 0)], 1.60, (0.31, 0.40), 1.00, 1.00, None, 'cut',
     'her face while his line goes on (L-cut): Kya be-be, kya bol rahi ho? Kuch samajh nahi aa raha!'),
    ('F', 'S1-07', 11.20, [('S1-07a', 0, 0)], 1.06, (0.45, 0.50), 1.00, 1.00, None, 'cut',
     'her reach, the knock (12.13)'),
    ('G', 'S1-07F', 12.41, [('S1-07Fa', 0, 0), ('S1-07Fb', 12.75, 0.0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'THE HIT (12.41, hard cut): box lands, tablets at his feet (07Fb cut on the bounce 12.75)'),
    ('H', 'S1-08', 13.50, [('S1-08a', 0, 0)], 1.70, (0.30, 0.36), 1.00, 1.03, None, 'cut',
     'LONG HOLD: her shame; 3.3 s of room only (the ma), then his whole phone line over her face'),
    ('J', 'S1-10', 19.35, [('S1-10c', 0, 0)], 1.04, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'the button in her palm (19.67), her fingers hold his finger (2.05 s): Kuch chahiye toh ye button dabao'),
    ('J2', 'S1-10', 21.40, [('S1-10e', 0, 0)], 1.30, (0.48, 0.62), 1.00, 1.00, None, 'cut',
     'released: her empty hand round the button, cut in closer: Nurse didi aa jayengi'),
    ('K', 'S1-11', 23.20, [('S1-11c', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'he goes, the door creaks (23.45); her back, the button in her hand'),
    ('L', 'S1-12', 24.45, [('S1-12b', 0, 0)], 1.04, (0.45, 0.45), 1.00, 1.00, None, 'cut',
     'alone: she pats the empty bed (24.95, 25.37, 25.80)'),
    ('M', 'S1-13', 26.35, [('S1-13a', 0, 0)], 1.90, (0.42, 0.25), 1.00, 1.00, None, 'cut',
     'her waiting look toward the door (room only, still)'),
    ('N', 'S1-13', 28.35, [('S1-13b', 0, 0)], 2.50, (0.33, 0.17), 1.00, 1.03, 31.85, 'cut',
     'cut in: the half smile (a 10 f crossfade from 13a showed two faces, so a cut); one slow push, then still'),
]
RULES_B = {   # which research rule each shot follows (docs/research/camera-and-cutting.md, Rules for our reels)
    'A': '11 hook: conflict in the first 3 s; 5 his line over her face; 8 camera still',
    'B': '3 hook beat 1 to 1.5 s; 2 new thought (her action); 10 straight cut',
    'C': '3 emotional dialogue 3 to 5 s; 8 still',
    'D0': '5 show him for the first words; 6 his single (setup 3)',
    'D': '5 L-cut: cut to her while he is still talking, the mimicry lands on her face; 3 plain talk 2.2 s',
    'F': '4 quick before the hurt; 6 insert setup',
    'G': '4 quick before the hurt; 10 hard cut on the hit',
    'H': '3 long hold 6 s; 9 ma 3.3 s, no line; 5 his line over her face; 8 move 1 of 2 (shame), 3 % over 5.9 s',
    'J': '2 new thought (the hand beat); 3 plain talk 2 s; 6 insert setup',
    'J2': '2 new thought (released); 10 straight cut in',
    'K': '6 the one unseen angle (her back) saved for his exit',
    'L': '6 insert setup reused; 8 still; room only',
    'M': '3 plain beat 2 s; 6 the top shot (the small wide, setup 4); 8 still',
    'N': '3 emotional hold 4.65 s; 7 the one close-up spent at the peak; 8 move 2 of 2 (realisation), 3 % over 3.5 s, then still',
}

# ---------------------------------------------------------------- pass 2 (2026-11-04): Opus + Codex reviews, same story
# and audio fixes in both; A2 keeps a gentle push on every shot, B2 keeps the still camera (plus A's push on frame 0).
# Audio (cues-S1TA2/B2): his first word 0.15; 1.4 s room after the hit, 1.0 s after "roz ka yahi hai"; door 23.95;
# pats 28.00, 28.42, 28.85; room runs on at the end.
def _p2(push):
    """the pass-2 cut; push=True gives A2's push on every shot"""
    def z(a, b):
        return (1.00, b) if push else (1.00, 1.00)
    return [
        ('A', 'S1-06R', 0.00, [('S1-06Ra', 0, 0)], 1.45, (0.45, 0.52), 1.00, 1.04, None, 'cut',
         'frame 0: her searching eyes on him, his phone lit in the foreground; line 1 from 0.15'),
        ('B', 'S1-04', 2.60, [('S1-04b', 0, 0), ('S1-04c', 3.55, 0.0)], 1.06, (0.45, 0.55), *z(1.00, 1.03), None, 'cut',
         'sit with me: her push (3.10), then her hand pats the bed (3.55) and stays while she says Be.. be..'),
        ('C', 'S1-05', 5.15, [('S1-05b', 0, 0)], 1.35, (0.43, 0.50), *z(1.00, 1.03), None, 'cut',
         'her try, closer (eyes, mouth, reaching arm), cut on the first bai (5.19); lip flap; pat 2 at 6.05'),
        ('D0', 'S1-06', 7.75, [('S1-06a', 0, 0)], 1.35, (0.55, 0.32), *z(1.00, 1.03), None, 'cut',
         'him, the first words only: Ab kya chahiye aapko?'),
        ('D', 'S1-05', 9.00, [('S1-05c', 0, 0)], 1.60, (0.31, 0.40), *z(1.00, 1.03), None, 'cut',
         'back to her before the mimicry: Kya be-be, kya bol rahi ho? Kuch samajh nahi aa raha!'),
        ('F', 'S1-07', 11.20, [('S1-07a', 0, 0)], 1.06, (0.45, 0.50), *z(1.00, 1.04), None, 'cut',
         'her reach, the knock (12.13)'),
        ('G', 'S1-07F', 12.41, [('S1-07Fa', 0, 0), ('S1-07Fb', 12.75, 0.0)], 1.00, (0.5, 0.5), *z(1.00, 1.04), None, 'cut',
         'THE HIT (hard cut), the bounce cut at 12.75'),
        ('H', 'S1-08', 13.50, [('S1-08a', 0, 0)], 1.70, (0.30, 0.36), 1.00, (1.04 if push else 1.025),
         (None if push else 19.35), 'cut',
         'ONE HOLD: her shame, 1.95 s room, his whole phone call (15.80 to 18.32) on her bowed face, then 1 s room'),
        ('J', 'S1-10', 19.35, [('S1-10c', 0, 0)], 1.04, (0.5, 0.5), *z(1.00, 1.04), None, 'cut',
         'her fingers stay round his finger through his whole line (button 19.67, line 19.86 to 22.36)'),
        ('J2', 'S1-10', 22.50, [('S1-10e', 0, 0)], 1.30, (0.48, 0.62), *z(1.00, 1.02), None, 'cut',
         'released in the silence: her empty hand round the button'),
        ('K', 'S1-11', 23.70, [('S1-11c', 0, 0)], 1.00, (0.5, 0.5), (1.04 if push else 1.00), 1.00, None, 'cut',
         'let him leave: he opens the door (creak 23.95) and goes; her back, the button in her hand'),
        ('M', 'S1-13', 25.90, [('S1-13a', 0, 0)], 2.20, (0.30, 0.15), *z(1.00, 1.03), None, 'cut',
         'her look after him (room only)'),
        ('L', 'S1-12', 27.70, [('S1-12b', 0, 0)], 1.04, (0.45, 0.45), *z(1.00, 1.03), None, 'cut',
         'she pats the empty place (28.00, 28.42, 28.85)'),
        ('N', 'S1-13', 29.50, [('S1-13b', 0, 0)], 1.55, (0.45, 0.28), *z(1.00, 1.02), None, 'cut',
         'the half smile, 3 s, still: her face, her hand with the button and the patted place; room runs on'),
    ]
RULES_B2 = {
    'A': '11 hook: her eyes and his phone in frame 0; 5 his line over her face; the one push outside the realisations (frame 0 was the weakest still)',
    'B': '2 new thought (the invitation); 3 the pat held 2.55 s so "sit with me" reads; 10 straight cut on the pat',
    'C': '3 emotional dialogue 2.6 s; cut on her first bai; lip flap',
    'D0': '5 show him for the first words; 6 his single',
    'D': '5 L-cut, the mimicry lands on her face',
    'F': '4 quick before the hurt; 6 insert',
    'G': '4 quick before the hurt; 10 hard cut',
    'H': '3 long hold 5.85 s; 9 ma (1.95 s after the hit, 1 s after his line); 5 his line over her face; 8 the realisation push, 2.5 %, begins on "Yahan toh roz ka yahi hai" (18.23) and settles in the silence',
    'J': '2 new thought (her grip); 3 3.15 s hold through his whole line',
    'J2': '2 new thought (released), in silence; 10 straight cut in',
    'K': '6 the unseen angle (her back) for his exit; 3 2.2 s, he is let to leave',
    'M': '9 a second ma: her look after him, room only; 6 the top shot',
    'L': '6 insert reused; 8 still',
    'N': '3 emotional hold 3 s, still; 7 the peak at a medium (hand and patted place in frame), not a face fill',
}
SHOTS_A2 = _p2(True)
SHOTS_B2 = _p2(False)

# ---------------------------------------------------------------- version C (2026-11-04): Sourabh on A2/B2: "we completely
# removed the focus from the son when he is speaking... start from the son speaking, then slowly turn the camera towards
# the mom" and "the frame is too big". Every plate at its DRAWN framing (crop 1.00; the two leg/hand inserts 1.06 as
# before); each of Beta's lines starts on him and the camera travels to her in one eased move inside a small zoom
# (1.20 to 1.25, the least that gives room to travel; the ekonte panels are already 9:16). Audio: cues-S1TC.json (pass 2
# plus 0.6 s after line 1 and 0.8 s after line 2 for the landings).
SHOTS_C = [
    ('A', 'S1-03', 0.00, [('S1-03a', 0, 0)], 1.00, (0.5, 0.5), 1.25, 1.25, None, 'cut',
     'line 1 on him (standing, phone, earbud), the camera travels down-left to her in bed (both in frame at the end)'),
    ('B', 'S1-04', 3.25, [('S1-04b', 0, 0), ('S1-04c', 4.15, 0.0)], 1.06, (0.45, 0.55), 1.00, 1.00, None, 'cut',
     'sit with me: her push (scrape 3.70), her hand pats the bed (4.15, cut on the pat) and stays under Be.. be..'),
    ('C', 'S1-05', 5.75, [('S1-05b', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'her try at drawn framing, cut on her first bai (5.78); lip flap; pat 2 at 6.65'),
    ('D', 'S1-06R', 8.45, [('S1-06Rb', 0, 0)], 1.00, (0.5, 0.5), 1.20, 1.20, None, 'cut',
     'line 2 starts on him (his head, earbud and lit phone, over his shoulder), travels left to her face for the '
     'mimicry, holds her through Kuch samajh nahi aa raha'),
    ('F', 'S1-07', 12.60, [('S1-07a', 0, 0)], 1.06, (0.45, 0.50), 1.00, 1.00, None, 'cut',
     'her reach (rustle 13.28), the knock (13.53)'),
    ('G', 'S1-07F', 13.81, [('S1-07Fa', 0, 0), ('S1-07Fb', 14.15, 0.0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'THE HIT (hard cut 13.81), the bounce cut at 14.15'),
    ('H', 'S1-08', 14.90, [('S1-08a', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'her shame at drawn framing, still: room only until his phone line'),
    ('I', 'S1-09', 17.20, [('S1-09M', 0, 0)], 1.00, (0.5, 0.5), 1.20, 1.20, None, 'cut',
     'line 3 on him (phone call, earbud, button held out), the camera travels down-left to her'),
    ('I2', 'S1-08', 19.55, [('S1-08b', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'cut to her on the same side on "yahi hai": her glance, 1 s of room after the line'),
    ('J', 'S1-10', 20.75, [('S1-10c', 0, 0)], 1.00, (0.5, 0.5), 1.20, 1.20, None, 'cut',
     'line 4 starts on his arm (top right), tilts down to her fingers round his finger, held through the line'),
    ('J2', 'S1-10', 23.90, [('S1-10e', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'released in the silence: her empty hand round the button'),
    ('K', 'S1-11', 25.10, [('S1-11c', 0, 0)], 1.00, (0.5, 0.5), 1.04, 1.00, None, 'cut',
     'he opens the door (creak 25.35) and goes; her back, the button in her hand; slow pull'),
    ('M', 'S1-13', 27.30, [('S1-13a', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'her look after him (room only), the top shot at drawn framing'),
    ('L', 'S1-12', 29.10, [('S1-12b', 0, 0)], 1.04, (0.45, 0.45), 1.00, 1.00, None, 'cut',
     'she pats the empty place (29.40, 29.82, 30.25)'),
    ('N', 'S1-13', 30.90, [('S1-13b', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'the half smile, 3 s, still, drawn framing; room runs on into Scene 2'),
]
# the travels: shot -> (zoom, look at start, look at end (panel fractions, the point put at frame centre; clamped to the
# plate), move start s, move end s). Eased power2.inOut, one continuous move each.
CAM_C = {
    'A': (1.25, (0.60, 0.40), (0.40, 0.55), 0.45, 2.75),   # him -> her; lands as "Dawai bhi khaani hai" ends (2.43)
    'D': (1.20, (0.60, 0.50), (0.40, 0.45), 8.60, 11.40),  # his earbud/phone -> her face, landing on "kya bol rahi ho?"
    'I': (1.20, (0.60, 0.40), (0.40, 0.55), 17.35, 19.40), # him -> her, landing on "Yahan toh roz ka yahi hai"
    'J': (1.20, (0.60, 0.40), (0.40, 0.58), 21.20, 23.10), # his arm -> her grip, landing on "Nurse didi"
}
# C2 (2026-11-04, Sourabh: "the plate push is not conveyed"): the tray insert now shows it: 04a (her hand on the rim)
# 0.95 s, a hard cut to 04b (the plate moved, wiggle marks painted out) ON the scrape (4.20), 0.9 s, then 04c (the pat,
# 5.10) under "Be.. be..". Audio cues-S1TC2.json = C + 0.5 s before the scrape + 0.45 s after it; everything after +0.95 s.
def _c2():
    out = []
    for sh in SHOTS_C:
        name = sh[0]
        if name == 'A':
            out.append(sh); continue
        if name == 'B':
            out.append(('B', 'S1-04', 3.25, [('S1-04a', 0, 0), ('S1-04b', 4.20, 0.0), ('S1-04c', 5.10, 0.0)], 1.06,
                        (0.45, 0.55), 1.00, 1.00, None, 'cut',
                        'the push: her hand on the plate rim (0.95 s), cut ON the scrape (4.20) to the moved plate (0.9 s), '
                        'cut on the pat (5.10) to her hand on the bed, held under Be.. be..'))
            continue
        t = round(sh[2] + 0.95, 2)
        panels = [(p, round(l + 0.95, 2) if l else 0, x) for p, l, x in sh[3]]
        beat = sh[10]
        for a, b in (('5.78', '6.73'), ('6.65', '7.60'), ('13.28', '14.23'), ('13.53', '14.48'), ('13.81', '14.76'),
                     ('14.15', '15.10'), ('21.07', '22.02'), ('25.35', '26.30'), ('29.40, 29.82, 30.25', '30.35, 30.77, 31.20')):
            beat = beat.replace(a, b)
        out.append((name, sh[1], t, panels) + sh[4:10] + (beat,))
    return out
SHOTS_C2 = _c2()
CAM_C2 = {k: (z, l0, l1, (t0 + 0.95) if k != 'A' else t0, (t1 + 0.95) if k != 'A' else t1)
          for k, (z, l0, l1, t0, t1) in CAM_C.items()}
RULES_C = {
    'A': 'Sourabh: start on the son speaking, then slowly turn to the mom; one eased travel, 1.25 (least zoom with room)',
    'D': 'same grammar; fallback over his shoulder (his face is not drawn in any plate with hers): needs a new drawing',
    'H': 'her shame long and still at drawn framing',
    'I': 'same grammar, the only post-hit two-person plate',
    'I2': 'cut to her on the same side for the reaction (her face in 09M is too small to read)',
    'J': 'same grammar in hands (fallback: his face is not in the plate): needs a new drawing',
    'K': 'extra move 1 of 1: the slow pull as he leaves',
    'N': 'the half smile at drawn framing, still',
}
# lip flap: (panel) -> take file, its mix onset (speech onset, as placed by the mixer), states file; only where the
# speaker's face is on screen. Her listening faces keep the drawn lips.
MOUTH_LINES = {
    'S1-09q': ('media/voice/hook-v3/picks/beta-3-haan-bhai-D1.wav', 19.60, 'beta-3-haan-bhai-D1'),   # C4 only
    'S1-05b': ('media/voice/hook-v3/picks/mummy-W62c-be-P2d-bai.wav', 4.00, 'mummy-W62c-be-P2d-bai'),
    'S1-06a': ('media/voice/hook-v3/picks/beta-2-ab-kya-D1.wav', 7.85, 'beta-2-ab-kya-D1'),
}
STATE_NAMES = {0: 'closed', 1: 'slight', 2: 'round', 3: 'open'}
# C3 (2026-11-04, round 20 drawings; Sourabh: "the medicine falling by mistake while she tries to tell him to sit is not
# conveyed", and Beta should LOOK at the fall, irritated, before "Haan bhai"): after line 2 lands on her, the knock is a
# played in-between sequence (S1-07f1..f8, build/fall/assemble_fall.py: her hand slides to the box, hits it, it tips off
# the tray edge; on twos, eased, 0.76 s; knock on contact, rattle as it tips), hard cut to the floor hit on the land
# (S1-07F), her startled face (S1-07c), his irritated look at the mess (S1-09r, still, room only), then line 3 starts on
# him (S1-09M, back on his phone: S1-09r has both but he is 0.76 of the frame height, so no travel there) and travels to
# her; her shame hold (S1-08a) through "Yahan toh roz ka yahi hai" and the 1 s room. Audio cues-S1TC3.json = C2 + 0.2 s
# between the knock and the land + 0.25 s after the hit; everything from line 3 on +0.45 s.
FALL = [('S1-07f1', 0), ('S1-07f2', 14.20), ('S1-07f3', 14.33), ('S1-07f4', 14.46), ('S1-07f5', 14.56),
        ('S1-07f6', 14.66), ('S1-07f7', 14.76), ('S1-07f8', 14.86)]
def _c3():
    by = {sh[0]: sh for sh in SHOTS_C2}
    out = [by['A'], by['B'], by['C'], by['D']]
    out.append(('F', 'S1-07f', 13.55, [(p, t, 0.0) for p, t in FALL], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
                'the knock, drawn: her hand slides beside the box (rustle 14.23), hits it (knock 14.48), the box tips off '
                'the tray edge (rattle 14.57); on twos, 14.20 to 14.96'))
    out.append(('G', 'S1-07F', 14.96, [('S1-07Fa', 0, 0), ('S1-07Fb', 15.30, 0.0)], 1.00, (0.5, 0.5), 1.00, 1.00, None,
                'cut', 'THE HIT (hard cut on the land 14.96), the bounce cut at 15.30'))
    out.append(('G2', 'S1-07c', 16.05, [('S1-07c', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
                'her startled, then embarrassed face (over his shoulder), room only'))
    out.append(('G3', 'S1-09r', 17.30, [('S1-09r', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
                'he looks down at the box and the tablets by his sneakers, irritated (not angry); she, ashamed, on the left; '
                'room only, 1.3 s'))
    out.append(('I', 'S1-09', 18.60, [('S1-09M', 0, 0)], 1.00, (0.5, 0.5), 1.20, 1.20, None, 'cut',
                'line 3 starts on him, back on his phone (Haan bhai, aa raha hoon!), the camera travels down-left to her'))
    out.append(('H', 'S1-08', 19.95, [('S1-08a', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
                'her shame, still: "Yahan toh roz ka yahi hai" over her bowed face, then 1 s of room'))
    for sh in SHOTS_C2:
        if sh[0] in ('J', 'J2', 'K', 'M', 'L', 'N'):
            panels = [(p, round(l + 0.45, 2) if l else 0, x) for p, l, x in sh[3]]
            beat = sh[10]
            for a, b in (('22.02', '22.47'), ('26.30', '26.75'), ('30.35, 30.77, 31.20', '30.80, 31.22, 31.65')):
                beat = beat.replace(a, b)
            out.append((sh[0], sh[1], round(sh[2] + 0.45, 2), panels) + sh[4:10] + (beat,))
    return out
SHOTS_C3 = _c3()
CAM_C3 = {'A': CAM_C2['A'], 'D': CAM_C2['D'], 'I': (1.20, (0.60, 0.40), (0.40, 0.55), 18.75, 19.85),
          'J': (1.20, (0.60, 0.40), (0.40, 0.58), round(CAM_C2['J'][3] + 0.45, 2), round(CAM_C2['J'][4] + 0.45, 2))}
RULES_C3 = {'F': 'the fall as played in-betweens (reel-art method), on twos', 'G2': 'her reaction to the hit',
            'G3': 'his look first (Sourabh), still: S1-09r is a full-figure plate, 0.76 of the height (FAILS the half rule)',
            'I': 'line 3 starts on him, travel to her (09M passes the size rule)', 'H': 'her shame hold as in C2'}
# C4 (2026-11-04, round 20b; Sourabh on C3's S1-09r: "after it falls, give some time, focus and a little zoom on the
# boy's face, make him a little angry, and then he looks at mom and says Haan bhai, aa raha hoon"): after her startled
# face, S1-09g (he glares down at the box, a little angry) holds 1.8 s, room only, with a slow eased push toward his face
# (1.00 to 1.30, Sourabh's own ask); a cut to S1-09q (same frame, he looks toward her) at the same framing; "Haan bhai,
# aa raha hoon!" on his face with lip flap (video-lip/mouths/S1-09q, build/fall/make_beta_look.py); on "Yahan toh roz
# ka yahi hai" the camera travels from him to her on the same plate; then her shame hold (S1-08a). Audio cues-S1TC4.json
# = C3 + 1.0 s before line 3 + 0.8 s more room after it; from line 3 on +1.0 s, from the button on +1.8 s.
def _c4():
    by = {sh[0]: sh for sh in SHOTS_C3}
    out = [by[k] for k in ('A', 'B', 'C', 'D', 'F', 'G', 'G2')]
    out.append(('G3', 'S1-09g', 17.30, [('S1-09g', 0, 0)], 1.00, (0.5, 0.5), 1.30, 1.30, None, 'cut',
                'after the fall: he glares down at the box and the tablets, a little angry; room only; a slow push to his face'))
    out.append(('G4', 'S1-09q', 19.10, [('S1-09q', 0, 0)], 1.00, (0.5, 0.5), 1.30, 1.30, None, 'cut',
                'he looks toward her (cut, same framing); "Haan bhai, aa raha hoon!" on his face (flap); on "Yahan toh roz '
                'ka yahi hai" the camera travels to her'))
    out.append(('H', 'S1-08', 22.45, [('S1-08a', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
                'her shame, still, in the room after his line'))
    # the button and the grip through line 4 (S1-10c, the C3 tilt), then the finger release as drawn in-betweens in the
    # silence after "Nurse didi aa jayengi" (build/fall/make_release.py: S1-10r2..r8 on the S1-10c plate, eased holds of
    # 8 to 6 frames, 27.05 to 28.45, slow and absent-minded), her fingers curled on the empty air, held to the door cut
    RELEASE = [('S1-10c', 0), ('S1-10r2', 27.05), ('S1-10r3', 27.32), ('S1-10r4', 27.55), ('S1-10r5', 27.75),
               ('S1-10r6', 27.95), ('S1-10r7', 28.18), ('S1-10r8', 28.45)]
    out.append(('J', 'S1-10', 23.95, [(p, t, 0.0) for p, t in RELEASE], 1.00, (0.5, 0.5), 1.20, 1.20, None, 'cut',
                'her fingers round his finger through his whole line (button 24.27), then he slides it out in the silence '
                '(drawn release 27.05 to 28.45); her fingers stay curled on the air above the button'))
    for sh in SHOTS_C3:
        if sh[0] in ('K', 'M', 'L', 'N'):
            panels = [(p, round(l + 2.4, 2) if l else 0, x) for p, l, x in sh[3]]
            beat = sh[10]
            for a, b in (('26.75', '29.15'), ('30.80, 31.22, 31.65', '33.20, 33.62, 34.05')):
                beat = beat.replace(a, b)
            out.append((sh[0], sh[1], round(sh[2] + 2.4, 2), panels) + sh[4:10] + (beat,))
    return out
SHOTS_C4 = _c4()
CAM_C4 = {'A': CAM_C3['A'], 'D': CAM_C3['D'],
          'G3': (1.30, (0.50, 0.50), (0.60, 0.32), 17.40, 18.95, 1.00),     # the push toward his face (1.00 -> 1.30)
          'G4': (1.30, (0.60, 0.32), (0.38, 0.62), 21.05, 22.20),           # held on his face, then the travel to her
          'J': (1.20, (0.60, 0.40), (0.40, 0.58), round(CAM_C3['J'][3] + 1.8, 2), round(CAM_C3['J'][4] + 1.8, 2))}
RULES_C4 = dict(RULES_C3, G3='Sourabh: time, focus and a little zoom on his face; push 1.00 to 1.30 (his ask)',
                G4='he looks at her and speaks on screen (flap), then the travel to her on "Yahan toh"')
# C5 (2026-11-04, Sourabh on C4): (1) his look and line 3 as a WIDE two-shot, both readable the whole time (S1-09g/09q at
# drawn framing, a 1.00 to 1.05 push anchored top-left so her face never leaves), no travel: after "Haan bhai, aa raha
# hoon!" a cut to her shame (S1-08a) on "Yahan toh roz ka yahi hai"; (2) no move passes through junk framing (the C4
# travel from him to her went through a glass rim, his leg and the bed edge); (3) no smile: S1-13b dropped, the scene
# ends on S1-13a (her sad look after him) held; S1-03a's hopeful mouth reads as a smile, so line 1 uses S1-03b;
# (4) S1-07c ("seen a ghost") dropped: after the floor hit, S1-08b (her embarrassed glance). Audio cues-S1TC5.json: C4
# with the pats 1.85 s after the door (was 3.65): he goes, she pats the empty place, then her look holds to the end.
def _c5():
    by = {sh[0]: sh for sh in SHOTS_C4}
    a = by['A']
    out = [(a[0], 'S1-03', a[2], [('S1-03b', 0, 0)]) + a[4:10] + ('line 1 on him (phone, earbud), the travel down-left to '
                                                                   'her; S1-03b (her worried "o", not 03a\'s hopeful smile)',)]
    out += [by[k] for k in ('B', 'C', 'D', 'F', 'G')]
    out.append(('G2', 'S1-08', 16.05, [('S1-08b', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
                'after the floor hit: her embarrassed glance up at him (not frightened), room only'))
    out.append(('G3', 'S1-09g', 17.30, [('S1-09g', 0, 0)], 1.00, (0.5, 0.5), 1.05, 1.05, None, 'cut',
                'WIDE: he glares down at the box and tablets, a little angry; she ashamed on the left; room only'))
    out.append(('G4', 'S1-09q', 19.10, [('S1-09q', 0, 0)], 1.00, (0.5, 0.5), 1.05, 1.05, None, 'cut',
                'WIDE, same framing: he looks toward her: "Haan bhai, aa raha hoon!" (flap)'))
    out.append(('H', 'S1-08', 20.95, [('S1-08a', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
                'cut to her shame on "Yahan toh roz ka yahi hai", then the room'))
    out += [by['J'], by['K']]
    l = by['L']
    out.append(('L', l[1], 31.10, l[3]) + l[4:10] + ('she pats the empty place (31.40, 31.82, 32.25)',))
    m = by['M']
    out.append(('M', m[1], 32.90, m[3]) + m[4:10] + ('her sad look after him, held to the end of the scene (3 s); room '
                                                      'runs on into Scene 2',))
    return out
SHOTS_C5 = _c5()
CAM_C5 = {'A': CAM_C4['A'], 'D': CAM_C4['D'], 'J': CAM_C4['J'],
          'G3': (1.05, (0.40, 0.40), (0.40, 0.40), 17.40, 19.05, 1.00),    # anchored top-left (clamped): her face stays in
          'G4': (1.05, (0.40, 0.40), (0.40, 0.40), 19.10, 19.20)}          # held at the same framing
RULES_C5 = dict(RULES_C4, G3='Sourabh: a WIDE angle with both characters; push at most 1.05, never crops her',
                G4='same wide framing, he speaks on screen (flap); no travel', M='ends on her sad look (no smile)')
# C6 (2026-11-04): Sourabh on C5's S1-08b ("what kind of expression is this": a sulky side-eye) and on the round-20b wide
# look ("completely off": the bed cut in half, the tray floating, he stands through the bed): S1-08b, S1-09g, S1-09q and
# S1-09r are out. After the floor hit the floor shot holds as his look (S1-07Fb, the box and tablets at his sneakers,
# about 1.65 s, room only); "Haan bhai, aa raha hoon!" starts on S1-09M (correct room, him beside the bed on his phone,
# face small, no flap) with the C3 travel to her; her shame (S1-08a) on "Yahan toh roz ka yahi hai". Audio
# cues-S1TC6.json: C5 without the three after-hit gaps (the hit to line 3 is the base 2.0 s); everything after -2.65 s.
C6_SHIFT = -2.65
def _c6():
    by = {sh[0]: sh for sh in SHOTS_C5}
    out = [by[k] for k in ('A', 'B', 'C', 'D', 'F')]
    out.append(('G', 'S1-07F', 14.96, [('S1-07Fa', 0, 0), ('S1-07Fb', 15.30, 0.0)], 1.00, (0.5, 0.5), 1.00, 1.00, None,
                'cut', 'THE HIT (hard cut on the land), the bounce cut at 15.30, then the floor holds as his look: the box '
                'and the tablets at his sneakers, room only'))
    out.append(('I', 'S1-09', 16.95, [('S1-09M', 0, 0)], 1.00, (0.5, 0.5), 1.20, 1.20, None, 'cut',
                '"Haan bhai, aa raha hoon!" starts on him beside the bed on his phone (face small), the camera travels '
                'down-left to her'))
    out.append(('H', 'S1-08', 18.30, [('S1-08a', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
                'her shame on "Yahan toh roz ka yahi hai", then the room'))
    for k in ('J', 'K', 'L', 'M'):
        sh = by[k]
        panels = [(p, round(l + C6_SHIFT, 2) if l else 0, x) for p, l, x in sh[3]]
        beat = sh[10]
        for a_, b_ in (('27.05 to 28.45', '24.40 to 25.80'), ('24.27', '21.62'), ('31.40, 31.82, 32.25', '28.75, 29.17, 29.60')):
            beat = beat.replace(a_, b_)
        out.append((sh[0], sh[1], round(sh[2] + C6_SHIFT, 2), panels) + sh[4:10] + (beat,))
    return out
SHOTS_C6 = _c6()
CAM_C6 = {'A': CAM_C5['A'], 'D': CAM_C5['D'],
          'I': (1.20, (0.60, 0.40), (0.40, 0.55), 17.05, 18.20),
          'J': (1.20, (0.60, 0.40), (0.40, 0.58), round(CAM_C5['J'][3] + C6_SHIFT, 2), round(CAM_C5['J'][4] + C6_SHIFT, 2))}
# C7 (2026-11-04, Sourabh approved): (1) his new look after the floor: S1-09c (he looks down at the box, irritated, no line)
# then S1-09d (he looks at her), a 10 frame crossfade under one slow push, room registered (build/fall/make_beta_look_09d.py);
# "Haan bhai, aa raha hoon!" on S1-09d with flap, the camera travels after the line has started, anchored on the left edge so
# her face never leaves; (2) drawn pats and the fall by name (S1-04p, S1-05p, S1-12p, S1-07g), falling back to the C6 panels;
# the fall's drawn motion 1.4 s, paced like the finger release; (3) music M8. Times: build/c7-plan.json.
C7P = json.load(open(os.path.join(HERE, {'C8': 'c8-plan.json', 'C9': 'c9-plan.json', 'C10': 'c10-plan.json', 'C11': 'c11-plan.json', 'C12': 'c12-plan.json', 'C13': 'c13-plan.json', 'C14': 'c14-plan.json', 'C15': 'c15-plan.json', 'C16': 'c16-plan.json', 'C17': 'c17-plan.json'}.get(VAR, 'c7-plan.json'))))
def have_set(prefix, n=8, single=False):
    """all n frames of a drawn set exist in board/ekonte: upscale what is missing (x3, as every panel) and return the names"""
    names = [prefix] if single else [f'{prefix}{i}' for i in range(1, n + 1)]
    if not all(os.path.exists(R.src_path(p)) for p in names):
        return None
    for p in names:
        if not os.path.exists(R.up_path(p)):
            import subprocess
            subprocess.run(['./realesrgan-ncnn-vulkan', '-i', R.src_path(p), '-o', R.up_path(p), '-m', 'models',
                            '-n', 'realesr-animevideov3-x3', '-s', '3'], cwd=os.path.expanduser('~/tools/realesrgan'),
                           check=True, capture_output=True)
    return names
def snap(t):
    # rounded DOWN to 3 decimals: 4.767 falls after frame time 4.76667, so that drawing landed one frame late (QA on C7)
    import math
    return math.floor(round(t * FPS) / FPS * 1000) / 1000
def pat_seq(names, plan, t):
    """one pat: the set on holds of plan['hold'] frames, its contact frame landing on t"""
    h = plan['hold']; f = round(t * FPS)
    return [(p, snap((f - (plan['contact'] - 1 - i) * h) / FPS), 0.0) for i, p in enumerate(names)]
def fall_panels():
    g = have_set('S1-07g')
    names = g or [p for p, _ in FALL]
    land = round(C7P['fall']['start'] * FPS); out = [(names[0], 0, 0.0)]
    for p, hold in zip(names[1:], C7P['fall']['holds']):
        out.append((p, snap(land / FPS), 0.0)); land += hold
    return out, ('g' if g else 'f')
def fall_time(key):
    panels, s = fall_panels()
    return panels[C7P['fall'][s][key] - 1][1]
def _c7():
    by = {sh[0]: sh for sh in SHOTS_C6}
    L = C7P['look']; S = C7P['shift']
    b = by['B']; p4 = have_set('S1-04p')
    if p4:      # 04b to p1 is a hard cut: a 4-frame crossfade showed two hands (plate rim and bed)
        sq = pat_seq(p4, C7P['pat_B'], C7P['pat_B']['t'])
    B = b if not p4 else b[:3] + ([x for x in b[3] if x[0] != 'S1-04c'] + sq,) + b[4:]
    c = by['C']; p5 = have_set('S1-05p')
    C = c if not p5 else c[:3] + (c[3] + pat_seq(p5, C7P['pat_C'], C7P['pat_C']['t']),) + c[4:]
    panels, _ = fall_panels(); f = by['F']
    F = f[:3] + (panels,) + f[4:10] + ('the fall, drawn: her pat lands on the box and knocks it off the tray, 1.4 s, paced like the '
                                       'finger release',)
    out = [by['A'], B, C, by['D'], F]
    out.append(('G', 'S1-07F', L['floor'], [('S1-07Fa', 0, 0), ('S1-07Fb', L['bounce'], 0.0)], 1.00, (0.5, 0.5), 1.00, 1.00, None,
                'cut', 'THE HIT (hard cut on the land), the bounce, a short floor hold'))
    out.append(('I', 'S1-09L', L['look_in'], [('S1-09c', 0, 0), ('S1-09d', L['xf1'], round(L['xf1'] - L['xf0'], 2))], 1.00, (0.5, 0.5),
                1.00, 1.00, None, 'cut', 'WIDE, both in frame: he looks down at the box, irritated; crossfade under the slow push to '
                'his look at her; line 3 starts on him (flap), then the camera travels to her'))
    out.append(('H', 'S1-08', L['her'], [('S1-08a', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
                'her shame on "Yahan toh roz ka yahi hai", then the room'))
    for k in ('J', 'K', 'L', 'M'):
        sh = by[k]
        panels = [(p, round(l + S, 2) if l else 0, x) for p, l, x in sh[3]]
        if k == 'L':
            p12 = have_set('S1-12p')
            if p12:      # p1 down, p4 up, p7 down (the contact), p8 settled: the cycle loops from p7 straight into the next lift
                pl = C7P['pat_L']; panels = [(p12[0], 0, 0.0)]; ts = pl['t']
                for n, t in enumerate(ts):
                    panels += pat_seq(p12, dict(pl, hold=pl['holds'][n] if 'holds' in pl else pl['hold']), t)[1:(8 if n == len(ts) - 1 else 7)]
                out.append((sh[0], sh[1], pl['in'], panels) + sh[4:10] + (sh[10],))
                continue
        a_ = C7P['m_in'] if k == 'M' and 'm_in' in C7P else round(sh[2] + S, 2)
        out.append((sh[0], sh[1], a_, panels) + sh[4:10] + (sh[10],))
    if VAR in ('C8', 'C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17'):      # slow 3 % eased push on the held shots (kb scale: every drawing and blink stays locked to the one layer)
        for i, x in enumerate(out):
            if x[0] == 'B':
                out[i] = x[:6] + (1.00, 1.03, 6.70) + x[9:]
            if x[0] in ('H', 'M'):
                out[i] = x[:6] + (1.00, 1.03, None) + x[9:]
        if VAR in ('C13', 'C14', 'C15', 'C16', 'C17'):     # Sourabh on C12: he looks at her for the first phrase; he leaves: the empty doorway
            if have_set('S1-03bL', 1, single=True):
                a_ = out[0]; x0, x1 = C7P['a_xf']
                out[0] = a_[:3] + ([('S1-03bL', 0, 0.0), ('S1-03b', x1, round(x1 - x0, 2))],) + a_[4:]
                t6 = have_set('S1-03t', 6) if VAR in ('C16', 'C17') else None
                if t6:      # his head turn as drawings, closed mouth, in the gap between the sentences
                    T = C7P['turn03']; f = round(T['start'] * FPS); pn = [('S1-03bL', 0, 0.0)]
                    for p_, h_ in zip(t6, T['holds']):
                        pn.append((p_, snap(f / FPS), 0.0)); f += h_
                    pn.append(('S1-03b', snap(f / FPS), 0.0))
                    out[0] = a_[:3] + (pn,) + a_[4:]
            if have_set('S1-11d', 1, single=True):
                ki = next(i for i, x in enumerate(out) if x[0] == 'K')
                out.insert(ki + 1, ('K2', 'S1-11d', C7P['k2']['in'], [('S1-11d', 0, 0.0)], 1.00, (0.5, 0.5), 1.00, 1.02, None, 'cut' if VAR in ('C14', 'C15', 'C16', 'C17') else 'diss',
                                    'he has gone: the empty doorway, the door still open'))
        ti = next(i for i, x in enumerate(out) if x[0] == 'I')
        h9 = have_set('S1-09h')
        if h9:           # his head turn as drawings, no dissolve: hold h1, h2 to h8 on 4 frame holds, into 09d
            f = round(C7P['turn']['start'] * FPS); pn = [(h9[0], 0, 0.0)]
            for p in h9[1:]:
                pn.append((p, snap(f / FPS), 0.0)); f += C7P['turn']['hold']
            pn.append(('S1-09d', snap(f / FPS), 0.0))
            out[ti] = out[ti][:3] + (pn,) + out[ti][4:]
    if VAR in ('C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17'):      # his point of view after the floor, then the head turn at full frame, no travel; W art when it exists, else h art
        L_ = C7P['look']; ti = next(i for i, x in enumerate(out) if x[0] == 'I')
        pov = 'S1-09P' if have_set('S1-09P', 1, single=True) else 'S1-07Fb'
        out.insert(ti, ('P', 'S1-09Pv', L_['pov'], [(pov, 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.04, None, 'cut',
                        'his point of view: the fallen box and tablets, very slow push'))
        w = have_set('S1-09W')
        if w:
            f = round(C7P['turn']['start'] * FPS); pn = [(w[0], 0, 0.0)]
            for p in w[1:]:
                pn.append((p, snap(f / FPS), 0.0)); f += C7P['turn']['hold']
            out[ti + 1] = out[ti + 1][:3] + (pn,) + out[ti + 1][4:]
    return out
def seq(names, plan):
    """a drawn set: names[0] held, the rest from plan['start'] on plan['holds'] frames"""
    f = round(plan['start'] * FPS); out = [(names[0], 0, 0.0)]
    for p, h in zip(names[1:], plan['holds'] + [plan['holds'][-1]]):
        out.append((p, snap(f / FPS), 0.0)); f += h
    return out
def _s2():
    """Scene 2 on the same timeline as Scene 1 (C10): one composition, one render. Existing frames, only the arm is a drawn set.
    Pose changes crossfade 10 frames; hard cuts only into the reach and into 03a"""
    P = C7P['s2']; X = 0.33
    for p in ('S2-02b', 'S2-03a', 'S2-03b', 'S2-04aF', 'S2-02aF', 'S2-02aG', 'S2-04bF', 'S2-05aF', 'S2-05bF', 'S2-05bG', 'S2-05bH'):
        assert have_set(p, 1, single=True), p
    S = lambda n, a, fr, z, join, beat, mend=None: (n, n, a, fr, 1.00, (0.5, 0.5), z[0], z[1], mend, join, beat)
    if VAR in ('C12', 'C13', 'C14', 'C15', 'C16', 'C17'):     # few frames, long holds (Sourabh): the emotion needs time on one face
        return ([] if VAR in ('C15', 'C16', 'C17') else [S('S2a', P['join'], seq(have_set('S2-01h'), P['a']), (1.00, 1.00), 'cut', 'the empty floor, then her arm lowers over the edge')]) + [
                S('S2b', P['b_in'], [('S2-04aF', 0, 0.0)], (1.10, 1.10), 'cut', 'the reach, her fighting face; slow eased tilt from her face to the tablets'),
                S('S2c', P['c_in'], [('S2-03b', 0, 0.0)], (1.00, 1.02), 'cut', 'her fingers, short of the tablet'),
                S('S2d', P['d_in'], [(P.get('first', 'S2-02aF'), 0, 0.0)] + [({'S2-02aL': 'S2-02aK', 'S2-02aM': 'S2-02aI'}.get(p, p) if not have_set(p, 1, single=True) else p, t, x) for p, t, x in P['moment']], (1.00, 1.05), 'cut', 'THE MOMENT: one slow push; her face, eyes shut, red eyes and sunk'),
                S('S2f', P['f_in'], [('S2-05bF', 0, 0.0)] + [(p, t, P['blink_xf']) for p, t in P['blink']], (1.00, 1.03), 'cut', 'through dark: one face, one slow blink; room and music fade on her face')]
    if VAR == 'C11':
        ok = lambda p: have_set(p, 1, single=True)
        d = [('S2-04aF', 0, 0.0), ('S2-02aF', round(P['d_peak'] + X / 2, 3), X)] + [(p, t, X) for p, t in P['peak_seq'] if ok(p)]
        bl9 = all(ok(p) for p, _ in P['blink9'])       # the blink hides the head difference: closed 05a, hard cut to closed 05b
        f = [('S2-05aF', 0, 0.0)] + ([(p, t, 0.17) for p, t in P['blink9']] + [('S2-05bH', P['b10'], 0.0)] + [(p, t, X) for p, t in P['open10']]
                                     if bl9 else [('S2-05bF', P['b10'], X)])
        e = [('S2-04bF', 0, 0.0)] + ([('S2-04bG', P['e_g'], X)] if ok('S2-04bG') else [])
        return [S('S2a', P['join'], seq(have_set('S2-01h'), P['a']), (1.00, 1.00), 'cut', 'the empty floor, then her arm lowers over the edge'),
                S('S2b', P['b_in'], [('S2-02b', 0, 0.0)], (1.10, 1.10), 'cut', 'the reach; eased tilt'),
                S('S2c', P['c_in'], [('S2-03a', 0, 0.0), ('S2-03b', P['c_xf'][1], round(P['c_xf'][1] - P['c_xf'][0], 2))], (1.00, 1.02), 'cut', 'her fingers, short of the tablet'),
                S('S2d', P['d_in'], d, (1.00, 1.00), 'cut', 'through a dip: she fights; the peak: slow blink, red rims, her head sinks'),
                S('S2e', P['e_in'], e, (1.00, 1.015), 'cut', 'through a dip (a crossfade showed two faces): eyes shut, she gives up'),
                S('S2f', P['f_in'], f, (1.00, 1.04), 'cut', 'through a dip: she lies back; a blink hides the change to the last face; room and music fade on her face')]
    d = [('S2-04aF', 0, 0.0), ('S2-02aF', round(P['d_peak'] + X / 2, 3), X)] + [(p, round(t + P['tremble_xf'], 3), P['tremble_xf']) for t, p in P['tremble']]
    f = [('S2-05aF', 0, 0.0), ('S2-05bF', round(P['g_at'] + X / 2, 3), X)] + [(p, round(t + P['breath_xf'] / 2, 3), P['breath_xf']) for t, p in P['breath']]
    return [S('S2a', P['join'], seq(have_set('S2-01h'), P['a']), (1.00, 1.00), 'cut', 'the empty floor, then her arm lowers over the edge'),
            S('S2b', P['b_in'], [('S2-02b', 0, 0.0)], (1.10, 1.10), 'cut', 'the reach; eased tilt'),
            S('S2c', P['c_in'], [('S2-03a', 0, 0.0), ('S2-03b', P['c_xf'][1], round(P['c_xf'][1] - P['c_xf'][0], 2))], (1.00, 1.02), 'cut', 'her fingers, short of the tablet'),
            S('S2d', P['d_in'], d, (1.00, 1.00), 'diss', 'she fights, then the peak of helplessness: the tiny lip tremble, 3 % push'),
            S('S2e', P['e_in'], [('S2-04bF', 0, 0.0)], (1.00, 1.015), 'diss', 'eyes shut, she gives up'),
            S('S2f', P['f_in'], f, (1.00, 1.04), 'diss', 'she lies back, then the slow blink and calming breath; room and music fade on her face')]
def _s3b():
    """C17: the director's 14 shots (board/DIRECTOR-S3-v2.md, the coordinator's table wins). Missing art is skipped until it lands"""
    P = C7P['s3']; ok = lambda p: have_set(p, 1, single=True)
    S = lambda n, a, fr, z, beat, mend=None: (n, n, a, [x for x in fr if ok(x[0])] or [('S3-01a', 0, 0.0)], 1.00, (0.5, 0.5), z[0], z[1], mend, 'cut', beat)
    hand = [('S3-02t1', 0, 0.0)]
    f = round(P['t_rest'] * FPS)
    for p in ('S3-02t2', 'S3-02t3', 'S3-02t4'):
        hand.append((p, snap(f / FPS), 0.0)); f += P['t_reach_hold']
    half = (round(P['tremble'] * FPS) + round(P['lift'] * FPS)) // 2; i = 0
    while f < round(P['lift'] * FPS):      # about 5 Hz on 3 frame holds; the two small drawings first, all four near the end
        seq_ = ('S3-02t5', 'S3-02t6') if f < half else ('S3-02t5', 'S3-02t7', 'S3-02t6', 'S3-02t8')
        hand.append((seq_[i % len(seq_)], snap(f / FPS), 0.0)); f += P['tremble_hold']; i += 1
    f = round(P['lift'] * FPS)
    for p, h in zip(('S3-02h1', 'S3-02h4', 'S3-02h5', 'S3-02h6', 'S3-02h7', 'S3-02h8'), P['lift_holds'] + [0]):
        hand.append((p, snap(f / FPS), 0.2 if p == 'S3-02h1' else 0.0)); f += h      # the hand moves to the glass: a short dissolve
    j5 = json.load(open(os.path.join(LIP, 'states', 'beta-5-ohho.json'))); t0_ = P['voices']['b5'] - j5['onset']
    flap20 = [('S3-20b', 0, 0.0)]; cur = 0
    for k_, v_ in enumerate(j5['states']):
        tt = t0_ + k_ / FPS
        if P['ohho'] < tt < P['shame'] - 0.05 and v_ != cur:
            flap20.append(('S3-20a' if v_ else 'S3-20b', snap(round(tt * FPS) / FPS), 0.0)); cur = v_
    return [S('S3z', P['clock'], [('S3-00a', 0, 0.0), ('S3-00b', P['clock_end'], round(P['clock_end'] - P['clock'], 2))], (1.00, 1.02), 'time passes: the clock, 3 to 6'),
            S('S3a', P['a'], [('S3-01a', 0, 0.0)], (1.00, 1.02), 'she looks at the glass'),
            S('S3b', P['hand'], hand, (1.00, 1.00), 'one fixed frame: rest, reach, the tremble, then the slow lift and the spill'),
            S('S3c', P['ohho'], flap20, (1.00, 1.02), 'Ohho, Mummy! (a open, b closed, swapped on the line)'),
            S('S3d', P['shame'], [('S3-21a', 0, 0.0)], (1.00, 1.03), 'Phir gira diya? over her ashamed face'),
            S('S3e', P['wide'], [('S3-03b', 0, 0.0)], (1.00, 1.02), 'wide: he stands the glass up'),
            S('S3f', P['phone'], [('S3-04a', 0, 0.0)], (1.00, 1.02), 'phone at 2 %'),
            S('S3g', P['plug'], [('S3-05b', P['pull'], 0.0), ('S3-05c', P['charger'], 0.0)], (1.00, 1.00), 'slow tilt down the cord on the tall plate, the pull, the charger, hold'),
            S('S3h', P['go'], [('S3-06a', 0, 0.0)], (1.00, 1.02), 'he goes'),
            S('S3i', P['wait'], [('S3-07a', 0, 0.0), ('S3-07b', P['back'], round(P['back'] - P['wait'], 2))], (1.03, 1.00), 'she waits: the longest quiet, slow pull out'),
            S('S3j', P['back'], [('S3-08a', 0, 0.0)], (1.00, 1.02), 'he is back, dressed'),
            S('S3k', P['cable'], [('S3-09a', 0, 0.0)], (1.00, 1.02), 'the charger stays, the plug on the floor'),
            S('S3l', P['call'], [('S3-10a', 0, 0.0), ('S3-10b', P['call2'], 0.0)], (1.00, 1.03), 'her call, the hard pat cut, Haan haan, bye! over her face'),
            S('S3m', P['bye'], [('S3-11a', 0, 0.0), ('S3-22a', P['click'], 0.0)], (1.00, 1.01), 'the switch, the dark room, the front door, the bike')]
def _s3():
    if VAR == 'C17':
        return _s3b()
    """Scene 3 on the same timeline (C16): fast and light for his actions, holds only on her face"""
    P = C7P['s3']; one = lambda p: [(p, 0, 0.0)]; Z = (1.00, 1.02)
    for i in range(1, 9):
        have_set(f'S3-02h{i}', 1, single=True)
    for p in ('S3-00a', 'S3-00b', 'S3-01a', 'S3-03a', 'S3-03b', 'S3-04a', 'S3-05b', 'S3-05c', 'S3-06a', 'S3-07a', 'S3-07b', 'S3-08a', 'S3-08b', 'S3-09a', 'S3-10a', 'S3-10b', 'S3-11a', 'S3-11b', 'S3-11c'):
        assert have_set(p, 1, single=True), p
    S = lambda n, a, fr, z, beat, mend=None: (n, n, a, fr, 1.00, (0.5, 0.5), z[0], z[1], mend, 'cut', beat)
    f = round(P['spill'] * FPS); sp = [('S3-02h1', 0, 0.0)]
    for i, h in enumerate(P['shake'][:-1]):
        f += h; sp.append((f'S3-02h{2 if i % 2 == 0 else 1}', snap(f / FPS), 0.0))
    f += P['shake'][-1]
    for p, h in zip(('S3-02h4', 'S3-02h5', 'S3-02h6', 'S3-02h7', 'S3-02h8'), P['fall_holds'] + [0]):
        sp.append((p, snap(f / FPS), 0.0)); f += h
    return [S('S3z', P['clock'], [('S3-00a', 0, 0.0), ('S3-00b', P['clock_end'], round(P['clock_end'] - P['clock'], 2))], Z, 'time passes: the clock, 3 to 6'),
            S('S3a', P['a'], one('S3-01a'), Z, 'she lifts the glass'),
            S('S3b', P['spill'], sp, (1.00, 1.00), 'the spill: her weak shake, the glass goes'),
            S('S3c', P['c3'], [('S3-03a', 0, 0.0), ('S3-03b', P['c3b'], 0.0)], Z, 'Ohho, Mummy! Phir gira diya?'),
            S('S3e', P['d'], one('S3-04a'), Z, 'phone at 2 %'),
            S('S3f', P['e'], [('S3-05b', 0, 0.0), ('S3-05c', P['e2'], 0.0)], (1.00, 1.00), 'the plug out, his charger in'),
            S('S3g', P['f'], one('S3-06a'), Z, 'he goes'),
            S('S3h', P['g'], [('S3-07a', 0, 0.0), ('S3-07b', P['h'], round(P['h'] - P['g'], 2))], Z, 'she waits, the light goes'),
            S('S3i', P['h'], [('S3-08a', 0, 0.0), ('S3-08b', P['h2'], 0.0)], Z, 'he is back, dressed'),
            S('S3j', P['i'], one('S3-09a'), (1.00, 1.00), 'the charger stays, the plug on the floor'),
            S('S3k', P['j'], [('S3-10a', 0, 0.0), ('S3-10b', P['j2'], 0.0)], Z, 'Be.. ba.. bai.. bai..'),
            S('S3l', P['k'], [('S3-11a', 0, 0.0), ('S3-11b', P['k2'], 0.0), ('S3-11c', P['k3'], 0.0)], Z, 'Haan haan, bye! The switch, the dark room')]
SHOTS_C7 = _c7() if VAR in ('C7', 'C8', 'C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17') else []
if VAR in ('C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17'):
    SHOTS_C7 = SHOTS_C7 + _s2()
if VAR in ('C16', 'C17'):
    SHOTS_C7 = SHOTS_C7 + _s3()
LINE3_PANEL = 'S1-09W8' if (VAR in ('C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17') and os.path.exists(os.path.join(LIP, 'S1-09W8', 'box.json')) and have_set('S1-09W')) else 'S1-09d'
CAM_C7 = {'A': CAM_C6['A'], 'D': CAM_C6['D'],
          'J': CAM_C6['J'][:3] + (round(CAM_C6['J'][3] + C7P['shift'], 2), round(CAM_C6['J'][4] + C7P['shift'], 2)),
          # x = 0: clamped to the left edge at every zoom, so her face never leaves; the push runs through the crossfade
          'I': dict(z0=1.00, l0=(0.0, 0.47), segs=[(C7P['look'].get('z_push', 1.04), (0.0, 0.47), C7P['look']['look_in'], C7P['look']['travel0'], 'sine.inOut'),
                                                    (C7P['look'].get('z_end', 1.12), (0.0, 0.55), C7P['look']['travel0'], C7P['look']['travel1'], 'power2.inOut')])}
if VAR in ('C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17'):      # no travel: one slow push over the whole shot, left edge fixed so her face stays in
    CAM_C7['I'] = dict(z0=1.00, l0=(0.0, 0.5), segs=[(C7P['look']['z_i'], (0.0, 0.5), C7P['look']['look_in'], C7P['look']['her'], 'sine.inOut')])
if VAR in ('C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17'):     # the C6 tilt, eased, 1.10: her face, then her arm, then the tablets
    CAM_C7['S2b'] = (1.10, (0.42, 0.42), (0.60, 0.60), C7P['s2']['tilt'][0], C7P['s2']['tilt'][1])
    _p = C7P['s2']
    if VAR in ('C13', 'C14', 'C15', 'C16', 'C17'):  # one continuous eased zoom onto her face (Sourabh's ask): whole shot
        _z = _p['zoom']
        CAM_C7['S2d'] = dict(z0=_z.get('z0', 1.00), l0=tuple(_z.get('look0', (0.5, 0.5))), segs=[(_z['z'], tuple(_z['look']), _p['d_in'], _p['f_in'], 'sine.inOut')])
    if VAR in ('C14', 'C15', 'C16', 'C17'):
        CAM_C7['S2b'] = (_p['tilt_z'], tuple(_p['tilt_look'][0]), tuple(_p['tilt_look'][1]), _p['tilt'][0], _p['tilt'][1])
    if VAR not in ('C12', 'C13', 'C14', 'C15', 'C16', 'C17'):  # one slow move through the 04aF to 02aF crossfade, then the 3 % push on the peak
        CAM_C7['S2d'] = dict(z0=1.00, l0=(0.5, 0.5), segs=[(1.015, (0.5, 0.5), _p['d_in'], _p['d_peak'], 'none'), (1.045, (0.5, 0.5), _p['d_peak'], _p['e_in'] + 0.17, 'sine.out')])
RULES_C2 = dict(RULES_C, B='Sourabh: the push must read: 04a held, hard cut on the scrape to the moved plate, held, then the pat')
SHOTS = {'A': SHOTS_A, 'B': SHOTS_B, 'A2': SHOTS_A2, 'B2': SHOTS_B2, 'C': SHOTS_C, 'C2': SHOTS_C2, 'C3': SHOTS_C3, 'C4': SHOTS_C4, 'C5': SHOTS_C5, 'C6': SHOTS_C6, 'C7': SHOTS_C7, 'C8': SHOTS_C7, 'C9': SHOTS_C7, 'C10': SHOTS_C7, 'C11': SHOTS_C7, 'C12': SHOTS_C7, 'C13': SHOTS_C7, 'C14': SHOTS_C7, 'C15': SHOTS_C7, 'C16': SHOTS_C7, 'C17': SHOTS_C7}[VAR]
RULES = {'B': RULES_B, 'B2': RULES_B2, 'C': RULES_C, 'C2': RULES_C2, 'C3': RULES_C3, 'C4': RULES_C4, 'C5': RULES_C5, 'C6': RULES_C5, 'C7': RULES_C5, 'C8': RULES_C5, 'C9': RULES_C5, 'C10': RULES_C5, 'C11': RULES_C5, 'C12': RULES_C5, 'C13': RULES_C5, 'C14': RULES_C5, 'C15': RULES_C5, 'C16': RULES_C5, 'C17': RULES_C5}.get(VAR, {})
CAM = {'C': CAM_C, 'C2': CAM_C2, 'C3': CAM_C3, 'C4': CAM_C4, 'C5': CAM_C5, 'C6': CAM_C6, 'C7': CAM_C7, 'C8': CAM_C7, 'C9': CAM_C7, 'C10': CAM_C7, 'C11': CAM_C7, 'C12': CAM_C7, 'C13': CAM_C7, 'C14': CAM_C7, 'C15': CAM_C7, 'C16': CAM_C7, 'C17': CAM_C7}.get(VAR, {})
if VAR.startswith('C'):
    # her take sits at 4.60 in C; her per-frame mouth NAMES (mummy-visemes.json: never wider than her small lopsided
    # open, each "bai" ends on ee; 05b's ee is the 05c ee placed by mouth, board/MOUTHS-S1.md)
    MOUTH_LINES['S1-05b'] = (MOUTH_LINES['S1-05b'][0], 4.60 if VAR == 'C' else 5.55, 'mummy-visemes')
    STATE_NAMES[4] = 'ee'
if VAR in ('C8', 'C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17'):
    MOUTH_LINES['S1-03b'] = ('media/voice/hook-v3/picks/beta-1-khana-D1.wav', 0.15, 'beta-1-khana-D1')   # skipped until the set exists
    MOUTH_LINES['S1-03bL'] = MOUTH_LINES['S1-03b']
    if VAR == 'C17':
        for p_ in ('S3-10a', 'S3-10b'):
            MOUTH_LINES[p_] = ('audio-s1-s3/picks/mummy-s3-call-J1J2.wav', C7P['s3']['voices']['m2'], 'mummy-s3-call')
if VAR in ('C7', 'C8', 'C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17'):
    MOUTH_LINES[LINE3_PANEL] = ('media/voice/hook-v3/picks/beta-3-haan-bhai-D1.wav',
                             next(v['onset'] for v in json.load(open(os.path.join(PRJ, f'audio-s1-test/cues-S1T{"C9" if VAR in ("C10", "C11", "C12", "C13", "C14", "C15", "C16", "C17") else VAR}.json')))['voices'] if v['id'] == 'b3'),
                             'beta-3-haan-bhai-D1')
EASE = 'sine.inOut' if VAR.startswith('B') else ('power1.inOut' if VAR.startswith('C') else None)     # A: linear pushes (power2.inOut where the push settles)
if VAR == 'B2':
    _a = SHOTS[0]; SHOTS[0] = _a[:6] + (1.00, 1.04) + _a[8:]        # B2 gets A's gentle push on frame 0
    _h = [i for i, x in enumerate(SHOTS) if x[0] == 'H'][0]          # the shame push begins on "Yahan toh"
    SHOTS[_h] = SHOTS[_h][:6] + (1.00, 1.025, 19.35) + SHOTS[_h][9:]
    MOVE_FROM = {'H': 18.23}
else:
    MOVE_FROM = {'B': 5.10} if VAR in ('C8', 'C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17') else {}
    if VAR in ('C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17'):
        pass

WIGGLE = {   # comic motion marks (white strokes, black outline): boxes in panel fractions, painted out on a copy
    'S1-04b': [(0.05, 0.70, 0.15, 0.77)],
    'S1-04c': [(0.455, 0.365, 0.555, 0.425), (0.458, 0.392, 0.482, 0.413, 'dark')],
    'S1-07a': [(0.195, 0.205, 0.30, 0.27), (0.455, 0.19, 0.535, 0.25), (0.185, 0.34, 0.30, 0.40),
               (0.885, 0.245, 0.955, 0.32)],
    'S1-06Rb': [(0.722, 0.578, 0.760, 0.603, 'dark'), (0.780, 0.624, 0.812, 0.648, 'dark')],
    'S1-07Fa': [(0.43, 0.575, 0.54, 0.636), (0.12, 0.745, 0.215, 0.82)],
    'S1-12a': [(0.455, 0.34, 0.54, 0.40)],
    'S1-12b': [(0.445, 0.34, 0.53, 0.41)],
}

def clean_panel(p):
    """paint out the wiggle marks on a copy of the upscale (the original stays); cached in build/up-clean/"""
    os.makedirs(CLEAN, exist_ok=True)
    out = os.path.join(CLEAN, p + '.png')
    im = cv2.imread(R.up_path(p)); h, w = im.shape[:2]
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    mask = np.zeros((h, w), np.uint8)
    for box in WIGGLE[p]:
        x0, y0, x1, y1 = box[:4]
        a, b, c, d = int(y0 * h), int(y1 * h), int(x0 * w), int(x1 * w)
        sub = hsv[a:b, c:d]
        if len(box) > 4:                              # a black-only mark (no white core)
            m = (sub[..., 2] < 90).astype(np.uint8) * 255
            mask[a:b, c:d] |= cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=3)
            continue
        white = ((sub[..., 2] > 190) & (sub[..., 1] < 70)).astype(np.uint8) * 255
        near = cv2.dilate(white, np.ones((3, 3), np.uint8), iterations=9) > 0
        dark = sub[..., 2] < 120                      # the black outline of each stroke
        m = ((cv2.dilate(white, np.ones((3, 3), np.uint8), iterations=5) > 0) | (near & dark)).astype(np.uint8) * 255
        mask[a:b, c:d] |= cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=2)
    res = cv2.inpaint(im, mask, 9, cv2.INPAINT_TELEA)
    cv2.imwrite(out, res)
    return res, int((mask > 0).sum())

def mapping(shot, panel):
    """2x3: panel ORIGINAL px -> 1080x1920 screen (crop about the look point of the shot's reference panel)"""
    name, cut, a, panels, crop, look, z0, z1, mend, join, beat = shot
    ref = panels[0][0]
    h, w = R.orig(ref).shape[:2]
    s = R.cover_scale(ref) * crop
    # clamp the look point so the crop stays on the panel
    hx, hy = R.W / 2 / s, R.H / 2 / s
    lx = min(max(look[0] * w, hx), w - hx); ly = min(max(look[1] * h, hy), h - hy)
    M = R.affine(s, (lx, ly))
    if panel != ref and (cut, panel) in R.REG:
        M = R.compose(M, R.REG[(cut, panel)][0])
    return M

def export(shot, panel, path):
    M = mapping(shot, panel)
    K_ = 2.0 if (VAR in ('C14', 'C15', 'C16', 'C17') and shot[0] == 'S2d') else K      # the 1.80 zoom needs 2160 px across or the hair goes soft
    OW, OH = int(1080 * K_), int(1920 * K_)
    M = np.vstack([M, [0, 0, 1]]); M = (np.diag([K_, K_, 1]) @ M)[:2]
    im, u = R.up(panel)
    Mu = M.copy(); Mu[:, :2] = Mu[:, :2] / u
    eff = float(np.sqrt(abs(np.linalg.det(Mu[:, :2]))))
    src = cv2.GaussianBlur(im, (0, 0), 0.45 * np.sqrt(1 / eff ** 2 - 1)) if eff < 0.98 else im
    out = cv2.warpAffine(src, Mu, (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    cov = cv2.warpAffine(np.full(im.shape[:2], 255, np.uint8), Mu, (OW, OH), flags=cv2.INTER_LINEAR)
    gaps = int((cov < 250).sum())
    cv2.imwrite(path, out, [cv2.IMWRITE_JPEG_QUALITY, 95])
    return gaps, round(1 / eff * K_, 2)          # gaps, source px per output px (above 1 = enlarged from the upscale)

def speech_onset(m, rel=-30):   # as the mixer: first 10 ms frame within rel dB of the clip's loudest frame (seconds)
    w = int(0.01 * 48000); nb = len(m) // w
    e = 20 * np.log10(np.sqrt((m[:nb * w].reshape(nb, w) ** 2).mean(1)) + 1e-12)
    return int(np.nonzero(e > e.max() + rel)[0][0]) * 0.01

MOUTH_DIR = {}
def line3_mouth(states, k, panel):
    """C9 line 3, by hand per frame (build/c9-plan.json line3_map, O open, r round, . closed; frame 0 = first sample of the take): W8's
    slight is its round and round sits low and large, so closed and open carry it, open never over 4 frames, round only on "hoon\""""
    m = C7P['line3_map']
    return {'.': 'closed', 'O': 'open', 'r': 'round'}[m[k]] if k < len(m) else 'closed'
def export_mouths(shot, panel, sname):
    """warp each mouth state (video-lip/mouths/<panel>/<state>.png, RGBA, placed at box.json on the 3x plate) through
    the shot's framing to a full 1440x2560 RGBA layer. Returns (names, take start in mix s, per-frame states) or None."""
    if panel not in MOUTH_LINES:
        return None
    d = os.path.join(LIP, MOUTH_DIR.get(panel, panel))
    take, onset, st = MOUTH_LINES[panel]
    names = [n for n in STATE_NAMES.values() if os.path.exists(os.path.join(d, n + '.png'))]
    sf = os.path.join(LIP, 'states', st + '.json')
    if len(names) < 4 or not os.path.exists(sf) or not os.path.exists(os.path.join(d, 'box.json')):
        return None
    import subprocess
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(PRJ, take), '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    raw = np.frombuffer(pcm, np.float32).astype(np.float64)
    t0 = onset - speech_onset(raw)
    bx, by, bs = json.load(open(os.path.join(d, 'box.json')))['box']
    M = mapping(shot, panel); M = np.vstack([M, [0, 0, 1]]); M = (np.diag([K, K, 1]) @ M)
    im, u = R.up(panel)
    Mp = M @ np.diag([1 / u, 1 / u, 1]) @ np.array([[1, 0, bx], [0, 1, by], [0, 0, 1.0]])
    for n in names:
        pt = cv2.imread(os.path.join(d, n + '.png'), cv2.IMREAD_UNCHANGED)
        out = cv2.warpAffine(pt, Mp[:2], (1440, 2560), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT,
                             borderValue=(0, 0, 0, 0))
        cv2.imwrite(os.path.join(IMG, f'{sname}-{panel}-m-{n}.png'), out)
    j = json.load(open(sf))
    return names, t0, j['names'] if 'names' in j else j['states']

def export_blinks(shot, panel, sname):
    """half and closed eye layers (video-lip/blinks/<panel>/, RGBA, box.json on the x3 plate) warped like the mouths; they sit
    inside the kb layer, so they scale with the plate under a push"""
    d = os.path.join(PRJ, 'video-lip', 'blinks', panel)
    bx, by = json.load(open(os.path.join(d, 'box.json')))['box'][:2]
    M = mapping(shot, panel); M = np.vstack([M, [0, 0, 1]]); M = (np.diag([K, K, 1]) @ M)
    im, u = R.up(panel)
    Mp = M @ np.diag([1 / u, 1 / u, 1]) @ np.array([[1, 0, bx], [0, 1, by], [0, 0, 1.0]])
    for n in ('half', 'closed'):
        pt = cv2.imread(os.path.join(d, n + '.png'), cv2.IMREAD_UNCHANGED)
        cv2.imwrite(os.path.join(IMG, f'{sname}-{panel}-b-{n}.png'), cv2.warpAffine(pt, Mp[:2], (1440, 2560), flags=cv2.INTER_CUBIC,
                    borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0)))

def mouth_layers(shot, im):
    """the <img> tags of a panel's mouth states (pre-warped), or '' (no flap: listening faces keep the drawn lips)"""
    if not im.get('mouths'):
        return ''
    return ''.join(f'<img id="{im["id"]}-m-{n}" src="assets/img/{shot["name"]}-{im["panel"]}-m-{n}.png" alt="" />'
                   for n in im['mouths'][0])

def cam_xy(z, look):
    """kb offset (px) that puts the look point (panel fraction of a crop-1.00 centred plate) at frame centre at zoom z
    (transform origin 540,960), clamped so the plate always covers the frame"""
    x = -z * (look[0] - 0.5) * R.W; y = -z * (look[1] - 0.5) * R.H
    mx, my = (z - 1) * R.W / 2, (z - 1) * R.H / 2
    return (min(max(x, -mx), mx), min(max(y, -my), my))

def main():
    for d in (IMG, AUD, os.path.join(VID, 'compositions')):
        os.makedirs(d, exist_ok=True)
    R.ensure_upscaled()
    R.setup_registration()
    if VAR in ('C7', 'C8', 'C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17'):
        for p in ('S1-09c', 'S1-09d'):
            assert os.path.exists(R.up_path(p)), p
        for i in range(1, 9):       # the pat frames are drawn on the S1-04c plate
            R.REG[('S1-04', f'S1-04p{i}')] = R.REG[('S1-04', 'S1-04c')]
        if os.path.exists(R.up_path('S1-05p1')):    # the pat plate is 05b with its comic mark painted out: use it from the first frame
            R._c['u:S1-05b'] = (cv2.imread(R.up_path('S1-05p1')), 3.0)
        if VAR in ('C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17') and os.path.exists(R.up_path('S1-09P')):
            # S1-09P: his phone screen is cooler than the room: warm it a little, screen region only (no redraw)
            pv = cv2.imread(R.up_path('S1-09P')); hh, ww = pv.shape[:2]; f_ = pv.astype(np.float32)
            m_ = np.zeros((hh, ww), np.float32); y0, y1, x0, x1 = int(hh * .60), int(hh * .92), int(ww * .05), int(ww * .40)
            m_[y0:y1, x0:x1] = (f_[y0:y1, x0:x1, 0] > f_[y0:y1, x0:x1, 2] + 8)
            m_ = cv2.GaussianBlur(m_, (0, 0), 6)[..., None]
            f_ = f_ * (1 - m_) + np.clip(f_ * np.array([0.87, 0.99, 1.09], np.float32), 0, 255) * m_
            R._c['u:S1-09P'] = (f_.astype(np.uint8), pv.shape[1] / R.orig('S1-09P').shape[1])
        if VAR in ('C13', 'C14', 'C15', 'C16', 'C17') and os.path.exists(R.up_path('S1-03bL')):
            # S1-03bL shares the 03b plate, so no registration between them; its closed mouth baked in, as 03b
            R.REG.pop(('S1-03', 'S1-03b'), None)
            pl_ = cv2.imread(R.up_path('S1-03bL')); u_ = pl_.shape[1] / R.orig('S1-03bL').shape[1]
            bx, by, bs = json.load(open(os.path.join(LIP, 'S1-03bL', 'box.json')))['box']
            pt = cv2.imread(os.path.join(LIP, 'S1-03bL', 'closed.png'), cv2.IMREAD_UNCHANGED).astype(np.float32); al = pt[..., 3:] / 255
            pl_[by:by + bs, bx:bx + bs] = (pl_[by:by + bs, bx:bx + bs] * (1 - al) + pt[..., :3] * al).astype(np.uint8)
            R._c['u:S1-03bL'] = (pl_, u_)
        if VAR in ('C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17') and os.path.exists(os.path.join(LIP, 'S1-03b', 'closed.png')):
            # the closed mouth baked into the plate: the plate's own parted mouth showed at 0.07 to 0.17 (QA on C8)
            pl_, u_ = R.up('S1-03b'); pl_ = pl_.copy()
            bx, by, bs = json.load(open(os.path.join(LIP, 'S1-03b', 'box.json')))['box']
            pt = cv2.imread(os.path.join(LIP, 'S1-03b', 'closed.png'), cv2.IMREAD_UNCHANGED).astype(np.float32); al = pt[..., 3:] / 255
            pl_[by:by + bs, bx:bx + bs] = (pl_[by:by + bs, bx:bx + bs] * (1 - al) + pt[..., :3] * al).astype(np.uint8)
            R._c['u:S1-03b'] = (pl_, u_)
        if VAR in ('C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17'):
            log_ = {}
            for cut, p, ref in () if VAR in ('C12', 'C13', 'C14', 'C15', 'C16', 'C17') else (('S2d', 'S2-02aF', 'S2-04aF'), ('S2f', 'S2-05bF', 'S2-05aF')):
                R.REG[(cut, p)] = R.register(p, ref); log_[p] = R.REG[(cut, p)][1]
            if VAR not in ('C12', 'C13', 'C14', 'C15', 'C16', 'C17'):
              for p in ('S2-02aG', 'S2-02aH', 'S2-02aI', 'S2-02aJ', 'S2-02aK'):
                R.REG[('S2d', p)] = R.REG[('S2d', 'S2-02aF')]
              for p in ('S2-05bG', 'S2-05bH'):
                R.REG[('S2f', p)] = R.REG[('S2f', 'S2-05bF')]
            print('S2 registration', log_)
        if VAR == 'C7': R.REG[('S1-09L', 'S1-09d')] = (np.array(json.load(open(os.path.join(HERE, 'fall/look-reg.json')))['M']), dict(file='look-reg.json'))
    for p in WIGGLE:
        res, n = clean_panel(p)
        R._c['u:' + p] = (res, res.shape[1] / R.orig(p).shape[1])
        print('painted out', p, n, 'px')
    shutil.copyfile(WAV, os.path.join(AUD, 'mix.wav'))
    global PLATE
    if VAR == 'C17':
        # the tall plate's socket does not match S3-05b, so the tilt ends on the plate's plug and S3-05b cuts in as a new close
        Pl = cv2.imread(R.src_path('plate')); ph, pw = Pl.shape[:2]; win = 560; sc_ = 1080 / win; P_ = C7P['s3']
        Up = cv2.imread(R.up_path('plate')) if os.path.exists(R.up_path('plate')) else Pl
        cv2.imwrite(os.path.join(IMG, 'plate-s305.jpg'), cv2.resize(Up, (pw * 2, ph * 2), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 95])
        PLATE = dict(w=pw * sc_, h=ph * sc_, x0=0.0, y0=0.0, x1=-200 * sc_, y1=-(ph - win * 16 / 9) * sc_)
    shots = []
    for k, sh in enumerate(SHOTS):
        name, cut, a, panels, crop, look, z0, z1, mend, join, beat = sh
        b = SHOTS[k + 1][2] if k + 1 < len(SHOTS) else DUR
        jn = SHOTS[k + 1][9] if k + 1 < len(SHOTS) else 'cut'
        b1 = b + (DISS / 2 if jn == 'diss' else 0)
        a0 = a - (DISS / 2 if join == 'diss' else 0)
        imgs = []
        for p, land, xf in panels:
            fn = f'{name}-{p}.jpg'
            g, mag = export(sh, p, os.path.join(IMG, fn))
            assert g <= 2 * 2560 or p == 'S1-09d', (name, p, g)   # 09d: a 3 px right strip after registration, off frame (it only shows at zoom 1.03+, left-anchored)
            imgs.append(dict(file=fn, panel=p, land=land, xf=xf, mag=mag, mouths=export_mouths(sh, p, name)))
        shots.append(dict(name=name, a=a, a0=a0, b=b, b1=b1, z0=z0, z1=z1, mend=mend, join=join, look=look, crop=crop,
                          imgs=imgs, beat=beat, length=round(b - a, 2), rule=RULES.get(name, '')))
        print(name, a, round(b - a, 2), [(i['panel'], i['mag']) for i in imgs])
    html, tl = [], []
    for s in shots:
        sid = f'{SID}-{s["name"].lower()}'
        layers = []; top = ''
        for i, im in enumerate(s['imgs']):
            im['id'] = f'{sid}-p{i}'
            # each panel is its own layer (the id fades), with an empty mouth layer on top for the lip flap
            # (video-lip/mouths/<panel>/, board/MOUTHS-S1.md): mouth_layers() fills it when those sets exist
            over = i == 0 and len(s['imgs']) > 1 and im.get('mouths') and im['panel'] == 'S1-05b' and VAR in ('C7', 'C8', 'C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17')   # flap stays on top of the drawn pat frames
            big = VAR in ('C16', 'C17') and s['name'] == 'S2d'   # layers with an opacity tween get rastered at layout size: lay them out at 2160
            st_ = ' style="width:2160px;height:3840px;will-change:transform"' if big else ''
            layers.append(f'<div class="pl" id="{im["id"]}"{st_}><img class="panel"{st_} src="assets/img/{im["file"]}" alt="" />'
                          + ('' if over else f'<div class="mouth" id="{im["id"]}-m">{mouth_layers(s, im)}</div>') + '</div>')
            if over:
                top = f'<div class="mouth" id="{im["id"]}-m">{mouth_layers(s, im)}</div>'
        bp = next((i['panel'] for i in s['imgs'] if i['panel'] in C7P.get('blinks', {}) and os.path.exists(os.path.join(PRJ, 'video-lip', 'blinks', i['panel'], 'box.json'))), None) if VAR in ('C8', 'C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17') else None
        bl = C7P['blinks'][bp] if bp else None
        if bl:
            export_blinks(SHOTS[[x[0] for x in SHOTS].index(s['name'])], bp, s['name'])
            top += ''.join(f'<div class="mouth"><img id="{sid}-b-{n}" src="assets/img/{s["name"]}-{bp}-b-{n}.png" alt="" /></div>' for n in ('half', 'closed'))
        if VAR in ('C16', 'C17') and s['name'] == 'S3z':       # analog hands as vector shapes on the dial (ellipse: x and y radius)
            ck = json.load(open(os.path.join(HERE, 'fall/clock.json')))
            sc = 1080 / ck['size'][0]; cx, cy = ck['centre'][0] * sc, ck['centre'][1] * sc * (1920 / (ck['size'][1] * sc)); rx, ry = ck['radius'][0] * sc, ck['radius'][1] * 1920 / ck['size'][1]
            top += (f'<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">'
                    f'<g transform="translate({cx:.2f} {cy:.2f}) scale(1 {ry / rx:.4f})">'
                    f'<g id="{sid}-hh"><path d="M-7 {rx * .12:.1f} L-4.5 {-rx * .50:.1f} L0 {-rx * .56:.1f} L4.5 {-rx * .50:.1f} L7 {rx * .12:.1f} Z" fill="#2b241f"/></g>'
                    f'<g id="{sid}-mh"><path d="M-4.5 {rx * .14:.1f} L-2.6 {-rx * .76:.1f} L0 {-rx * .82:.1f} L2.6 {-rx * .76:.1f} L4.5 {rx * .14:.1f} Z" fill="#2b241f"/></g>'
                    f'<circle r="9" fill="#2b241f"/><circle r="3.2" fill="#8a7a64"/></g></svg>')
        if VAR == 'C17' and s['name'] == 'S3g':       # the tilt plate under the panels until the pull (as Scenes 2 and 3 C)
            layers.insert(0, f'<img class="plate" id="{sid}-plate" src="assets/img/plate-s305.jpg" alt="" style="position:absolute;left:0;top:0;width:{PLATE["w"]:.2f}px;height:{PLATE["h"]:.2f}px" />')
        html.append(f'<div class="shot" id="{sid}"><div class="kb" id="{sid}-kb" style="transform-origin:540px 960px">'
                    + ('<div style="position:absolute;left:0;top:0;width:2160px;height:3840px;transform:scale(0.5);transform-origin:0 0">' + ''.join(layers) + '</div>' if VAR in ('C16', 'C17') and s['name'] == 'S2d' else ''.join(layers)) + top + '</div></div>')
        tl.append(f'// {s["name"]}: {s["beat"]}')
        if s['a'] <= 0:                               # the first shot is up from frame 0 (a set at 0 lost to the init)
            tl.append(f'init(P("{sid}"), {{ opacity: 1 }});')
        else:
            tl.append(f'init(P("{sid}"), {{ opacity: 0 }});')
        if s['a'] <= 0:
            pass
        elif s['join'] == 'diss':
            tl.append(f'tl.to(P("{sid}"), {{ opacity: 1, duration: {DISS:.3f}, ease: "none" }}, {s["a0"]:.3f});')
        else:
            tl.append(f'tl.set(P("{sid}"), {{ opacity: 1 }}, {s["a"]:.3f});')
        tl.append(f'tl.set(P("{sid}"), {{ opacity: 0 }}, {s["b1"] + 0.04:.3f});')
        mend = s['mend'] or s['b1']
        mfrom = MOVE_FROM.get(s['name'], s['a0'])
        if isinstance(CAM.get(s['name']), dict):      # C7: several eased moves in a row
            cm = CAM[s['name']]; z, v = cm['z0'], cam_xy(cm['z0'], cm['l0'])
            s['cam'] = dict(z0=z, xy0=v, segs=[])
            tl.append(f'init(P("{sid}-kb"), {{ scale: {z}, x: {v[0]:.2f}, y: {v[1]:.2f} }});')
            for z1, l1, c0, c1, ease in cm['segs']:
                v1 = cam_xy(z1, l1)
                tl.append(f'tl.fromTo(P("{sid}-kb"), {{ scale: {z}, x: {v[0]:.2f}, y: {v[1]:.2f} }}, {{ scale: {z1}, x: {v1[0]:.2f}, '
                          f'y: {v1[1]:.2f}, duration: {c1 - c0:.3f}, ease: "{ease}", immediateRender: false }}, {c0:.3f});')
                s['cam']['segs'].append(dict(z=z1, xy=v1, t0=c0, t1=c1, ease=ease)); z, v = z1, v1
            s['cam'].update(z=z, xy1=v)
        elif s['name'] in CAM:                        # version C: a pan/tilt inside a small fixed zoom
            z, l0, l1, c0, c1, *zs = CAM[s['name']]          # optional 6th: the zoom at the start (a push)
            za = zs[0] if zs else z
            v0, v1 = cam_xy(za, l0), cam_xy(z, l1)
            s['cam'] = dict(z=z, z0=za, look0=l0, look1=l1, xy0=v0, xy1=v1, t0=c0, t1=c1)
            tl.append(f'init(P("{sid}-kb"), {{ scale: {za}, x: {v0[0]:.2f}, y: {v0[1]:.2f} }});')
            tl.append(f'tl.fromTo(P("{sid}-kb"), {{ scale: {za}, x: {v0[0]:.2f}, y: {v0[1]:.2f} }}, {{ scale: {z}, '
                      f'x: {v1[0]:.2f}, y: {v1[1]:.2f}, duration: {c1 - c0:.3f}, ease: "power2.inOut", '
                      f'immediateRender: false }}, {c0:.3f});')
        else:
            tl.append(f'init(P("{sid}-kb"), {{ scale: {s["z0"]} }});')
        if s['name'] not in CAM and s['z0'] != s['z1']: tl.append(f'tl.fromTo(P("{sid}-kb"), {{ scale: {s["z0"]} }}, {{ scale: {s["z1"]}, duration: {mend - mfrom:.3f}, '
                  f'ease: "{EASE or ("power2.inOut" if s["mend"] else "none")}", immediateRender: false }}, {mfrom:.3f});')
        for i, im in enumerate(s['imgs']):
            if i == 0 and not (VAR == 'C17' and s['name'] == 'S3g'):      # S3g: the plate shows first, the panels land on it
                continue
            tl.append(f'init(P("{im["id"]}"), {{ opacity: 0 }});')
            if im['xf'] > 0:
                tl.append(f'tl.to(P("{im["id"]}"), {{ opacity: 1, duration: {im["xf"]:.3f}, ease: "sine.inOut" }}, '
                          f'{im["land"] - im["xf"]:.3f});')
            else:
                tl.append(f'tl.set(P("{im["id"]}"), {{ opacity: 1 }}, {im["land"]:.3f});')
        if bl:                                         # a blink: half 2 frames, closed 2, half 2
            for n in ('half', 'closed'):
                tl.append(f'init(P("{sid}-b-{n}"), {{ opacity: 0 }});')
            for t in bl:
                f = round(t * FPS)
                for n, a_, b_ in (('half', f, f + 2), ('closed', f + 2, f + 4), ('half', f + 4, f + 6)):
                    tl.append(f'tl.set(P("{sid}-b-{n}"), {{ opacity: 1 }}, {snap(a_ / FPS):.3f});')
                    tl.append(f'tl.set(P("{sid}-b-{n}"), {{ opacity: 0 }}, {snap(b_ / FPS):.3f});')
        if VAR == 'C17' and s['name'] == 'S3g':
            tl.append(f'init(P("{sid}-plate"), {{ x: {PLATE["x0"]:.2f}, y: {PLATE["y0"]:.2f} }});')
            tl.append(f'tl.fromTo(P("{sid}-plate"), {{ x: {PLATE["x0"]:.2f}, y: {PLATE["y0"]:.2f} }}, {{ x: {PLATE["x1"]:.2f}, y: {PLATE["y1"]:.2f}, duration: {C7P["s3"]["tilt"][1] - C7P["s3"]["tilt"][0]:.3f}, ease: "sine.inOut", immediateRender: false }}, {C7P["s3"]["tilt"][0]:.3f});')
        if VAR in ('C16', 'C17') and s['name'] == 'S3z':       # the hands: hour 3 to 6, minute 3 full turns, eased in and out; per-frame, seek-safe
            import math as _m
            f0, f1 = round(s['a'] * FPS), round(s['b'] * FPS)
            for f in range(f0, f1 + 1):
                u = (f - f0) / (f1 - f0); e = (1 - _m.cos(_m.pi * u)) / 2
                tl.append(f'tl.set(P("{sid}-hh"), {{ attr: {{ transform: "rotate({90 + 90 * e:.2f})" }} }}, {snap(f / FPS):.3f});')
                tl.append(f'tl.set(P("{sid}-mh"), {{ attr: {{ transform: "rotate({1080 * e:.2f})" }} }}, {snap(f / FPS):.3f});')
            tl.append(f'gsap.set(P("{sid}-hh"), {{ attr: {{ transform: "rotate(90)" }} }});')
        for im in s['imgs']:                          # lip flap: one state visible per frame, changes only
            if not im.get('mouths'):
                continue
            names, t0, states = im['mouths']; cur = None
            for n in names:
                tl.append(f'init(P("{im["id"]}-m-{n}"), {{ opacity: 0 }});')
            for f in range(int(round(s['a'] * FPS)), int(round(s['b'] * FPS))):
                k = int(round((f / FPS - t0) * FPS))
                n = (states[k] if isinstance(states[k], str) else STATE_NAMES[states[k]]) if 0 <= k < len(states) else 'closed'
                if VAR == 'C8' and im['panel'] == 'S1-09d' and n == 'open':
                    # the open mouth tips into snapping (taste review on C7), but without it the flap is one still shape:
                    # keep it only on the widest vowels (runs of 4 frames or more)
                    r0 = r1 = k
                    while r0 > 0 and states[r0 - 1] == states[k]: r0 -= 1
                    while r1 + 1 < len(states) and states[r1 + 1] == states[k]: r1 += 1
                    if r1 - r0 + 1 < 4:
                        n = 'round'
                if VAR == 'C8' and im['panel'] == 'S1-09d' and n == 'slight':
                    n = 'closed'         # slight is the same drawing as round here: the lips meet on the dips, so the flap moves
                if VAR in ('C16', 'C17') and im['panel'] in ('S1-03bL', 'S1-03b') and any(i_['panel'] == 'S1-03t1' for i_ in s['imgs']):
                    t1f = round(next(i_['land'] for i_ in s['imgs'] if i_['panel'] == 'S1-03t1') * FPS)      # no mouth pop into or out of the turn
                    t8f = round(next(i_['land'] for i_ in s['imgs'] if i_['panel'] == 'S1-03b') * FPS)
                    if (im['panel'] == 'S1-03bL' and f >= t1f - 1) or (im['panel'] == 'S1-03b' and f <= t8f):
                        n = 'closed'
                if VAR in ('C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17') and im['panel'] == LINE3_PANEL and 0 <= k < len(states):
                    n = line3_mouth(states, k, im['panel'])
                if n not in names:
                    n = 'closed'
                if n != cur:
                    if cur:
                        tl.append(f'tl.set(P("{im["id"]}-m-{cur}"), {{ opacity: 0 }}, {f / FPS:.4f});')
                    tl.append(f'tl.set(P("{im["id"]}-m-{n}"), {{ opacity: 1 }}, {f / FPS:.4f});')
                    if f == 0:           # a set at 0 is lost on frame 0: the plate's own mouth showed for one frame
                        tl.append(f'gsap.set(P("{im["id"]}-m-{n}"), {{ opacity: 1 }});')
                    cur = n
    # the grade: after he leaves the room dims, cools and loses a little colour, slowly, settling on the half smile.
    # Opacity-only overlays (a CSS filter tween rendered fully grey frames in HyperFrames).
    tl.append('// grade: dim, cool and desaturate after the door')
    for gid in ('dim', 'cool', 'desat'):
        tl.append(f'init(P("{SID}-{gid}"), {{ opacity: 0 }});')
        tl.append(f'tl.fromTo(P("{SID}-{gid}"), {{ opacity: 0 }}, {{ opacity: 1, duration: {GRADE_END - DOOR:.3f}, '
                  f'ease: "sine.inOut", immediateRender: false }}, {DOOR:.3f});')
    if VAR in ('C14', 'C15', 'C16', 'C17'):          # the grade fades back out over Scene 2's first shot: her skin as the plate
        g0, g1 = C7P['s2']['grade_out']
        for gid in ('dim', 'cool', 'desat'):
            if g1 == g0:      # C15: the grade drops on the hard cut (a sad look must not brighten)
                tl.append(f'tl.set(P("{SID}-{gid}"), {{ opacity: 0 }}, {g0:.3f});'); continue
            tl.append(f'tl.fromTo(P("{SID}-{gid}"), {{ opacity: 1 }}, {{ opacity: 0, duration: {g1 - g0:.3f}, ease: "sine.inOut", immediateRender: false }}, {g0:.3f});')
    if VAR in ('C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17'):          # a short dark dip over a big framing change: the cut happens under it, the sound carries on
        P_ = C7P['s2']; n_ = P_['dip_frames'] / FPS
        tl.append(f'init(P("{SID}-dip"), {{ opacity: 0 }});')
        for t in P_['dips']:
            tl.append(f'tl.fromTo(P("{SID}-dip"), {{ opacity: 0 }}, {{ opacity: {P_["dip_depth"]}, duration: {n_:.3f}, ease: "sine.inOut", immediateRender: false }}, {t - n_:.3f});')
            tl.append(f'tl.fromTo(P("{SID}-dip"), {{ opacity: {P_["dip_depth"]} }}, {{ opacity: 0, duration: {n_:.3f}, ease: "sine.inOut", immediateRender: false }}, {t:.3f});')
    comp = f'''<!doctype html>
<html>
  <head>
    <meta charset="UTF-8" />
  </head>
  <body>
    <template>
      <style>
        [id="{SID}-root"] {{ position: absolute; inset: 0; background: #000; }}
        .stage {{ position: absolute; inset: 0; overflow: hidden; }}
        .shot, .kb {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
        .shot {{ overflow: hidden; }}
        .pl, .mouth {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
        .mouth img {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; display: block; opacity: 0; }}
        .kb img.panel {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; display: block; }}
        .gr {{ position: absolute; inset: 0; pointer-events: none; }}
        .dim {{ background: rgba(0, 0, 0, 0.14); }}
        .cool {{ background: rgba(40, 70, 130, 0.14); mix-blend-mode: multiply; }}
        .desat {{ background: rgba(128, 128, 128, 0.22); mix-blend-mode: saturation; }}
      </style>
      <div id="{SID}-root" data-composition-id="{SID}" data-width="1080" data-height="1920">
        <div class="stage">
{chr(10).join(html)}
        </div>
        <div class="gr cool" id="{SID}-cool"></div>
        <div class="gr desat" id="{SID}-desat"></div>
        <div class="gr dim" id="{SID}-dim"></div>
        {'<div class="gr" style="background:#000" id="' + SID + '-dip"></div>' if VAR in ('C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17') else ''}
      </div>
      <script>
        window.__timelines = window.__timelines || {{}};
        (function () {{
          const P = (id) => document.querySelector('[id="' + id + '"]');
          const tl = gsap.timeline({{ paused: true }});
          const init = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};
          {(chr(10) + "          ").join(tl)}
          tl.set({{}}, {{}}, {DUR:.3f});
          window.__timelines["{SID}"] = tl;
        }})();
      </script>
    </template>
  </body>
</html>
'''
    open(os.path.join(VID, 'compositions', f'{SID}.html'), 'w').write(comp)
    index = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>everyday-ai-totli-zabaan-hi s1 test {VAR}</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
#root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR:.3f}" data-width="1080" data-height="1920">
<div id="sc-{SID}" data-composition-id="{SID}" data-composition-src="compositions/{SID}.html" data-start="0" data-duration="{DUR:.3f}" data-track-index="2" data-width="1080" data-height="1920"></div>
<audio id="mix" src="assets/audio/mix.wav" data-start="0" data-duration="{DUR:.3f}" data-track-index="20" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
window.__timelines["main"] = tl;
</script>
</body>
</html>
'''
    open(os.path.join(VID, 'index.html'), 'w').write(index)
    for f in ('hyperframes.json', 'package.json'):
        shutil.copyfile(os.path.join(PRJ, 'video', f), os.path.join(VID, f))
    json.dump(dict(id=f'video-s1test-{VAR}', name=f'video-s1test-{VAR}', createdAt='2026-11-03T00:00:00.000Z'),
              open(os.path.join(VID, 'meta.json'), 'w'))
    json.dump(shots, open(os.path.join(HERE, f's1-test-{VAR}-shots.json'), 'w'), indent=1, default=str)
    if '--mid' in sys.argv:
        md = os.path.join(HERE, f's1test-{VAR}-mid'); os.makedirs(md, exist_ok=True)
        for s in shots:
            for i in range(1, len(s['imgs'])):
                if s['imgs'][i]['xf'] <= 0:
                    continue
                A = cv2.imread(os.path.join(IMG, s['imgs'][i - 1]['file'])).astype(np.float32)
                B = cv2.imread(os.path.join(IMG, s['imgs'][i]['file'])).astype(np.float32)
                cv2.imwrite(os.path.join(md, f'{s["name"]}-{i}.jpg'), (A * 0.5 + B * 0.5).astype(np.uint8))

if __name__ == '__main__':
    main()
