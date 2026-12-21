"""preview/s2r3b-sheet.png: scene 2 R3b in film order, scene times, words, one plain line each."""
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 17); FB = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 18)
ROWS = [
 ('S2-E1-master', '0.00-5.45', 'PAPA "Aur, taiyaari kaisi chal rahi hai?" / BETA "Badhiya, Papa."', 'Evening 1, as built and approved.'),
 ('S2-M1', '5.95-7.15', '', 'Next morning: white daylight, bars of shadow, empty table.'),
 ('S2-E2b-base-r1', '7.65-8.05', '', 'Evening 2, rain. Papa just in, damp, umbrella.'),
 ('S2-E2b-papa-talk-r1', '8.05-9.35', 'PAPA "Aur, taiyaari?"', 'He asks. The boy reads on.'),
 ('S2-E2b-armA-r1', '9.40', '', 'Tired arm starts up.'),
 ('S2-E2b-armB-r1', '9.53', '', 'Halfway.'),
 ('S2-E2b-armC-r1', '9.67', '', 'Almost up.'),
 ('S2-E2b-thumb-r1', '9.80-10.20', '', 'Only the thumb answers. Eyes on the book.'),
 ('S2-E2b-thumb-smile-r1', '10.20', '', 'Papa pleased, 0.4 s later.'),
 ('S2-E2b-blink-r1', '10.50', '', 'One blink.'),
 ('S2-M2', '11.55-12.75', '', 'Another morning: half a sweater, shawl folded.'),
 ('S2-E3b-base-r1', '13.25-13.65', '', 'Evening 3, night. Thumb already up.'),
 ('S2-E3b-papa-chin-r1', '13.65-14.35', '', 'Papa lifts his chin: all good?'),
 ('S2-E3b-papa-smile-r1', '14.35-14.75', '', 'Papa smiles.'),
 ('S2-E3b-papa-turn-r1', '14.75-15.25', '', 'He turns away; fades behind the arch.'),
 ('S2-E3b-empty-r1', '15.25-16.05', '', 'Thumb up. Nobody there.'),
 ('S2-E3b-down1-r1', '16.05', '', 'Thumb comes down.'),
 ('S2-E3b-down2-r1', '16.32', '', 'Lower.'),
 ('S2-E3b-down3-r1', '16.58-16.85', '', 'Open hand lands at the plate.'),
 ('S2-P-contact-r1', '16.85-17.15', '', 'Cut closer: fingertips on the full plate.'),
 ('S2-P-slide-mid-r1', '17.15-17.40', '', 'He slides it, hand on the rim.'),
 ('S2-P-slide-end-r1', '17.40-17.85', '', 'A hand\'s width. Eyes on the food.'),
 ('S2-P-breath-r1', '17.85-18.85', '', 'One breath. Cut at 19.05.'),
]
TW, TH, CAP = 240, 427, 118; N = 8
rows = (len(ROWS) + N - 1) // N
S = Image.new('RGB', (N * (TW + 10) + 10, rows * (TH + CAP + 14) + 10), 'white'); d = ImageDraw.Draw(S)
def wrap(t, w=27):
    out, line = [], ''
    for word in t.split():
        if len(line) + len(word) + 1 > w: out.append(line); line = word
        else: line = (line + ' ' + word).strip()
    return out + ([line] if line else [])
for i, (fid, t, words, plain) in enumerate(ROWS):
    x = 10 + (i % N) * (TW + 10); y = 10 + (i // N) * (TH + CAP + 14)
    S.paste(Image.open(f'frames/{fid}.png').convert('RGB').resize((TW, TH)), (x, y))
    yy = y + TH + 3; d.text((x, yy), t, font=FB, fill=(0, 0, 0)); yy += 21
    for ln in (wrap(words) if words else []) + wrap(plain):
        d.text((x, yy), ln, font=F, fill=(150, 0, 0) if words and ln in wrap(words) else (40, 40, 40)); yy += 19
S.save('preview/s2r3b-sheet.png')
print(S.size)
