"""a5: WORLD-FRAME quarter-stride drawings (third method for drawings 2, 4, 6, 8). The model never slides a planted
foot, so: the legs-erased body is SHIFTED by a quarter stride by code, the planted foot of the passing drawing (3 or 7)
stays where it is, and the model only draws the legs between them. Afterwards the drawing is shifted back."""
import json, sys, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, 'prod/cuts/S1-34'); import a2
T = '/tmp/s1lib/s34/'; C = 'prod/cuts/S1-34/'; R = 'projects/film-01-do-thaliyan/prod/cuts/S1-34/'
Q = (73, -4)                       # quarter stride in D px (planted foot travel per drawing, in body coordinates)
FOOT = (728, 860, 884, 930)        # planted foot (chappal) of the passing drawings 3 and 7, D px
JOB = {2: (3, +1, 'lift'), 4: (3, -1, 'reach'), 6: (7, +1, 'lift'), 8: (7, -1, 'reach')}     # new drawing: (passing drawing, body shift in quarter strides, swing)
def shift(im, dx, dy):
    o = Image.new(im.mode, im.size, (0, 0, 0, 0) if im.mode == 'RGBA' else 'white'); o.paste(im, (dx, dy)); return o
WORDS = {'lift': "The OTHER leg is behind him: its foot has just left the ground, heel up, toes pointing down, knee starting to bend",
         'reach': "The OTHER leg swings forward toward picture left, knee a little bent, its foot in the air a little above the ground, toes slightly up, not yet landed"}
if __name__ == '__main__':
    nolegs = Image.open(C + 'd1-nolegs.png').convert('RGBA'); jobs = []
    for n, (p, sgn, swing) in JOB.items():
        dx, dy = sgn * Q[0], sgn * Q[1]; base = shift(nolegs, dx, dy)
        key = Image.open(T + 'cyc-%d.png' % p).convert('RGBA'); foot = key.crop(FOOT); base.paste(foot, FOOT[:2], foot); base.save(C + 'wf-%d-base.png' % n)
        shift(Image.open(C + 'pose-%d.png' % n).convert('RGB'), dx, dy).save(C + 'wf-%d-pose.png' % n)
        near = n in (2, 4); planted = "NEAR (left)" if near else "FAR (right)"; other = "FAR (right)" if near else "NEAR (left)"
        jobs.append({"id": "s34-wf%d" % n, "aspect": "16:9", "transparent": True, "out": R + "wf-%d-raw.png" % n,
          "refs": [R + "wf-%d-base.png" % n, R + "wf-%d-pose.png" % n, R + "d3-raw.png", "projects/film-01-do-thaliyan/prod/look/MILKMAN-colour-sheet.png"],
          "prompt": "Landscape 16:9, fully TRANSPARENT background. One drawing of a walk for a 2D anime film. Image 1 is a cut-out of the milkman pushing his bicycle (three-quarter view, walking toward picture left) with HIS LEGS ERASED, except ONE FOOT that is left standing on the ground: a foot in a dark chappal, flat on the ground. That foot is his PLANTED foot, the foot of his " + planted + " leg. Complete the drawing: keep everything that is in image 1 exactly as drawn, in exactly the same place and at exactly the same size in the frame (head, torso, kurta, arms, gamchha, both cans, handlebar, front wheel, saddle, carrier, AND the planted foot: do not move, re-centre or resize anything, the planted foot stays exactly on its spot), and DRAW his two legs into the empty area: the " + planted + " leg goes from his hips under the dhoti down to the planted foot (join it to that foot at the ankle), the " + other + " leg is the swinging leg. Also draw the bicycle parts that pass behind his legs (seat tube, down tube, chain stays, pedal crank, the front arc of the rear wheel with NO spokes). Image 2 is the POSE DIAGRAM in the same framing: the RED stick is his NEAR (left) leg, the BLUE stick is his FAR (right) leg, the thin black line is the ground: put each knee, ankle, heel and toes where the diagram shows (never draw the coloured sticks or the black line). " + WORDS[swing] + ". Image 3 is another drawing of the same walk: use it ONLY to see how his cream dhoti, bare brown legs, feet, chappals and the bicycle parts behind the legs are drawn; do NOT copy its leg positions. A natural, slow, tired human walk: exactly two legs and two feet, each joined to his hips under the dhoti; the dhoti falls to the knees and its folds follow the thighs. The near leg is in front of the far leg where they overlap; both legs are IN FRONT of the bicycle frame and rear wheel. Flat anime cel colours, clean ink line, legs in soft even shade, no rim light. He is the milkman of image 4 (character sheet). Transparent everywhere else, also inside the wheels and between the frame tubes; no ground, no shadow, no text."})
    json.dump({"jobs": jobs[:1]}, open(C + 'jobs-8-wf-test.json', 'w'), indent=1); json.dump({"jobs": jobs[1:]}, open(C + 'jobs-9-wf-rest.json', 'w'), indent=1)
