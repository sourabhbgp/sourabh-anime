"""a6 (round 1): WALK-PAST sheets. One locked camera per row, a ground ruler that does not move, the planted foot on
ONE ruler mark in all three cells; the body is where it is at that moment (shifted by code). Left and right cells are
finished drawings, the middle cell has the body at its exact place, the planted foot in place and the legs missing.
Flat key green behind, so the cells cut out by colour. D px = d1-raw.png pixels (body frame)."""
import json, sys, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, 'prod/cuts/S1-34'); import a2
T = '/tmp/s1lib/s34/'; C = 'prod/cuts/S1-34/'; R = 'projects/film-01-do-thaliyan/prod/cuts/S1-34/'
GREEN = (0, 255, 0); CW, CH, WY0, G = 760, 631, 330, 16
SLOPE = 15 / 292.0
FOOT = {'near': (3, (728, 860, 884, 930), 802), 'far': (7, (775, 868, 915, 930), 847)}   # passing drawing, its planted-foot box, its sole centre x
# planted sole centre x in the body frame (measured round 0); new drawings sit exactly between their neighbours' body places
NEARX = {1: 653, 3: 802, 'rear': 965}; FARX = {5: 622, 7: 847, 'rear': 953}
ROWS = dict({  # name: (side, left key (drawing, foot x), new foot x, right key (drawing, foot x), words for the swinging leg)
 'N2': ('near', (1, 653), 727.5, (3, 802), "the FAR (right) leg is the swinging leg: in the left cell it is back on its toes, in the right cell it passes the planted leg; in the middle cell its foot has just left the ground behind him, low, heel up, toes pointing down, knee beginning to bend"),
 'N4': ('near', (3, 802), 883.5, (5, 965), "the FAR (right) leg is the swinging leg: in the left cell it passes the planted leg, in the right cell it has landed in front on its heel; in the middle cell it has swung forward toward picture left, knee almost straight, foot a little above the ground, not landed yet. The planted NEAR foot is still flat"),
 'N6': ('far', (5, 622), 705.0, (7, 847), "the NEAR (left) leg is the swinging leg, in front of the planted leg: in the left cell it is back on its toes, in the right cell it passes the planted leg; in the middle cell its foot has just left the ground behind him, low, heel up, toes pointing down, knee beginning to bend"),
 'N8': ('far', (7, 847), 870.0, (1, 953), "the NEAR (left) leg is the swinging leg, in front of the planted leg: in the left cell it passes the planted leg, in the right cell it has landed in front on its heel; in the middle cell it has swung forward toward picture left, knee almost straight, foot a little above the ground, not landed yet. The planted FAR foot is still flat"),
 'N7': ('far', (5, 622), 788.0, (7, 847), "the NEAR (left) leg is the swinging leg, in front of the planted leg: in the left cell it is back on its toes, in the right cell it has passed the planted leg; in the middle cell it is bent at the knee and swings past the planted shin, its foot lifted a little off the ground beside that shin"),
 'F2': ('far', (6, 676), 705.0, ('N7', 822), "the NEAR (left) leg is the swinging leg, in front of the planted leg: in the left cell its foot has just left the ground behind him (heel up, toes down), in the right cell it passes the planted leg; in the middle cell, which is only a moment after the left cell, it is almost as in the left cell: still BEHIND him, the foot low and a little further forward, knee bending. The planted FAR foot is flat and still well IN FRONT of his hips, as in the left cell: he has only just stepped onto it"),
 'F3': ('far', (6, 676), 788.0, ('N7', 822), "the NEAR (left) leg is the swinging leg, in front of the planted leg: in the left cell its foot has just left the ground behind him, in the right cell it passes the planted leg with the foot lifted beside the planted shin; in the middle cell, which is only a moment before the right cell, it is almost as in the right cell: bent at the knee, the foot lifted, just reaching the planted shin. The planted FAR foot is flat, a little in front of his hips"),
 'F3a': ('far', ('F2', 705), 788.0, ('N7', 822), 'the NEAR (left) leg is the swinging leg and it is the leg NEAREST the camera, so it passes IN FRONT of the planted leg: in the left cell its foot has just left the ground behind him, in the right cell it is bent and passing, drawn in front of the planted shin; in the middle cell, which is only a moment before the right cell, draw it almost exactly as in the right cell: bent at the knee, foot lifted a little off the ground, the swinging shin and foot drawn IN FRONT OF and partly COVERING the planted shin (the planted shin is partly hidden behind it, never the other way round). The planted FAR foot is flat on the mark, a little in front of his hips'),
 'F3b': ('far', ('F2', 705), 788.0, (7, 847), 'the NEAR (left) leg is the swinging leg and it is the leg NEAREST the camera, so it passes IN FRONT of the planted leg: in the left cell its foot has just left the ground behind him, in the right cell it is bent and passing, drawn in front of the planted shin; in the middle cell, which is only a moment before the right cell, draw it almost exactly as in the right cell: bent at the knee, foot lifted a little off the ground, the swinging shin and foot drawn IN FRONT OF and partly COVERING the planted shin (the planted shin is partly hidden behind it, never the other way round). The planted FAR foot is flat on the mark, a little in front of his hips')})
