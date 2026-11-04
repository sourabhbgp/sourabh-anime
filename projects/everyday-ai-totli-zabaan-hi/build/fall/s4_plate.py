"""N4-06 Plate-night: R10 up, night grade, lamp pool upper right. Run with lab/draw-test/.venv/bin/python."""
import os, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n, s4_frames as f
r = f.up('R10-Plate-night', 'N4-06-Plate-night-raw')
g = n.grade(r, [(1240, 380, 520, 720, 1.0)], gain=(.72, .5, .52), lift=(26, 15, 15), extra=[(840, 1560, 400, 520, .34)]); print(n.stats(g)); n.save('N4-06-Plate-night', g)
