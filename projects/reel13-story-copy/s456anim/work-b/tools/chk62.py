import sys; sys.path.insert(0, '.')
from s62 import *
from grid import grid
ns = ["boy-open-bully-open", "boy-half-bully-open", "boy-closed-bully-open"]
grid([D[n] for n in ns], ns, (205, 700, 375, 810), 4, WB / "chk/g62b.png", cols=3)
ns = ["boy-open-bully-open", "boy-open-bully-half", "boy-open-bully-closed"]
grid([D[n] for n in ns], ns, (615, 730, 790, 820), 4, WB / "chk/g62u.png", cols=3)