SHEETS = {'A': ['N2', 'N4'], 'B': ['N6', 'N8'], 'C': ['N7', 'N2'], 'D': ['F2', 'F3'], 'E': ['F3a', 'F3b']}
POST = {'D', 'E'}        # sheets with a full-height post at the mark (round 1, image 4: the model moved the small mark on sheet B)
def geom(name):
    side, (dl, xl), xm, (dr, xr), words = ROWS[name]; X0 = xl
    sh = [(X0 - x, SLOPE * (x - X0)) for x in (xl, xm, xr)]          # body shift per cell: world = body frame + shift
    return dict(post=name[0] == 'F', side=side, keys=(dl, dr), X0=X0, Y0=908 - 15 * (X0 - 653) / 292.0, shifts=sh, wx0=int(round(520 + sh[2][0] - 5)), words=words)
def canvas(g):
    im = Image.new('RGB', (CW, CH), GREEN); d = ImageDraw.Draw(im); x0 = g['wx0']
    gy = lambda X: g['Y0'] - SLOPE * (X - g['X0']) + 3 - WY0          # the ground line in the cell (world), a darker shade of the key green
    d.line([(0, gy(x0)), (CW, gy(x0 + CW))], fill=(0, 150, 0), width=3)
    for X in range(int(g['X0']) - 800, int(g['X0']) + 800, 40):
        if 0 < X - x0 < CW: d.line([(X - x0, gy(X) + 2), (X - x0, gy(X) + 14)], fill=(0, 150, 0), width=3)
    X = g['X0']
    if g.get('post'): d.line([(X - x0, 0), (X - x0, gy(X))], fill=(0, 150, 0), width=7)
    d.polygon([(X - x0, gy(X) + 6), (X - x0 - 12, gy(X) + 26), (X - x0 + 12, gy(X) + 26)], fill=(0, 90, 0))
    return im
def put(im, g, rgba, sh): im.paste(rgba, (int(round(sh[0] - g['wx0'])), int(round(sh[1] - WY0))), rgba)
def cells(name):
    g = geom(name); out = []
    for i, key in enumerate((g['keys'][0], None, g['keys'][1])):
        im = canvas(g)
        if key: put(im, g, Image.open(T + 'cyc-%s.png' % key).convert('RGBA'), g['shifts'][i])
        else:
            put(im, g, Image.open(C + 'd1-nolegs.png').convert('RGBA'), g['shifts'][i])
            p, box, fx = FOOT[g['side']]; foot = Image.open(T + 'cyc-%d.png' % p).convert('RGBA').crop(box)
            im.paste(foot, (int(round(box[0] + g['X0'] - fx - g['wx0'])), int(round(box[1] + SLOPE * (fx - g['X0']) - WY0))), foot)
        out.append(im)
    return g, out
