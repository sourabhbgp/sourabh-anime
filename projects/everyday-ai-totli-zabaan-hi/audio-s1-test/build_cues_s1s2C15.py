#!/usr/bin/env python3
"""Scenes 1 and 2 C15, ONE mix (2026-11-04): Scene 1 = cues-S1TC9M8.json as it is (times, levels, music entry 16.24), Scene 2's foley from
cues-S1S2C6.json at the drawn contacts (build/c10-plan.json s2.sync), the long fan and street so the room runs on across the join, music
one continuous section: file 0:02 on, ends about 0:38, before the lift at 0:53. Fullest, still quiet, on her helpless hold (S2-04c).
Run: python3 build_cues_s1s2C15.py, then mix_s1test.py cues-S1S2C15M8.json"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(os.path.join(HERE, 'cues-S1TC9M8.json')))
c6 = json.load(open(os.path.join(HERE, 'cues-S1S2C6.json')))
P = json.load(open(os.path.join(HERE, '..', 'build', 'c15-plan.json'))); S = P['s2']; DUR = P['dur']
c['version'] = 'S1S2C15M8'; c['dur'] = DUR; c['end_fade'] = [DUR - 1.0, DUR]
c['end_knots'] = [[DUR - 0.8, 0], [DUR - 0.4, -7], [DUR - 0.15, -18], [DUR, -70]]
LATE = P.get('s1_late', 0.0)      # Scene 1 C15: the empty doorway adds 1.00 s after the door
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
c['foley']['hits'].sort(key=lambda h: h['t'])
J, REACH, PEAK, OUT = S['join'], S['b_in'], S['peak'], S['out']
m = c['music']; E = m['t']; P0 = 28.45 + P['shift'] + LATE
m['env'] = [[0, -100], [E - 0.01, -100], [E, -60], [E + 3.0, -6], [P0, -6], [P0 + 2.0, -1], [J - 2.25, -2], [REACH, -2], [REACH + 0.8, 2],
            [S['c_in'] + 0.3, 2], [S['d_in'] + 0.2, -3], [PEAK - 1.4, -2], [PEAK, 2.5], [OUT, 2.5], [OUT + 1.0, 2], [DUR + 1, 2]]   # the track goes quiet at file 0:32 to 0:35: the env fills that, so shot 5 keeps rising to the last L   # the track itself dips about 3.5 dB at file 0:32: env lifts the peak over the reach
m['marks'] = [[E, 'music enters softly after the floor hit (3 s)'], [P0, 'rises into the empty-bed pats'], [REACH, 'rises into her reach'],
              [PEAK, 'fullest, quiet, on her helpless hold'], [OUT, 'settles as she lies back']]
J_ = J
c['qa_windows'] = [['S1', 0.0, J_], ['S2', J_, DUR], ['peak hold', PEAK, OUT], ['S1 to S2', 0.0, DUR]]
json.dump(c, open(os.path.join(HERE, 'cues-S1S2C15M8.json'), 'w'), indent=1)
print('dur', DUR, 'hits', [(h['id'], h['t']) for h in c['foley']['hits'] if h['t'] > J])
