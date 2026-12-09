"""a grey-box perspective layout for the bell frame (Codex ref only): the house wall recedes to a vanishing point off
the left edge, the camera stands on the landing at his right, about 60 degrees off the wall's normal"""
from PIL import Image, ImageDraw
W, H = 941, 1672
VP = (-700, 600)                                # eye level at his shoulder, vanishing point far left
im = Image.new("RGB", (W, H), (150, 135, 120))  # porch floor stone
d = ImageDraw.Draw(im)
d.rectangle([0, 0, W, 420], fill=(60, 70, 120))  # dusk sky at the top
def on(x, y, t):                                # point at fraction t from (x,y) toward VP
    return (x + (VP[0] - x) * t, y + (VP[1] - y) * t)
# wall plane: near edge at the right (x=941), top at canopy y=140, bottom y=1760
wall = [(W, 150), on(W, 150, 0.62), on(W, 1760, 0.62), (W, 1760)]
d.polygon(wall, fill=(226, 190, 140))
# canopy underside above the wall
d.polygon([(W, 0), on(W, 0, 0.62), on(W, 150, 0.62), (W, 150)], fill=(200, 170, 130))
# door + frame: between t=0.40 and t=0.56 along the wall
for (t0, t1, col) in [(0.395, 0.56, (120, 70, 35)), (0.415, 0.56, (85, 50, 25))]:
    d.polygon([on(W, 190, t0), on(W, 190, t1), on(W, 1760, t1), on(W, 1760, t0)], fill=col)
# switch plate: just right of the frame, t 0.35-0.375, at shoulder height
sx = [on(W, 560, 0.375), on(W, 560, 0.352), on(W, 625, 0.352), on(W, 625, 0.375)]
d.polygon(sx, fill=(200, 150, 50))
# lamp above the door, hanging from the canopy
lx, ly = on(W, 230, 0.48)
d.line([(lx, 60), (lx, ly - 50)], fill=(60, 45, 30), width=6)
d.ellipse([lx - 38, ly - 50, lx + 38, ly + 40], fill=(255, 200, 110))
# parapet (low wall) at the right, at waist height, in front of the house wall
d.polygon([(W, 1150), on(W, 1150, 0.25), on(W, 1250, 0.25), (W, 1250)], fill=(215, 185, 140))
d.polygon([(W, 1250), on(W, 1250, 0.25), on(W, 1760, 0.25), (W, 1760)], fill=(200, 168, 125))
# him, grey silhouette: facing the wall (to the left and into the picture), seen from his right side
g = (45, 45, 55)
d.ellipse([530, 350, 630, 480], fill=g)                    # head
d.polygon([(500, 495), (650, 495), (680, 1700), (480, 1700)], fill=g)   # coat
d.line([(530, 560), (440, 600), (sx[1][0] + 8, sx[1][1] + 30)], fill=g, width=46, joint="curve")   # right arm
# trolley at his right side, in front of the parapet
d.rectangle([750, 1230, 930, 1700], fill=(120, 120, 128))
d.rectangle([800, 1000, 880, 1230], outline=(150, 150, 160), width=10)
im.save("art/in/layout.png")
print(sx)
