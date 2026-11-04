"""Mummy's "Be.. be.. bai.. bai.." per frame mouth NAMES from lipflap states (take seconds, 30 fps, frame 0 = take start).
be: closed / slight / open (her open is the small lopsided one). bai: open ("ba") for the first 60% of the phrase, then ee.
The frame before each phrase onset is closed (the b closure). Never round, never wider than her own open."""
import json
st = json.load(open('mummy-W62c-be-P2d-bai.json'))['states']; fps = 30
PH = [('be', 0.00, 0.11), ('be', 0.45, 0.61), ('bai', 1.19, 1.76), ('bai', 2.45, 3.00)]   # take s (v3f phrases minus 4.00)
names = ['closed'] * len(st)
for i, s in enumerate(st):
    t = i / fps
    for kind, a, b in PH:
        if a - 1 / fps <= t <= b + 1 / fps:
            if s == 0: n = 'closed'
            elif kind == 'be': n = 'slight' if s == 1 else 'open'
            else: n = ('open' if s >= 2 else 'slight') if t < a + 0.6 * (b - a) else 'ee'
            names[i] = n
for kind, a, b in PH:
    f = int(round(a * fps)) - 1
    if f >= 0: names[f] = 'closed'
json.dump({'fps': fps, 'take': 'media/voice/hook-v3/picks/mummy-W62c-be-P2d-bai.wav', 'mix_start_v3f': 4.0,
           'panels': {'be': 'S1-05a', 'bai 1': 'S1-05b', 'bai 2': 'S1-05c'}, 'names': names}, open('mummy-visemes.json', 'w'))
print(' '.join(f'{i}:{n}' for i, n in enumerate(names) if n != 'closed'))