if __name__ == '__main__':
    jobs = []; only = sys.argv[1:] or list(SHEETS)
    for s, names in SHEETS.items():
        if s not in only: continue
        S = Image.new('RGB', (3 * CW + 4 * G, 2 * CH + 3 * G), 'white'); rows = []
        for r, name in enumerate(names):
            g, cs = cells(name); rows.append(g['words'])
            for c, im in enumerate(cs): S.paste(im, (G + c * (CW + G), G + r * (CH + G)))
            side = g['side']
        S.save(C + 'walk-%s-template.png' % s)
        planted = ["NEAR (left)" if ROWS[n][0] == 'near' else "FAR (right)" for n in names]
        jobs.append({"id": "s34-walk%s" % s, "aspect": "16:9", "out": R + "walk-%s-raw.png" % s, "refs": [R + "walk-%s-template.png" % s, "projects/film-01-do-thaliyan/prod/look/MILKMAN-colour-sheet.png"],
          "prompt": "Image 1 is an animation IN-BETWEEN sheet for a 2D anime film, on a flat pure green background: 2 rows of 3 cells. Every row is ONE locked camera on a man's legs as he walks past, pushing his black bicycle toward picture LEFT. On the green ground of every cell there is a dark green ground line with ruler ticks, one dark green triangle mark" + (" and a tall dark green POST standing on the mark" if s in POST else "") + "; the ruler" + (", the post" if s in POST else "") + " and the mark are in exactly the same place in the three cells of a row, because the camera does not move. From the left cell to the right cell his body and the bicycle move to the LEFT along the ruler, while his PLANTED foot stays on the triangle mark the whole time, as a real planted foot does. In each row the LEFT and RIGHT cells are finished key drawings. The MIDDLE cell is the moment between them: his body and bicycle are already drawn at the right place for that moment and his planted foot (dark chappal, flat on the ground) is already drawn on the triangle mark, but his LEGS ARE MISSING. Return the SAME sheet, same size and layout, with the LEFT and RIGHT cells of both rows EXACTLY as they are, and in each MIDDLE cell draw the missing legs: the planted leg goes from his hips under the cream dhoti down to the planted foot that is already there (keep that foot exactly on the triangle mark, same size, flat on the ground line; join the leg to it at the ankle), and the other leg is the swinging leg, drawn at the in-between moment of its swing. Also draw in the middle cells the bicycle parts that pass behind his legs (seat tube, down tube, chain stays, pedal crank, the arc of the rear wheel, NO spokes), as the neighbouring cells show them. TOP ROW: the planted foot is the foot of his " + planted[0] + " leg; " + rows[0] + ". BOTTOM ROW: the planted foot is the foot of his " + planted[1] + " leg; " + rows[1] + ". Everything else in the middle cells (grey kurta, milk cans, wheels, carrier, the green background, the ruler and the triangle mark) stays exactly as it already is, same place, same size. Exactly two legs and two feet per cell, each leg joined to his hips under the dhoti, the dhoti falls to the knees and its folds follow the thighs, bare brown shins, a dark chappal on each foot, a natural slow tired human walk; the near (left) leg is in front of the far leg where they overlap, both legs are in front of the bicycle frame and rear wheel; feet never below the ground line. Same flat anime cel colours and clean ink line as the key drawings, same pure green background everywhere else, no shadows, no text, no numbers. The man is the milkman of image 2 (character sheet)."})
    json.dump({"jobs": jobs}, open(C + 'jobs-walk-%s.json' % ''.join(only), 'w'), indent=1); print(S.size)
    S.resize((1172, 655)).save(C + 'chk/walk-%s-template.jpg' % only[-1], quality=85)
