"""Scene 4 lip flap, per frame mouth names for video-lip/mouths/states/ (30 fps; frame 0 = `at` in make_hf_n45.MOUTH_LINES). Syllable spans are from the takes' loudness at 30 fps
(media/voice/s4/picks) and media/voice/s4/NOTES.md. A b closure is one frame before the vowel (press where the set has it); each vowel holds, no flicker; the sheets have no in-between shape."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'video-lip', 'mouths', 'states')
def seq(n, syl, lead=0, shut='closed', idle=None):
    """syl: (start s, end s, [(name, share of the span)...]) in take seconds; lead frames of idle before the take"""
    o = [shut] * n
    if idle:
        for i in range(n): o[i] = idle[(i // 5) % len(idle)]
    for a, b, parts in syl:
        s, e = round(a * 30) + lead, round(b * 30) + lead
        if s >= 1: o[s - 1] = 'press' if idle else shut
        k = s
        for name, sh in parts:
            m = k + max(3, round((e - s) * sh))
            for i in range(k, min(m, e, n)): o[i] = name
            k = m
        if e < n: o[e] = shut
    return o
out = {
 'mummy-s4-call': seq(62, [(.03, .50, [('slight', .2), ('open', .35), ('ee', .25), ('slight', .2)]), (1.43, 1.92, [('slight', .2), ('open', .35), ('ee', .25), ('slight', .2)])]),
 # from 24.70: the chin trembles 1.20 s, the take starts at 25.90 (36 frames in)
 'mummy-s4-cry1': seq(36 + 200, [(0, .28, [('aa', 1)]), (1.33, 1.83, [('aa', 1)]), (2.33, 2.60, [('aa', 1)]), (3.20, 3.63, [('aa', 1)]), (4.17, 4.63, [('ee', 1)]), (5.13, 5.50, [('ee', 1)])],
                      lead=36, idle=['closed', 'tremble']),
 'mummy-s4-cry2': seq(114, [(.27, .60, [('ee', 1)]), (.90, 1.20, [('aa', 1)]), (1.77, 2.50, [('ai', .65), ('ee', .35)]), (3.07, 3.70, [('ai', .65), ('ee', .35)])]),
 'mummy-s4-word': seq(108, [(.25, .55, [('ee', 1)]), (.71, .99, [('ai', 1)]), (1.87, 2.66, [('ai', .7), ('ee', .3)]), (3.11, 3.43, [('oo', 1)])]),
}
for k, v in out.items():
    json.dump(dict(fps=30, names=v), open(os.path.join(D, k + '.json'), 'w')); print(k, len(v), ''.join(x[0] if x != 'closed' else '.' for x in v))
