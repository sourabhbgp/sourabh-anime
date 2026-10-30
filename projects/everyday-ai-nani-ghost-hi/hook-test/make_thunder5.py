"""v9.7: one more real thunder, thunder5, for the second (stronger) roar at cues r2, from an event of the same PD
recording that no other hook sound uses (Storm_thunderbolts.ogg, the roar at about 6.2 s: a low-heavy crack and a
long roll; the other thunders are 35.2, 52.9, 67.9, 272.4 s and the hit 88.5 s). Same cutting as make_sfx_v2.py
(sample 0 = 20 ms before the crack), so it only adds a file and appends to BUILD-LOG.txt.
Run from the repo root: .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/make_thunder5.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_sfx_v2 import D, STORM, load, onset, save, thunder  # noqa: E402

storm = load(STORM)
tc = 6.26  # the first 30 ms rise read off a 10 ms envelope (300 Hz-6 kHz); onset() picked 6.24, 20 ms early
x, t0 = thunder(storm, tc, 3.0)
save("thunder5", x, -1.0)
line = f"thunder5: {STORM} from {t0:.3f} s, 3.0 s (v9.7: the second, stronger roar on the r2 flash; low-heavy crack, long roll)"
log = D / "BUILD-LOG.txt"
txt = [l for l in log.read_text().splitlines() if not l.startswith("thunder5:")]
log.write_text("\n".join(txt + [line]) + "\n")
print(line)
