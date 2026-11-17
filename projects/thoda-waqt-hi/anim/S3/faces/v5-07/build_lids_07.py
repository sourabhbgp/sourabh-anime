"""Lid patches for the NEW S3-07a/b/c (2026-11-17 redraw). Run after align_lids_07.py (fits: all scale 1.000, shift 0).

The three plates are one head; only the eye band differs (eyes, and the hair strands and brows in a soft band around
them: the redraw pasted the eyes in an ellipse). So:
  closed (a, b and c): plate A's eye band with the ONE Codex closed edit inside a tight eye mask; alpha = the whole band
      where a, b, c differ (+ the eyes), feathered. On every plate the closed frame is then the same picture: the
      swaps a>b (26.20) and b>c (27.55) inside a blink change NOTHING on screen while the eyes are shut.
  half X: plate X with its own Codex half edit inside the tight eye mask (the hair band is plate X's own).
Writes ../lids/S3-07{a,b,c}-him-{half,closed}.png (RGBA at the face box [180, 680, 200]) and ../work/lids07-check.png.
"""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
FACES = HERE.parent
S = 200
EYES = [[22, 100, 76, 138], [96, 104, 150, 139]]      # both eyes of a, b, c (crop px), from the closed-vs-a diff + margin


def load(p, size=S):
    return np.asarray(Image.open(p).convert("RGB").resize((size, size), Image.LANCZOS), np.float32)


def ellipse(boxes, pad=0.25, feather=2.2):
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    m = np.zeros((S, S), np.float32)
    for x0, y0, x1, y1 in boxes:
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        rx, ry = (x1 - x0) / 2 * (1 + pad) + 2, (y1 - y0) / 2 * (1 + pad * 1.6) + 2
        m = np.maximum(m, (((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1).astype(np.float32))
    return np.clip(nd.gaussian_filter(m, feather), 0, 1)


def tone(edit, face, m):
    ring = (nd.gaussian_filter((m > 0.02).astype(np.float32), 3) > 0.02) & (m < 0.02)
    return edit + (face[ring].mean(0) - edit[ring].mean(0))


def main():
    face = {c: load(HERE / "crops" / f"S3-07{c}-him-face.png") for c in "abc"}
    eye = ellipse(EYES)
    band = np.zeros((S, S), bool)
    for p, q in (("a", "b"),):   # v5b: 07c (v10) is a new pose with its own closed edit (below); the band is a/b
        band |= np.abs(face[p] - face[q]).max(2) > 3
    band = nd.binary_closing(band, iterations=4)
    band = nd.binary_fill_holes(band)
    band = nd.binary_dilation(band, iterations=3).astype(np.float32)
    band = np.clip(np.maximum(nd.gaussian_filter(band, 2.0) * 1.2, eye), 0, 1)
    closed = tone(load(HERE / "raw" / "S3-07a-him-closed.png"), face["a"], eye)
    closed_rgb = face["a"] * (1 - eye[..., None]) + closed * eye[..., None]
    rows = []
    for c in "abc":
        half = tone(load(HERE / "raw" / f"S3-07{c}-him-half.png"), face[c], eye)
        half_rgb = face[c] * (1 - eye[..., None]) + half * eye[..., None]
        own = c == "c"
        if own:   # 07c v10: its own closed edit, in the eye mask only (the swap b>c is a hard pose change on the blink)
            cc = tone(load(HERE / "raw" / "S3-07c-him-closed.png"), face["c"], eye)
            c_rgb = face["c"] * (1 - eye[..., None]) + cc * eye[..., None]
        for st, rgb, al in (("half", half_rgb, eye), ("closed", c_rgb if own else closed_rgb, eye if own else band)):
            Image.fromarray(np.dstack([rgb, al * 255]).clip(0, 255).astype(np.uint8), "RGBA").save(
                FACES / "lids" / f"S3-07{c}-him-{st}.png")
        comp = lambda rgb, al: face[c] * (1 - al[..., None]) + rgb * al[..., None]
        rows.append(np.concatenate([face[c], comp(half_rgb, eye), comp(c_rgb, eye) if own else comp(closed_rgb, band)], 1))
    sheet = np.concatenate(rows, 0)
    Image.fromarray(sheet.clip(0, 255).astype(np.uint8)).resize((sheet.shape[1] * 2, sheet.shape[0] * 2),
                                                                 Image.LANCZOS).save(FACES / "work" / "lids07-check.png")
    # the closed frame must be the same picture on a, b and c
    cs = [face[c] * (1 - band[..., None]) + closed_rgb * band[..., None] for c in "ab"]
    print("closed frame a vs b max diff:", float(np.abs(cs[0] - cs[1]).max()))


if __name__ == "__main__":
    main()
