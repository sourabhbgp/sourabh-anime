#!/usr/bin/env python3
"""Reel 8, Scene 1 emotion test (2026-11-03): cues-S1T.json from audio-s1-s3/cues-A.json (Scene 1 = v3f).

Same takes, same layers, same levels; no music. Only TIME changes (gaps inserted between existing takes, no word cut):
  G1 +2.4 s at 14.00 (after the pill box hit settles, before "Haan bhai"): about 3 s of room only on her shame
  G2 +1.0 s at 20.00 (after "Nurse didi aa jayengi", before the door creak): her empty hand, him walking out
  G3 +1.1 s at 20.30 (after the door, before her first pat on the empty bed)
and the scene ends with a 4.9 s longer room hold (waiting look, half smile).
Opening without the dive: line 1 is close from its first word (no through-the-glass chain), the street is the window
wash from frame 0 (the glass sweep moved before frame 0), the far road / crows / scooter (street-only layers) are gone,
the fan is up from frame 0. The fan rattle (19.6 s source) fades out 20.6 to 22.8.
Run: python3 build_cues_s1test.py A (or B), then from the repo root
  .venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s1-test/mix_s1test.py cues-S1TA.json (or cues-S1TB.json)
A and B differ only in the end hold (B's half smile holds 4.65 s, so its room tail is 2.75 s longer).
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(os.path.join(HERE, '..', 'audio-s1-s3', 'cues-A.json')))
S1_END = 23.84
VAR = sys.argv[1] if len(sys.argv) > 1 else 'B'          # 'A', 'B' (pass 1) or 'A2', 'B2' (pass 2)
PASS2 = VAR.endswith('2') or VAR.startswith('C')
if VAR in ('C7', 'C8', 'C9'):
    # C8 adds: pat sounds on the slowed p7 contacts (build/c8-plan.json), scene 1.60 s longer after the voices (three slow pats)
    # C7 (2026-11-04): C6 with the drawn fall at 1.4 s (+0.64 s before the land; knock and rattle go by the drawn frames,
    # build/c7-plan.json) and his new look (+1.41 s between the hit and line 3); everything from line 3 on +2.05 s
    GAPS = [(2.6, 0.6), (3.0, 0.5), (3.3, 0.45), (11.84, 0.8), (12.30, 0.84), (14.20, {'C7': 1.41, 'C8': 2.01, 'C9': 3.01}[VAR]), (17.00, 1.8), (20.00, 2.1), (20.30, 1.85)]
    DUR = {'C7': 35.30, 'C8': 37.50, 'C9': 38.50}[VAR]
    B1_ONSET = 0.15
elif VAR == 'C6':
    # C6 (2026-11-04): C5 without the three gaps after the hit (14.00 +1.4, 14.10 +0.25, 14.20 +1.0): the floor shot holds
    # as his look for the base 2.0 s of room, then line 3; everything after -2.65 s
    GAPS = [(2.6, 0.6), (3.0, 0.5), (3.3, 0.45), (11.84, 0.8), (12.30, 0.2), (17.00, 1.8), (20.00, 2.1), (20.30, 1.85)]
    DUR = 33.25
    B1_ONSET = 0.15
elif VAR == 'C5':
    # C5 (2026-11-04, Sourabh on C4): as C4 but the pats come sooner after the door (1.85 s, was 3.65): he leaves, she
    # pats the empty place, then her sad look after him holds to the end (the half smile S1-13b is dropped)
    GAPS = [(2.6, 0.6), (3.0, 0.5), (3.3, 0.45), (11.84, 0.8), (12.30, 0.2), (14.00, 1.4), (14.10, 0.25), (14.20, 1.0),
            (17.00, 1.8), (20.00, 2.1), (20.30, 1.85)]
    DUR = 35.90
    B1_ONSET = 0.15
elif VAR == 'C4':
    # C4 (2026-11-04, round 20b): C3 plus 1.0 s before line 3 (his angry look with a push, then he looks at her) and
    # 0.8 s more room after it (the travel lands on her, then her shame hold)
    GAPS = [(2.6, 0.6), (3.0, 0.5), (3.3, 0.45), (11.84, 0.8), (12.30, 0.2), (14.00, 1.4), (14.10, 0.25), (14.20, 1.0),
            (17.00, 1.8), (20.00, 2.1), (20.30, 3.65)]    # 20.00: +0.6 for the drawn finger release
    DUR = 37.70
    B1_ONSET = 0.15
elif VAR == 'C3':
    # C3 (2026-11-04, new fall drawings): C2 plus 0.2 s between the knock and the floor hit (the box tips off the tray
    # edge as drawn in-betweens) and 0.25 s after the hit (her startled face, then his irritated look, before line 3);
    # one new rattle as the box tips
    GAPS = [(2.6, 0.6), (3.0, 0.5), (3.3, 0.45), (11.84, 0.8), (12.30, 0.2), (14.00, 1.4), (14.10, 0.25), (17.00, 1.0),
            (20.00, 1.5), (20.30, 3.65)]
    DUR = 35.30
    B1_ONSET = 0.15
elif VAR == 'C2':
    # C2 (2026-11-04, Sourabh: the plate push must read): C plus 0.5 s before the scrape (04a, her hand on the rim, held
    # 0.95 s) and 0.45 s after it (04b, the moved plate, held 0.9 s), then the pat; a clearer 0.36 s scrape (A-18)
    GAPS = [(2.6, 0.6), (3.0, 0.5), (3.3, 0.45), (11.84, 0.8), (14.00, 1.4), (17.00, 1.0), (20.00, 1.5), (20.30, 3.65)]
    DUR = 34.85
    B1_ONSET = 0.15
elif VAR == 'C':
    # version C (2026-11-04): pass 2 plus room for the camera travels: 0.6 s after line 1 (the travel lands on her,
    # then holds) and 0.8 s after line 2 (her face after "Kuch samajh nahi aa raha!", then her reach)
    GAPS = [(2.6, 0.6), (11.84, 0.8), (14.00, 1.4), (17.00, 1.0), (20.00, 1.5), (20.30, 3.65)]
    DUR = 33.90
    B1_ONSET = 0.15
elif PASS2:
    # pass 2 (2026-11-04, Opus + Codex reviews): his first word at 0.15; 1.4 s of room after the hit, then 1.0 s AFTER
    # "Yahan toh roz ka yahi hai" (she absorbs it); 1.5 s after "Nurse didi" (the release lands in silence, then he
    # walks); 3.65 s between the door and the first pat (he leaves, her look, then the pats); room runs on at the end.
    GAPS = [(14.00, 1.4), (17.00, 1.0), (20.00, 1.5), (20.30, 3.65)]
    DUR = 32.50
    B1_ONSET = 0.15
else:
    GAPS = [(14.00, 2.4), (20.00, 1.0), (20.30, 1.1)]
    DUR = {'A': 30.25, 'B': 33.00}[VAR]
    B1_ONSET = 0.5

def sh(t):
    return round(t + sum(g for p, g in GAPS if t >= p), 3)

c['version'] = 'S1T' + VAR
c['_note'] = 'Scene 1 emotion test (picture planned by her reactions). Built by build_cues_s1test.py from cues-A.json; never edit by hand.'
c['gaps'] = GAPS
c['dur'] = DUR
c['end_fade'] = [DUR - 1.0, DUR] if VAR in ('C7', 'C8', 'C9') else [DUR - 0.03, DUR] if PASS2 else [DUR - 0.6, DUR]   # pass 2: no story-ending fade (Scene 2 follows); C7 ends with Scene 1
if VAR in ('C7', 'C8', 'C9'):
    c['end_knots'] = [[DUR - 1.0, 0], [DUR - 0.5, -7], [DUR - 0.2, -18], [DUR, -70]]
c.pop('music', None)
for k in ('new_times', 'scene_times', '_review', '_tail_note'):
    c.pop(k, None)

# voices: Scene 1 only, line 1 close from its first word
vs = []
for v in c['voices']:
    if v['onset'] >= S1_END:
        continue
    v['onset'] = B1_ONSET if v['id'] == 'b1' else sh(v['onset'])
    if v['id'] == 'b1':
        for k in ('out', 'in', 'xfade'):
            v.pop(k, None)
        v.update(hp=80, lp=None, room='bedroom', wet_under=19)
    vs.append(v)
c['voices'] = vs

# outside: only the street, as the window wash from frame 0
O = c['outside']
O['sweep'].update(t0=-0.6, t1=-0.05)
O['gone_by'] = 0.0
O['wash']['glide'] = 0.05
O['wash']['late_from'] = [sh(x) for x in O['wash']['late_from']]
O['wash'].pop('ride', None)
O['layers'] = [L for L in O['layers'] if L.get('wash')]

# inside
for L in c['inside']:
    if L['id'] == 'fan':
        L['t'] = 0.0
        L['fade'] = [[0.0, -60], [0.1, 0]]
        L['hold_lift'] = [[sh(a), d] for a, d in L['hold_lift']]
    if L['id'] == 'tick':
        # its 19.6 s source (from 3.4) ends at 23.0; the mixer calibrates it over 2 to 9 s, so it keeps its entry
        # and fades out slowly under the finger hold instead (barely there, A-40)
        L['fade'] = [[3.4, -60], [4.2, 0], [20.6, 0], [22.8, -60]]
c['dip'] = [sh(x) for x in c['dip']]

# foley: Scene 1 only
hits = []
for h in c['foley']['hits']:
    if h['t'] >= S1_END:
        continue
    t0 = h['t']; h['t'] = sh(t0)
    for k in ('tail_out', 'fade'):
        if k in h:
            h[k] = [sh(x) if not isinstance(x, list) else [sh(x[0]), x[1]] for x in h[k]]
    if 'measure_win' in h:
        h['measure_win'] = [sh(x) for x in h['measure_win']]
    if VAR in ('C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8', 'C9') and h['id'] == 'scrape':
        h.update(file='media/sfx/hook-v3/fx-plate-scrape-c2.wav', level=-18, align='onset',
                 what='her weak push: the steel plate slides a few cm on the tray (04a to 04b cut on it)')
    hits.append(h)
c['foley']['hits'] = hits
if VAR in ('C3', 'C4', 'C5', 'C6', 'C7', 'C8', 'C9'):
    knock = next(h for h in hits if h['id'] == 'knock')
    hits.append(dict(knock, id='rattle', file='media/sfx/hook-v3/fx-pillbox-rattle.wav', t=sh(12.22), level=-27,
                     what='the box tips off the tray edge: tablets rattle inside it (fall in-between 5)'))
    if VAR in ('C7', 'C8', 'C9'):     # sync to the drawn frames (build/c7-plan.json): hand on box = knock, box leaves tray = rattle
        P = json.load(open(os.path.join(HERE, '..', 'build', f'{VAR.lower()}-plan.json'))); fl = P['fall']
        s_ = fl['g'] if os.path.exists(os.path.join(HERE, '..', 'board', 'ekonte', 'S1-07g8.png')) else fl['f']
        land = [fl['start']]
        for x in fl['holds']:
            land.append(land[-1] + x / 30)
        snap = lambda t: round(round(t * 30) / 30, 3)
        tk, tr = snap(land[s_['contact'] - 2]), snap(land[s_['leave'] - 2])
        for h in hits:
            if h['id'] == 'knock': h['t'] = tk
            if h['id'] == 'rattle': h['t'] = tr
            if VAR in ('C8', 'C9'):     # the pats follow the slowed p7 contacts
                pt = {'pat1': P['pat_B']['t'], 'pat2': P['pat_C']['t'], 'pat3': P['pat_L']['t'][0], 'pat4': P['pat_L']['t'][1], 'pat5': P['pat_L']['t'][2]}
                if h['id'] in pt:
                    d_ = pt[h['id']] - h['t']; h['t'] = round(pt[h['id']], 3)
                    if 'tail_out' in h: h['tail_out'] = [round(x + d_, 3) for x in h['tail_out']]   # else the moved pat lands after its own fade
                if h['id'] in P.get('pat_levels', {}): h['level'] = P['pat_levels'][h['id']]
        c['dip'][0], c['dip'][1] = round(tk - 0.16, 2), round(tk - 0.04, 2)   # the dip stays just before the knock
    hits.sort(key=lambda h: h['t'])

c['whisper_segments'] = [[n, max(0.0, sh(a) - (0.5 - B1_ONSET if n == 'beta 1' else 0)), sh(min(b, 19.97)) + max(0.0, b - 19.97)] for n, a, b in c['whisper_segments'] if a < S1_END]
c['hold_after_hit'] = [sh(13.1), sh(14.25)]
c['qa_windows'] = [['S1 test', 0.0, DUR], ['silence after the hit', sh(13.4), sh(14.39)], ['after the door', sh(20.05), DUR]]
c['camera'] = {'note': 'no dive: the room from frame 0'}
json.dump(c, open(os.path.join(HERE, f'cues-S1T{VAR}.json'), 'w'), indent=1)
print('voices', [(v['id'], v['onset']) for v in vs])
print('hits', [(h['id'], h['t']) for h in hits])
print('whisper', c['whisper_segments'], 'dip', c['dip'])
