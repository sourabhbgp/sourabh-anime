"""shared paths for S1-37 (V-FACE, the milkman's line)."""
import sys, os; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-37'); import s1lib as L
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
D = 'prod/cuts/S1-37/'; A = D + 'assets/'; T = '/tmp/s1lib/s37/'
os.makedirs(T, exist_ok=True)
