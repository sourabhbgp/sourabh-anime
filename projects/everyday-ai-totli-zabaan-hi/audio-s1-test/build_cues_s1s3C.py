#!/usr/bin/env python3
"""Reel 8, Scenes 1 to 3 version C (2026-11-04): cues-S1S3C.json, ONE mix for render/s1-s3-C.mp4 (room sound runs
across the joins). render/s2-s3-C.mp4 uses the same mix from the Scene 2 start (33.90).

Built from audio-s1-s3/cues-A.json (the approved S1 to S3 takes, levels and foley). Same takes, no word cut, no music.
Scene 1 = version C4 exactly (build_cues_s1test.py C4: the plate push, the drawn fall, his look, same gaps, same no-dive opening, same layers), so 0 to 34.85 is the
Scene 1 C2 audio. Scenes 2 and 3 keep their own timing except these gaps (base = cues-A time, inserted before it):
  38.95 +0.25  after the glass settles, before the door: the spill shot holds 1.3 s
  40.65 +2.00  inside "Ohho, Mummy! Phir gira diya?" only the TOWEL moves: dab 1 and everything after come after the line,
               so her face holds about 1 s after "Phir gira diya?"
  43.00 +1.00  after the second low-battery chirp: room for the cord tilt to land on the plug pull
  43.70 +0.65  after the bell's plug hits the tile, before his charger: the pulled plug holds 1.2 s
  44.35 +1.20  after the charging chirp, before he goes: her face after he took the bell's plug
  54.40 +1.40  after "Haan haan, bye!", before the switch: her face as she stops mid-word
plus one more pat under her call (the hard pat on "ba", base 51.52). The scene ends 3.6 s after the switch
(the dark room, the front door, the bike). Beds: the 80 s street and 77.7 s fan cuts (same first samples, no loop).
Run: python3 build_cues_s1s3C.py, then from the repo root
  .venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s1-test/mix_s1test.py cues-S1S3C.json
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(os.path.join(HERE, '..', 'audio-s1-s3', 'cues-A.json')))
S3_END = 56.25
GAPS = [(2.6, 0.6), (3.0, 0.5), (3.3, 0.45), (11.84, 0.8), (12.30, 0.2), (14.00, 1.4), (14.10, 0.25), (14.20, 1.0), (17.00, 1.8), (20.00, 2.1), (20.30, 3.65),      # Scene 1, version C
        (38.95, 0.25), (40.65, 2.00), (43.00, 1.00), (43.70, 0.65), (44.35, 1.20), (54.40, 1.40)]  # Scene 3
B1_ONSET = 0.15

def sh(t):
    return round(t + sum(g for p, g in GAPS if t >= p), 3)

SWITCH = sh(54.61)
DUR = round(SWITCH + 3.6, 2)
c['version'] = 'S1S3C4'
c['_note'] = 'Scenes 1 to 3, version C. Built by build_cues_s1s3C.py from cues-A.json; never edit by hand.'
c['gaps'] = GAPS
c['dur'] = DUR
c['end_fade'] = [DUR - 0.03, DUR]          # no story-ending fade: Scene 4 follows
c.pop('music', None)
for k in ('new_times', 'scene_times', '_review', '_tail_note'):
    c.pop(k, None)

vs = []
for v in c['voices']:
    if v['onset'] >= S3_END:
        continue
    v['onset'] = B1_ONSET if v['id'] == 'b1' else sh(v['onset'])
    if v['id'] == 'b1':
        for k in ('out', 'in', 'xfade'):
            v.pop(k, None)
        v.update(hp=80, lp=None, room='bedroom', wet_under=19)
    vs.append(v)
c['voices'] = vs

O = c['outside']
O['sweep'].update(t0=-0.6, t1=-0.05)
O['gone_by'] = 0.0
O['wash']['glide'] = 0.05
O['wash']['late_from'] = [sh(x) for x in O['wash']['late_from']]
if 'ride' in O['wash']:
    O['wash']['ride'] = [[sh(a), d] for a, d in O['wash']['ride']]
O['layers'] = [L for L in O['layers'] if L.get('wash')]
for L in O['layers']:
    if L['id'] == 'street':
        L['file'] = 'media/sfx/s2-s3/amb-street-base-80.wav'

for L in c['inside']:
    if L['id'] == 'fan':
        L['t'] = 0.0
        L['file'] = 'media/sfx/s2-s3/fan-air-s1s3-long.wav'
        L['fade'] = [[0.0, -60], [0.1, 0]]
        L['hold_lift'] = [[sh(a), d] for a, d in L['hold_lift']]
    if L['id'] == 'tick':
        L['fade'] = [[3.4, -60], [4.2, 0], [20.6, 0], [22.8, -60]]
c['dip'] = [sh(x) for x in c['dip']]

hits = []
for h in c['foley']['hits']:
    if h['t'] >= S3_END + 2.0:
        continue
    h['t'] = sh(h['t'])
    for k in ('tail_out', 'fade'):
        if k in h:
            h[k] = [sh(x) if not isinstance(x, list) else [sh(x[0]), x[1]] for x in h[k]]
    if 'measure_win' in h:
        h['measure_win'] = [sh(x) for x in h['measure_win']]
    hits.append(h)
for h in hits:
    if h['id'] == 'scrape':      # Scene 1 C2's clearer push
        h.update(file='media/sfx/hook-v3/fx-plate-scrape-c2.wav', level=-18, align='onset',
                 what='her weak push: the steel plate slides a few cm on the tray (04a to 04b cut on it)')
knock = next(h for h in hits if h['id'] == 'knock')      # Scene 1 C3's rattle as the box tips
hits.append(dict(knock, id='rattle', file='media/sfx/hook-v3/fx-pillbox-rattle.wav', t=sh(12.22), level=-27,
                 what='the box tips off the tray edge: tablets rattle inside it (fall in-between 5)'))
pat = next(h for h in hits if h['id'] == 's3-pat')
hits.append(dict(pat, id='s3-pat2', file='media/sfx/hook-v3/fx-pat-1.wav', t=sh(51.52), level=-25,
                 what='S3-10b the second, harder pat on her "ba" (sit)'))
hits.sort(key=lambda h: h['t'])
c['foley']['hits'] = hits
for h in hits:                                   # the bike's measure window must stay inside the mix
    if 'measure_win' in h:
        h['measure_win'] = [min(x, DUR - 0.05) for x in h['measure_win']]

c['whisper_segments'] = [[n, max(0.0, sh(a) - (0.5 - B1_ONSET if n == 'beta 1' else 0)), sh(b)]
                         for n, a, b in c['whisper_segments'] if a < S3_END]
c['hold_after_hit'] = [sh(13.1), sh(14.25)]
c['qa_windows'] = [['S1', 0.0, sh(23.84) + 1.11], ['S2', sh(23.84) + 1.11, sh(37.04)], ['S3', sh(37.04), DUR],
                   ['silence after the hit', sh(13.4), sh(14.39)], ['S2 breath', sh(26.3), sh(35.3)],
                   ['time cut', sh(45.3), sh(47.4)], ['dark room after the switch', SWITCH + 0.1, DUR],
                   ['S1 to S3', 0.0, DUR]]
c['camera'] = {'note': 'no dive: the room from frame 0'}
json.dump(c, open(os.path.join(HERE, 'cues-S1S3C4.json'), 'w'), indent=1)
print('dur', DUR, 'switch', SWITCH)
print('voices', [(v['id'], v['onset']) for v in vs])
print('hits', [(h['id'], h['t']) for h in hits if h['t'] > 33])
print('whisper', c['whisper_segments'])
