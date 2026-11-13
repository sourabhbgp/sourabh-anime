"""rough PASSING guide (between A3 and I) for cell 4: A3's dhoti above the hem + shins/feet as flat shapes:
planted near leg nearly vertical, heel 467 on ground 459; far leg swinging just ahead of the planted shin, foot lifted.
A guide for Codex only, never comped."""
import sys; sys.argv = sys.argv[:1]
exec(open('prod/cuts/S1-35/guide35.py').read().split('# swing (far) leg first')[0].replace("X0, Y0, CW, CH = 772, 516, 764, 508", "X0, Y0, CW, CH = 772, 516, 764, 508").replace(
    "c4 = sheet.crop((X0, Y0, X0 + CW, Y0 + CH))", "c4 = sheet.crop((0, 516, CW, 516 + CH))"))
shin((345, 200), (395, 372), col=SHADE); foot((415, 414), (235, 420), col=SHADE)      # far leg, passing in front, lifted
shin((395, 198), (455, 420)); foot((470, 459), (280, 459))                            # near leg planted
g = np.asarray(g).copy()
hem = np.zeros((CH, CW), bool); hem[:196] = True
keep = a[..., 3] > 0
out = np.zeros_like(a); out[hem & keep] = a[hem & keep]
m = (g[..., 3] > 0) & (~hem | ~keep); out[m] = g[m]
img = sheet.copy(); img.paste(Image.fromarray(out, 'RGBA'), (X0, Y0)); img.save('prod/cuts/S1-35/guideP-sheet.png')
bg = Image.new('RGB', (CW, CH), (150, 190, 150)); o = Image.fromarray(out, 'RGBA'); bg.paste(o, mask=o.split()[3]); bg.resize((382, 254)).save('/tmp/s1lib/s35/guideP-c4.jpg')
