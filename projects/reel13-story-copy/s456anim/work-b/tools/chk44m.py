import sys; sys.path.insert(0, '.')
from s44 import *
from grid import grid
ns = sys.argv[2].split(",")
grid([D[n] for n in ns], ns, tuple(int(v) for v in sys.argv[3].split(",")), float(sys.argv[4]), WB / f"chk/{sys.argv[1]}.png", cols=int(sys.argv[5]))
