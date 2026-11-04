#!/usr/bin/env python3
"""Scenes 1 and 2 C17, ONE mix (2026-11-04): Scene 1 = cues-S1TC9M8.json as it is (times, levels, music entry 16.24), Scene 2's foley from
cues-S1S2C6.json at the drawn contacts (build/c10-plan.json s2.sync), the long fan and street so the room runs on across the join, music
one continuous section: file 0:02 on, ends about 0:38, before the lift at 0:53. Fullest, still quiet, on her helpless hold (S2-04c).
Run: python3 build_cues_s1s2C17.py, then mix_s1test.py cues-S1S2C17M8.json"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(os.path.join(HERE, 'cues-S1TC9M8.json')))
c6 = json.load(open(os.path.join(HERE, 'cues-S1S2C6.json')))
P = json.load(open(os.path.join(HERE, '..', 'build', 'c17-plan.json'))); S = P['s2']; DUR = P['dur']
c['version'] = 'S1S2C17M8'; c['dur'] = DUR; c['end_fade'] = [DUR - 1.0, DUR]
c['end_knots'] = [[DUR - 0.8, 0], [DUR - 0.4, -7], [DUR - 0.15, -18], [DUR, -70]]
LATE = P.get('s1_late', 0.0)      # Scene 1 C17: the empty doorway adds 1.00 s after the door
for h in c['foley']['hits']:
    if h['id'] in ('pat3', 'pat4', 'pat5'):
        h['t'] = round(h['t'] + LATE, 3)
    if h['id'] == 'door':          # the door does not close: a soft creak of it pulled wider, no thud, no latch
        h.update(t=S['door_t'], file='media/sfx/hook-v3/fx-door-creak-open.wav', level=-24, what='he pulls the door wider: a soft creak (door181a, 0.08 to 0.66 s, high-passed)')
for L in c['inside']:
    if 'hold_lift' in L:
        L['hold_lift'] = [[a + LATE, d] for a, d in L['hold_lift']]
    if L['id'] == 'fan':
        L['file'] = 'media/sfx/s2-s3/fan-air-s1s3-long.wav'
for L in c['outside']['layers']:
    if L['id'] == 'street':
        L['file'] = 'media/sfx/s2-s3/amb-street-base-80.wav'
for h in c6['foley']['hits']:
    if h['id'] in S['sync']:
        h = dict(h); d = S['sync'][h['id']] - h['t']; h['t'] = S['sync'][h['id']]
        for k in ('tail_out', 'measure_win'):
            if k in h: h[k] = [round(x + d, 3) for x in h[k]]
        c['foley']['hits'].append(h)
# Scene 3: the approved takes and foley from cues-S1S3C4.json at the picture events
c4 = json.load(open(os.path.join(HERE, 'cues-S1S3C4.json'))); P3 = P['s3']
for v in c['voices']:      # "roz ka" (take 1.76 to 2.12): a small lift so the word stays clear in the mix
    if v['id'] == 'b3':
        o = v['onset'] - 0.03
        v['ride'] = [[o + 1.70, 0], [o + 1.75, 2.5], [o + 2.10, 2.5], [o + 2.16, 0]]
for v in c4['voices']:
    if v['id'] in P3['voices']:
        v = dict(v); v['onset'] = P3['voices'][v['id']]; c['voices'].append(v)
for h in c4['foley']['hits']:
    if h['id'] in P3['sync']:
        h = dict(h); d = P3['sync'][h['id']] - h['t']; h['t'] = P3['sync'][h['id']]
        for k in ('tail_out', 'measure_win'):
            if k in h: h[k] = [round(x + d, 3) for x in h[k]]
        if 'fade' in h: h['fade'] = [[round(a + d, 3), b_] for a, b_ in h['fade']]
        c['foley']['hits'].append(h)
tk = next(h for h in c6['foley']['hits'] if h['id'] == 's2-tick')
for i in range(8):      # soft tick under the clock, fading
    c['foley']['hits'].append(dict(tk, id=f'clock{i}', t=round(50.25 + i * 0.27, 3), level=-30 - i * 1.6, pitch=1.0 + 0.04 * (i % 3), what='soft clock tick'))
for i, (t_, l_) in enumerate(((55.05, -36), (55.55, -35), (55.8, -34), (56.2, -33), (56.45, -32), (56.62, -31), (56.85, -30), (57.0, -28), (57.1, -27), (57.22, -26))):
    c['foley']['hits'].append(dict(tk, id=f'gtick{i}', t=t_, level=l_, pitch=1.0 - 0.05 * (i % 3), what='faint glass tick under the tremble, uneven, rising'))
c['outside']['wash']['ride'] = [[P3['wait'], 0.0], [P3['back'], -6.0]]
c['whisper_segments'] += [['beta 5', P3['ohho'], P3['wide']], ['mummy 2', P3['call'], P3['voices']['b7']], ['beta 7', P3['voices']['b7'] - 0.1, P3['bye']]]
c['foley']['hits'].sort(key=lambda h: h['t'])
J, REACH, PEAK, OUT = S['join'], S['b_in'], S['peak'], S['out']
m = c['music']; E = m['t']; P0 = 28.45 + P['shift'] + LATE
m['env'] = [[0, -100], [E - 0.01, -100], [E, -60], [E + 3.0, -6], [P0, -6], [P0 + 2.0, -1], [J - 2.25, -2], [REACH, -2], [REACH + 0.8, 2],
            [S['c_in'] + 0.3, 2], [S['d_in'] + 0.2, -3], [PEAK - 1.4, -2], [PEAK, 2.5], [OUT - 0.4, 2.5], [OUT + 0.6, -3], [49.9, -3], [52.40, -60], [52.41, -100], [73.99, -100], [74.0, -60], [77.0, -8], [79.6, -6], [DUR + 1, -6]]
m.update(file='media/music/s1s3-c17-in-this-moment.wav', file_offset=0, what='"In This Moment" (Scott Buckley, CC BY 4.0): file 0:02 to 0:38, then held silent, returning from file 0:38 at 74.00; never reaches the lift at 0:53')
m['marks'] = [[E, 'music enters softly after the floor hit (3 s)'], [P0, 'rises into the empty-bed pats'], [REACH, 'rises into her reach'],
              [PEAK, 'fullest, quiet, on her helpless hold'], [OUT, 'settles as she lies back']]
J_ = J
c['qa_windows'] = [['S1', 0.0, J_], ['S2', J_, 49.9], ['S3', 49.9, DUR], ['peak hold', PEAK, OUT], ['all', 0.0, DUR]]
json.dump(c, open(os.path.join(HERE, 'cues-S1S2C17M8.json'), 'w'), indent=1)
print('dur', DUR, 'hits', [(h['id'], h['t']) for h in c['foley']['hits'] if h['t'] > J])
