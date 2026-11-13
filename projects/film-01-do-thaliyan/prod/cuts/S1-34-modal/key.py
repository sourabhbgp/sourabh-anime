"""key: S1-34 start keyframe for the AniSora arm, from existing art only (no new image).
plate = r3/ext-raw.png, man = r3/base.png scaled to about 620 px tall, verge = r3/verge-raw.png over the feet."""
from PIL import Image
R = 'prod/cuts/S1-34/r3/'; O = 'prod/cuts/S1-34-modal/'
plate = Image.open(R + 'ext-raw.png').convert('RGBA')
man = Image.open(R + 'base.png').convert('RGBA')
s = 620 / 879
m = man.resize((round(man.width * s), round(man.height * s)), Image.LANCZOS)
sole = 915 * s; cx = 721 * s
fx, fy = 1000, 805                     # feet centre x, sole y on the frame
plate.alpha_composite(m, (round(fx - cx), round(fy - sole)))
v = Image.open(R + 'verge-raw.png').convert('RGBA')
vb = v.crop((0, 742, 1672, 941))            # the grass band, stretched to cover y 700 to 941 (feet to the ankle)
plate.alpha_composite(vb.resize((1672, 241), Image.LANCZOS), (0, 700))
plate.convert('RGB').save(O + 'key.png')
print('ok', m.size)
