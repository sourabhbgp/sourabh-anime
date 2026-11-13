"""sheet templates, pre-filled with the key drawing: rooster 3x2 (S1-27), pump woman 2x2 (S1-28)."""
from PIL import Image
def sheet(src, box, cols, rows, cell, gap, out):
    c = Image.open(src).convert('RGB').crop(box).resize((cell, cell), Image.LANCZOS)
    T = Image.new('RGB', (cols * cell + (cols - 1) * gap, rows * cell + (rows - 1) * gap), 'white')
    for i in range(cols * rows): T.paste(c, ((i % cols) * (cell + gap), (i // cols) * (cell + gap)))
    T.save(out); print(out, T.size)
sheet('prod/cuts/S1-27/rooster-key-raw.png', (385, 120, 1165, 900), 3, 2, 508, 6, 'prod/cuts/S1-27/neck-template.png')
sheet('prod/cuts/S1-28/woman-key-raw.png', (420, 60, 1120, 760), 2, 2, 625, 4, 'prod/cuts/S1-28/stroke-template.png')
