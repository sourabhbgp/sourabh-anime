# Outfit round 1 (2026-10-18): one prompt skeleton, one seed, one pose; only the outfit clause changes.
import subprocess, sys, json, time, pathlib
HERE = pathlib.Path(__file__).parent
LORA = HERE.parents[2] / "brand/characters/lead/lora/v1/leadboy_v1_step1000.safetensors"
SEED = 4242
POSE = ("knee-up shot, standing relaxed, body turned slightly, face toward the viewer with a friendly closed half "
        "smile, his right hand in his trouser pocket, his left arm hanging relaxed at his side, plain light beige background")
TAIL = ("He is a 19-year-old young adult man, adult proportions, mature face, defined jawline, slim but grown-up build, "
        "broad shoulders, long neck, not a child. His right eye is honey gold and his left eye is dark brown. "
        "Normal flat teeth. Anime cel shading, expressive anime acting, no stickers, no text.")
OUTFITS = {
  "O1-wrap-sash": "wearing an indigo wrap-front top that crosses over the chest and ties at the side, a mustard yellow cloth sash knotted at the waist, black loose dhoti-cut trousers",
  "O2-angrakha-joggers": "wearing a short indigo cotton kurta with an angrakha cut, the front panel overlapping diagonally across the chest and fastened with small cloth ties at the side, over black joggers",
  "O3-navy-tee-shorts": "wearing a plain navy oversized t-shirt and black knee-length shorts, casual home clothes",
  "O4-mustard-overshirt": "wearing an open mustard yellow cotton overshirt with rolled sleeves over a plain white t-shirt, dark blue jeans",
  "O5-nehru-vest": "wearing a deep teal sleeveless Nehru jacket with a mandarin collar over a white collarless cotton shirt with rolled sleeves, black trousers",
  "O6-hooded-kurta": "wearing a short indigo hooded cotton kurta with mustard yellow trim along the hood and the front placket, black slim trousers",
}
# Round 2 (his call 2026-10-18): keep the relatable navy tee + black shorts, add ONE fixed differentiator.
OUTFITS.update({
  "V1-ringer-tee": "wearing a navy oversized t-shirt with a contrasting mustard yellow ribbed collar and mustard yellow sleeve cuffs (a ringer tee), black knee-length shorts, casual home clothes",
  "V2-chest-band": "wearing a navy oversized t-shirt with one wide horizontal mustard yellow stripe across the chest, black knee-length shorts, casual home clothes",
  "V3-open-shirt": "wearing a plain navy t-shirt under an open unbuttoned short-sleeve mustard yellow cotton shirt, black knee-length shorts, casual home clothes",
  "V4-pocket-pen": "wearing a navy oversized t-shirt with a mustard yellow chest pocket on the left side with a pen clipped in it, black knee-length shorts, casual home clothes",
  "V5-track-shorts": "wearing a plain navy oversized t-shirt and black track shorts with two mustard yellow stripes down the sides, a thick mustard yellow braided thread band on his wrist, casual home clothes",
  "V6-prompt-note": "wearing a plain navy oversized t-shirt with a small square canary yellow sticky note stuck on the upper left chest, tilted, corner curling, with a hand-drawn >_ symbol on it, black knee-length shorts, casual home clothes",
})
# Round 3 (his call 2026-10-18): same ringer-tee design, only the colours change.
RING = "wearing an oversized {t} t-shirt with a contrasting {c} ribbed collar and {c} sleeve cuffs (a ringer tee), {s} knee-length shorts, casual home clothes"
for k, t, c, sh in [("C1-olive-cream", "olive green", "cream white", "charcoal grey"),
                    ("C2-maroon-mustard", "deep maroon", "mustard yellow", "black"),
                    ("C3-white-navy", "plain white", "navy blue", "navy blue"),
                    ("C4-teal-cream", "deep teal", "cream white", "grey"),
                    ("C5-rust-cream", "muted rust brown", "cream white", "black"),
                    ("C6-charcoal-mustard", "charcoal grey", "mustard yellow", "black"),
                    ("C7-teal-mustard", "deep teal", "mustard yellow", "black")]:
    OUTFITS[k] = RING.format(t=t, c=c, s=sh)
# Round 4 (2026-10-18): accessories on his LOCKED outfit (V1 navy ringer tee, mustard trim, black shorts).
BASE = OUTFITS["V1-ringer-tee"]
OUTFITS.update({
  "A1-phone-case": BASE + ", holding a smartphone in a mustard yellow phone case in his left hand at chest height, screen facing him",
  "A2-wrist-thread": BASE + ", a thick braided mustard yellow cotton thread tied around his left wrist, clearly visible",
  "A3-steel-kada": BASE + ", a plain polished steel bangle (kada) on his left wrist, clearly visible",
  "A4-hair-clip": BASE + ", one small mustard yellow hair clip in the hair above his left temple, the fringe still falling over the forehead, both eyes fully visible",
})
# Navy vs charcoal in a real reel setting: dim warm evening room at home.
ROOM = ("medium shot from the waist up, sitting on a sofa in a dim Indian living room in the evening, one warm table lamp, "
        "beige walls, looking at his phone screen glowing on his face, worried expression")
for k, t in [("D1-navy-dim", "navy blue"), ("D2-charcoal-dim", "charcoal grey")]:
    OUTFITS[k] = RING.format(t=t, c="mustard yellow", s="black") + ", " + ROOM
# Mystery item round (2026-10-18): genre-neutral everyday object that a later isekai or shonen story can pay off.
OUTFITS.update({
  "M1-brass-pendant": BASE + ", a small round worn brass pendant with a faint engraved circle on a thin black thread around his neck, resting just below the mustard collar, clearly visible",
  "M2-gold-stud": BASE + ", one small round gold stud earring in his right ear only, clearly visible",
  "M3-old-watch": BASE + ", an old analog wristwatch with a scratched round brass case and a worn brown leather strap on his left wrist, clearly visible",
})
# Birthmark round (2026-10-18): a keyhole-shaped birthmark that can glow later (isekai or shonen payoff).
MARK = "a small keyhole-shaped birthmark, a slightly darker brown than his skin, clean bold edges, clearly visible,"
OUTFITS.update({
  "K1-mark-neck": BASE + ", " + MARK + " on the right side of his neck just below his ear",
  "K2-mark-hand": BASE + ", " + MARK + " on the back of his right hand",
  "K3-mark-forearm": BASE + ", " + MARK + " on the inside of his right forearm",
  "K4-mark-glow": BASE + ", a small keyhole-shaped birthmark on the back of his right hand glowing bright gold with soft light, "
                  "BOTH of his eyes glowing bright honey gold, serious determined expression, dim room, the gold glow lighting his face",
})
which = sys.argv[1:] or list(OUTFITS)
log = open(HERE / "prompts.jsonl", "a")
for k in which:
    prompt = f"leadboy, {OUTFITS[k]}. {TAIL}" if k.startswith(("D", "K4")) else f"leadboy, {OUTFITS[k]}, {POSE}. {TAIL}"
    t = time.time()
    subprocess.run(["mflux-generate-z-image-turbo", "-m", "OsaurusAI/Z-Image-Turbo-mflux-8bit", "--base-model", "z-image-turbo",
                    "--lora", str(LORA), "1.0", "--seed", str(SEED), "--width", "768", "--height", "1152",
                    "--prompt", prompt, "--output", str(HERE / f"{k}.png")], check=True)
    log.write(json.dumps({"id": k, "seed": SEED, "prompt": prompt, "secs": round(time.time() - t)}) + "\n"); log.flush()
    print(k, "done", round(time.time() - t), "s", flush=True)
