"""Plot the dive camera curves from dive-curves.json (run with .venv-parler/bin/python: it has matplotlib)."""
import json, os
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, 'dive-curves.json')))
c = d['curves']; t = np.array([r['t'] for r in c])
fig, ax = plt.subplots(3, 1, figsize=(11, 12), sharex=True)
for name, col in (('near', 'C0'), ('mid', 'C1'), ('far', 'C2'), ('facade', 'C3'), ('room', 'C4')):
    s = np.array([r.get(name + '_s', np.nan) for r in c])
    if name in ('near', 'mid', 'far'):   # A1 layers: shown while A1 is on screen (to f 52)
        s = np.where(t <= 52, s, np.nan)
    if name == 'facade':
        s = np.where(t <= 84, s, np.nan)
    if name == 'room':
        s = np.where(t >= 64, s, np.nan)
    ax[0].plot(t, np.log(s), col, label=name)
    rate = np.diff(np.log(s))
    ax[1].plot(t[1:], rate, col, label=name)
# the eye's anchor: near (A1 house) to f 44, facade (A2) f 45 to the glass, room after
anchor = []
for r in c:
    if r['t'] <= 44: anchor.append(np.log(r['near_s']))
    elif r['t'] <= 76: anchor.append(np.log(r['facade_s'] * 2.40235))
    else: anchor.append(np.nan)
ax[0].plot(t, anchor, 'k--', lw=1, label='house window (A1 frame units)')
for a in ax:
    for x, lab in ((45, 'S1-02'), (84, 'S1-03'), (119, 'stop')):
        a.axvline(x, color='grey', lw=0.8, ls=':'); a.text(x + 0.5, a.get_ylim()[1] if a is ax[2] else 0, lab, fontsize=8)
ax[0].set_ylabel('ln(scale)'); ax[0].legend(fontsize=8); ax[0].set_title('Layer scale (output px per hd source px)')
ax[1].set_ylabel('d ln(scale) / frame'); ax[1].set_ylim(0, 0.12); ax[1].legend(fontsize=8)
ax[1].set_title('Per-frame scale rate (velocity). Facade rate climbs as the camera nears the glass (physical).')
ax[2].plot(t, [r['d'] for r in c], 'k', label='dolly d (facade at 1)')
ax[2].plot(t, [r['dd'] * 30 for r in c], 'k:', label="d' x 30")
ax2 = ax[2].twinx()
ax2.plot(t, [r['near_px'] for r in c], 'C0--', lw=1, label='A1 look-at x')
ax2.plot(t, [r['near_py'] for r in c], 'C0', lw=1, label='A1 look-at y')
ax2.set_ylabel('A1 look-at (hd px)'); ax2.legend(fontsize=8, loc='center right')
ax[2].set_ylabel('dolly'); ax[2].legend(fontsize=8, loc='upper left'); ax[2].set_xlabel('frame (30 fps)')
m = d['meta']
fig.suptitle(f"dive-v1 curves  Zr={m['ZR']:.2f}  room end scale={m['S_END']}  V0={m['V0']:.4f} V1={m['V1']}", fontsize=10)
fig.tight_layout()
fig.savefig(os.path.join(HERE, 'dive-v1-curves.png'), dpi=90)
print('ok')
