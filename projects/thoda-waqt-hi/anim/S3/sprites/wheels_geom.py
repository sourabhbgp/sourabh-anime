import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
# occluders inside the rim discs (static parts drawn in front of the spinning rim), full-res px of the 1672x941 ref
OCC = {
 'front': [[(1158,696),(1182,696),(1212,776),(1228,800),(1226,818),(1208,824),(1194,812),(1188,786)]],
 'rear':  [[(435,778),(442,766),(450,759),(480,754),(523,761),(530,745),(532,726),(545,704),(585,704),(585,840),(557,840),(520,832),(480,827),(457,815),(442,797)]],
}
FIT = {'rear': (481.2, 801.1, 90), 'front': (1206.6, 805.6, 87)}
def occ_mask(name, shape):
    m = Image.new('L', (shape[1], shape[0]), 0); d = ImageDraw.Draw(m)
    for poly in OCC[name]: d.polygon(poly, fill=255)
    return np.asarray(m) > 0
