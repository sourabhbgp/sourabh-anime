"""shared paths for the FACE-LOW family (S1-30, S1-33)."""
import sys, os; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-30'); import s1lib as L
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
D = 'prod/cuts/S1-30/'; A = D + 'assets/'; T = '/tmp/s1lib/f4/'
os.makedirs(T, exist_ok=True)
