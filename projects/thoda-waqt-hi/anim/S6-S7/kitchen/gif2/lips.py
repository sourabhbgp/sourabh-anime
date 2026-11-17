"""gif2 lip charts (worker kgif2, 2026-11-17): re-charted per syllable from the E1 voice stem
(audio/S6-S7/stems-v5-E1/voice.wav, file time = t + 0.35). Vowels found by voicing + band energy (stem analysis):
  "Dho liye!"  Dh murmur 9.39-9.57 (quiet, voiced), h 9.58-9.68, O 9.69-9.82 (low band only), l 9.83-9.90,
               I/YE 9.91-10.13 (2-3 kHz band), tail to 10.16, silence from 10.25
  "Chal hat!"  Ch 10.97-11.11 (hiss), A 11.12-11.33, l + gap 11.34-11.45, hA 11.46-11.61, fade 11.62-11.69,
               t closure 11.70 (release 11.80, not shown: one frame flicker)
  his laugh    starts 12.24; in this window his lower face is the D16 drawing (potato at his lips): not charted.
A state is shown from the frame that contains its sound's onset (0-1 frame lead). States = the existing drawings:
him  himP1-{closed,ee,o,slight} (moves/kitchen/faces/raw); her  mumP1-{ee,slight,laugh} (gif/mouths), None = P1's own
closed smile. The old chart put "o" on the Dh murmur and P1's CLOSED smile (None) on the two loudest vowels.
"""
HIM = [(0, "closed"), (225, "ee"), (232, "o"), (236, "closed"), (238, "ee"), (240, "slight"), (244, "closed")]
MUM = [(0, "closed"), (263, "slight"), (266, "ee"), (272, "slight"), (273, "closed"), (274, "laugh"),
       (279, "slight"), (281, "closed")]

def at(chart, t):
    f = int(round(t * 24 * 1000)) // 1000          # frame index containing t (robust to float noise)
    return max((c for c in chart if c[0] <= f), key=lambda c: c[0])[1]

def chart_him(t):
    return at(HIM, t)

def chart_mum_states(t):
    """in build_gif's vocabulary for her (None = P1's own mouth)."""
    st = at(MUM, t)
    return None if st == "closed" else st

def install(BG, KC):
    """swap the charts into gif/build_gif.py (BG) and moves/kitchen/kcomp.py (KC)."""
    KC.chart_him = chart_him
    KC.CHART["P1"] = [("himP1", chart_him)]
    BG.chart_mum = chart_mum_states
    BG._mc.clear()
