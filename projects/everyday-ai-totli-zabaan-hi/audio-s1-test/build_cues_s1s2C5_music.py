#!/usr/bin/env python3
"""Scenes 1 and 2 C5 with background music (2026-11-04, Sourabh: sad, Indian-coloured, not "In This Moment"; music in the
hook allowed). Three variants of cues-S1S2C5.json, picture unchanged (remuxed onto render/s1-s2-C5.mp4):
  M1 music/tracks/indian-sad-solo-flute.m4a  (PoorArtistt, Pixabay licence): file 2.0 s on (the lonely flute over the pad,
     before the strings enter at 0:48)
  M2 music/tracks/indian-one-last-meeting.m4a (DKFILMS, Pixabay licence): file 44.0 s on (its quiet middle: soft flute and
     piano, a natural rest near 1:00 that falls after the pats)
  M3 music/tracks/indian-dhaka.m4a (Kevin MacLeod, CC BY 4.0): file 0.0 s on (the drone and first sarod phrases, before
     its lift at 0:50)
Spotting (reel-sound / sound-mix, sad-reel rules): silent under lines 1 and 2 and the fall; enters softly after the floor
hit (16.05, 3 s fade in) under her embarrassed glance; under his lines 3 and 4 it ducks a further 8 dB (texture under the
words); rises gently (2 s) into the empty-bed pats and again into Scene 2's reach; settles 2 dB for the ma; the file's own
1 s end fade closes it. One continuous section per track, no loop. Level: env 0 dB = A-12 over Scene 2's reach.
Run: python3 build_cues_s1s2C5_music.py, then mix_s1test.py cues-S1S2C5M1.json (M2, M3).
"""
import json, os, copy, sys
V = 'C9' if 'C9' in sys.argv[1:] else 'C8' if 'C8' in sys.argv[1:] else 'C7' if 'C7' in sys.argv[1:] else 'C6' if 'C6' in sys.argv[1:] else 'C5'      # C6: the picture base after the wide look was dropped (-2.65 s from line 3)
HERE = os.path.dirname(os.path.abspath(__file__))
base = json.load(open(os.path.join(HERE, f'cues-S1T{V}.json' if V in ('C7', 'C8', 'C9') else f'cues-S1S2{V}.json')))
TRACKS = {
    'M1': ('music/tracks/indian-sad-solo-flute.m4a', 2.0, '"sad solo flute music" by PoorArtistt (Pixabay), file 0:02 on'),
    'M2': ('music/tracks/indian-one-last-meeting.m4a', 44.0, '"One Last Meeting (Flute with Piano)" by DKFILMS (Pixabay), file 0:44 on'),
    'M3': ('music/tracks/indian-dhaka.m4a', 0.0, '"Dhaka" by Kevin MacLeod (CC BY 4.0), file 0:00 on'),
    # round 2 (Sourabh rejected M1 to M3, kept the entry): music/v2/NOTES.md
    'M4': ('music/v2/tracks/pix-268752-sad-violin-indian-film-music.mp3', 66.0,
           '"Sad Violin - Indian Film Music" by DKFILMS (Pixabay), file 1:06 on (the suggested 1:00 starts with a 2 s '
           'near-silence at 1:04, which would fall right after the entry)'),
    'M5': ('music/v2/tracks/pix-152865-indian-classical-tanpura-sarangi.mp3', 0.5,
           '"Indian Classical - Tanpura & Sarangi" by bineleyas (Pixabay), file 0:00.5 on (sarangi over the tanpura drone)'),
    # round 3: Gemini Lyria, made for this scene (no credit needed); both loud (-15 LUFS) with wide dynamics, so they sit
    # 3 dB lower overall (A-15 at the reach) and duck 10 dB under his lines; the quiet opening falls under lines 3 and 4
    # and each track's first swell (L1 at 0:16, L3 at 0:24) lands where the cue rises anyway (the pats, the reach)
    'M6': ('music/lyria/L1-sarangi-tanpura.mp3', 0.0, 'Lyria "L1 sarangi over tanpura", file 0:00 on'),
    'M7': ('music/lyria/L3-cello-esraj-darbari.mp3', 0.0, 'Lyria "L3 cello and esraj, raga Darbari", file 0:00 on'),
    # round 4: the earlier pick, for comparison
    'M8': ('media/music/candidates/in-this-moment.mp3', 2.0,
           '"In This Moment" by Scott Buckley (CC BY 4.0), file 0:02 on: the quiet solo-piano opening, building slowly, '
           'before its first lift at 0:53 (v2 mix-A used 0:21.5 on, louder)'),
}
SOFT = {'M6': (-15.0, -10.0), 'M7': (-15.0, -10.0)}      # (cal_level, duck under Beta) overrides
ONLY = [a for a in sys.argv[1:] if a.startswith('M')]
if V in ('C7', 'C8', 'C9'):
    # C7, Scene 1 only: bounce + 0.30; rises into the empty-bed pats; the same level as M8 (the same file window 0:21 to 0:25
    # at A-12, cal_src, since Scene 2's reach is not in this mix); the mix's own 1 s end fade closes it
    PL = json.load(open(os.path.join(HERE, '..', 'build', f'{V.lower()}-plan.json')))
    ENTRY = round(PL['look']['bounce'] + 0.30, 2); P0 = round(28.45 + PL['shift'], 2); END = PL['dur']; S2 = END + 1.35; MA = S2 + 6.05; CAL = None
elif V == 'C6':
    # C6: enters softly on the floor shot after the bounce (his look, room only), before "Haan bhai" (16.95)
    ENTRY = 15.60; P0, S2, MA, END, CAL = 28.45, 34.60, 40.65, 45.34, [34.60, 38.65]
else:
    ENTRY = 16.05; P0, S2, MA, END, CAL = 31.10, 37.25, 43.30, 47.99, [37.25, 41.30]
ENV = [[0, -100], [ENTRY - 0.01, -100], [ENTRY, -60], [ENTRY + 3.0, -6],     # 3 s fade in, low
       [P0, -6], [P0 + 2.0, -1],                                              # rise into the pats (2 s)
       [S2 - 2.25, -2], [S2, -2], [S2 + 2.0, 0],                              # Scene 2: rise into the reach
       [MA, 0], [MA + 1.5, -2], [END + 1, -2]]                                # the ma, a little lower
for k, (f, off, what) in TRACKS.items():
    if ONLY and k not in ONLY:
        continue
    c = copy.deepcopy(base)
    c['version'] = f'S1T{V}{k}' if V in ('C7', 'C8', 'C9') else f'S1S2{V}{k}'
    c['music'] = {'file': f, 'file_offset': off, 't': ENTRY, 'lp': None, 'what': what, 'cal_win': CAL,
                  'cal_level': -12.0, 'width': 0.7, 'duck': {'b': -8.0, 'm': -4.0}, 'duck_in': 0.5, 'duck_out': 1.5,
                  'env': ENV, 'marks': [[ENTRY, 'music enters softly after the floor hit (3 s)'],
                                        [P0, 'rises into the empty-bed pats'], [S2, 'rises into her reach']]}
    if V in ('C7', 'C8', 'C9'):
        c['music']['cal_src'] = [19.0, 23.05]      # seconds after file_offset: file 0:21 to 0:25, M8's cal_win
        c['music'].pop('cal_win')
    if k in SOFT:
        c['music']['cal_level'], c['music']['duck']['b'] = SOFT[k]
    json.dump(c, open(os.path.join(HERE, f'cues-S1T{V}{k}.json' if V in ('C7', 'C8', 'C9') else f'cues-S1S2{V}{k}.json'), 'w'), indent=1)
    print(k, f, off)
