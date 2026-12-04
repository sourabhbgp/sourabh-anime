"""voice/hook.html: the hook only. Old Mummy options and ringleader options, each inside the hook sound mix."""
import html
from pathlib import Path
here = Path(__file__).resolve().parents[1]
M = [("m-ac-panting", "(a)+(c) Cues + aged in post", True, "beats/hac-panting/01-mummy-aa-rahi.wav",
      "The panting take below, then aged in post. Lowest and breathiest: 256 Hz (the current take is 376 Hz, 6.6 semitones higher), half the line on breath, a slight shake, about 2x longer."),
     ("m-a-panting", "(a) Kahani, old-age cues only", False, "beats/ho3-2/01-mummy-aa-rahi.wav",
      "v3 cues [breathless] [panting] [old voice]: 284 Hz (4.9 semitones under the current take), about half on breath, panting between the two halves. No added shake (the cues did not make one)."),
     ("m-c-plain", "(c) Current take, aged in post only", False, "beats/hc-plain/01-mummy-aa-rahi.wav",
      "The take you heard, 1.5 semitones lower with her formants kept, 7% slower, a light 5 Hz shake and a little breath. Still bright and quick: the delivery stays young."),
     ("m-current", "Current (for reference)", False, "beats/s01-c/01-mummy-aa-rahi.wav",
      "What you heard: excited at 376 Hz, clean, quick. Sounds young.")]
B = [("b-tinku", "Tinku", True, "beats/hb-tinku-3/01-boy-bhaag.wav",
      "A boy's pitch (236 Hz) with child-range formants; the most mocking punch: the only voice at the 15 dB stress bar, on all 3 takes. Risk: the hook runs 1.7 s past plan (long laugh)."),
     ("b-vardan", "Vardan", False, "beats/hb-vardan-1/01-boy-bhaag.wav",
      "Cheeky cartoon boy, 243 Hz, child-range formants, less punch (12 dB). Shortest: the hook runs 1.2 s past plan."),
     ("b-riya", "Riya (current, for reference)", False, "beats/s01-f/01-boy-bhaag.wav",
      "369 to 444 Hz with a clean tone: an adult woman's range, the likely reason it reads girlish.")]
def card(o):
    tag, name, pick, dry, note = o
    return (f"<div class='opt{' pick' if pick else ''}'><h3>{html.escape(name)}{' · my pick' if pick else ''}</h3>"
            f"<p>{html.escape(note)}</p><div class='lab'>The hook as it will play</div>"
            f"<audio controls preload='none' src='hook/mix/{tag}.wav'></audio>"
            f"<div class='lab'>The line alone</div><audio controls preload='none' src='{dry}'></audio></div>")
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Darwaza hook: voices</title><style>
body{{font:16px/1.45 -apple-system,Segoe UI,sans-serif;max-width:1100px;margin:24px auto;padding:0 18px;color:#222;background:#faf8f5}}
.box{{background:#fff;border:1px solid #ddd;border-radius:10px;padding:12px 16px;margin:14px 0}}
.opts{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px}}
.opt{{border:1px solid #e3e0da;border-radius:8px;padding:8px 10px}} .opt.pick{{border:2px solid #2a7d4f}}
.opt h3{{margin:0 0 4px;font-size:16px}} .opt p{{margin:0 0 6px;font-size:13px;color:#555}}
.lab{{font-size:12px;color:#888;margin-top:4px}} audio{{width:100%;height:34px}} .why{{color:#555;font-size:14px}}
</style></head><body>
<h1>Darwaza: the hook (scene 1) voices</h1>
<p class="why">Each option plays inside the hook sound mix (bell, her steps, the fall, the lane), so you hear it as it
will play. Mummy stays Kahani, made older. The ringleader cards all use my pick for Mummy.</p>
<div class="box"><h2>Old Mummy: "Aa rahi hoon... aa rahi hoon!"</h2>
<p class="why">(b) Voice Remix of Kahani is not possible: ElevenLabs remixes only our own voices (Kahani is a library
voice), and this API key has no voice-design permission.</p>
<div class="opts">{''.join(card(o) for o in M)}</div></div>
<div class="box"><h2>The ringleader: "Aa rahi hai! Bhaag, bhaag!"</h2>
<p class="why">Screened 11 boy voices on this line (pitch, formants, stress, distance from Bholu); these are the two
most boyish and cheeky.</p><div class="opts">{''.join(card(o) for o in B)}</div></div>
</body></html>"""
(here / "hook.html").write_text(page); print("wrote", here / "hook.html")
