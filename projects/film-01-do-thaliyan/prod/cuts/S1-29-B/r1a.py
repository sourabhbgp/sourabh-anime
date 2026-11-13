"""S1-29-B round 1, step 1: two sheet templates from the ONE key frame.
F = figure sheet, 2x2 cells of the doorway at 1.5x master (0.75 plate), pre-filled with the key frame (empty set + her).
D = door sheet, 3x2 cells of the doorway at 1.2x master, pre-filled with the EMPTY set (open room, nobody).
Run: prod/lib/py prod/cuts/S1-29-B/r1a.py"""
import sys; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np
from PIL import Image
from b1 import D, A, T, DOOR
FR = [2512, 324, 3136, 1436]; FC = (468, 834); FO = [(0, 0), (473, 0), (0, 838), (473, 838)]; FS = (941, 1672)
DR = [2478, 360, 3170, 1400]; DC = (416, 625); DO = [(x, y) for y in (0, 629) for x in (0, 419, 838)]; DS = (1254, 1254)
def crop(src, R): return Image.fromarray(np.clip(src[R[1]:R[3], R[0]:R[2]], 0, 255).astype(np.uint8))
if __name__ == '__main__':
    P = L.load(A + 'plate.png'); E = L.load(T + 'empty-open.png'); K = L.load(T + 'key-full.png')
    s = Image.new('RGB', FS, 'white'); c = crop(K, FR).resize(FC, Image.LANCZOS)
    for o in FO: s.paste(c, o)
    s.save(D + 'sheetF-template.png'); crop(K, FR).save(D + 'refF-key.png')
    s = Image.new('RGB', DS, 'white'); c = crop(E, DR).resize(DC, Image.LANCZOS)
    for o in DO: s.paste(c, o)
    s.save(D + 'sheetD-template.png'); crop(P, DR).save(D + 'refD-closed.png')
    print('F cell scale %.3f of plate = %.2fx master; D cell scale %.3f = %.2fx master' % (FC[0] / 624, 2 * FC[0] / 624, DC[1] / 1040, 2 * DC[1] / 1040))
