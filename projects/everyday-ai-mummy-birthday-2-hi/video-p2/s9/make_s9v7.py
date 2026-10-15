# S9 v7 (2026-10-08, the FINAL card-rethink/PLAN.md, 'not rushed': 14.0 s from the end of the sweets to the AHEM): the quiet
# (qt, p2s8-two-quiet, the hall clock), she lifts the spoon (pk, p2s8-two-pick), holds it out and says "Khaana kha lo, beta."
# (ho, p2s8-two-offer + mouth set; NEW approved take media/voice/s8k/approved/khaana-kha-lo.wav at 4.80), he looks at the spoon,
# the idea arrives (sl, p2s8-two-look -> two-idea), the mic (mc), her "ye kya?" (yk), the AHEM (ma, throat 14.00), then S9 v5
# from the kneel + 11.10 (LEAD 14.00). v6 files untouched.
#   python3 video-p2/s9/make_s9v7.py [--dur | --lead | --narr | --khaana]  -> video/compositions/s9v7.html, foley-v7.txt
# ---- the v6 header follows:
# S9 v6 (2026-10-08, video-p2/card-rethink/PLAN.md option B): the set-up before the song is new (section t 21.60 on):
# the quiet after the sweets (qt, p2s8-two-quiet), she holds the spoon out to him (hs, p2s8-two-spoon), the spoon is a mic
# (mc, p2s9-mic), her "ye kya?" (yk, p2s9-low), the AHEM (ma, p2s9-mic-ahem), then S9 v5 from the kneel with every time
# + SHIFT 2.90 (LEAD 5.80). Her welling, his panic and the spoon inserts are gone. v5 files untouched.
#   python3 video-p2/s9/make_s9v6.py [--dur | --lead | --narr | --crops]  -> video/compositions/s9v6.html, foley-v6.txt
# ---- the v5 header follows:
# S9 v5 (2026-10-07, creator: the song switched him/her about every second, hard on the eyes). RE-CUT, same approved
# audio and word timing: HIM for each whole lyric line (1.2 to 2.0 s shots, his face changing inside a shot by face-only
# swaps of the same camera's drawn edits, each with its own mouth set so the flap stays on his words), HER only for three
# reactions (confused; lips twitching -> eyebrow up; breaking into laughter = the ears shot), then the laugh line, the ear
# pull (tugs back: p2s9-pull-b redone) and the close as before. No shot under 1.2 s from the first sung word (3.9) on.
# p2s9-spoon-up (two spoons) stays dropped. v3 / v4 files untouched (make_s9.py, make_s9v4.py, renders).
#   python3 video-p2/s9/make_s9v5.py [--dur | --lead | --narr]  -> video/compositions/s9v5.html, video-p2/s9/foley-v5.txt
# ---- the v3 header follows:
# Generates video/compositions/s9.html AND video-p2/s9/foley.txt (part 2, S9 v3 = STORYBOARD v3: the fast march song in
# quick cuts over five angles, his face changing every line, her ears, the ear pull; then the S11 narrator close and the
# END CARD laid over the pull; v1 = STORYBOARD v2 is in git).   python3 video-p2/s9/make_s9.py
# (--dur scene length, --lead voice offset, --narr narrator offset, --start <shot>, --crops the crop boxes as JSON for make_art.py)
# Audio APPROVED and FIXED, never re-cut: media/voice/s9/approved/s9-audio.mp3 (fast march take 2, 17.01 s) at LEAD 2.90, no gain
# change; media/voice/s11/approved/s11-audio.mp3 (take 1, used to 9.43 s as approved) at NARR_AT, starting over the ear
# pull while they are still laughing (Sourabh: S11 overlaps S9's tail). S10 is cut: the pull keeps swapping through the
# narrator's soft laugh, then pull-b holds with one slow push under the END CARD (the last frame, no fade).
# Lip flap: states-him.json / states-her.json = flap_states.py (one array per speaker, file time, frame 0 = LEAD), gated
# to the on-screen singer's / speaker's windows (STORYBOARD v3 voice table); mouth0 everywhere else. A mouth set is used
# only when its panel is the real S9 art and media/art/mouths/p2s9-<name>/box.json + mouth0..3.png exist.
# Comedy from the throat clear on, but no stickers (the words are sung); sine easing, max push 1.10, hard cuts and hard
# pose swaps only.
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from p2lib import fit, BASE_CSS, FW, FH, frame_db, frame_db2, gate_flap, gate_flap2, gate_flap3

SID = "s9v7"
SINGLE = __import__("os").environ.get("SINGLE") == "1"
# trim (2026-10-08, Sourabh approved): sl ends 0.50 sooner (the idea swap stays at 9.20), mc 1.30 -> 0.80, yk 1.50 -> 0.80,
# the throat clear 0.20 (was 0.50) into ma: -2.00; everything from the throat clear on (song, S11, end card) moves -2.00.
# S9_TRIM=0 rebuilds v7 exactly.
TRIM = float(__import__('os').environ.get('S9_TRIM', '2.00')) != 0
# tight (2026-10-08, version four): the quiet qt 3.00 -> 2.00 and the spoon pick pk 1.50 -> 1.00: everything after moves -1.50
# (her line, the idea, the song, S11, the end card unchanged relative to each other). S9_TIGHT=0 = the v7 trim.
TIGHT = __import__('os').environ.get('S9_TIGHT', '1') == '1' and TRIM
# FILLER-CUT.md #16 to #19 (version five, FILLER=1): qt 2.00 -> 1.50, pk (the spoon lift) dropped, sl's look 1.50 -> 1.10 (the idea
# face keeps its 1.00), the end card tail 1.00 -> 0.60. Her line, the idea, the song, S11 unchanged relative to each other.
FILLER = __import__('os').environ.get('FILLER') == '1' and TIGHT
# V3 (2026-10-08, Sourabh; version two-b stays as it is without V3): her spoon offer and "Khaana kha lo, beta." go; after the
# quiet: HIS VIEW of her, still a little sad (hv, p2s9-ots2-well, the card in her hands), HIS FACE with his inner voice
# "Mummy... abhi bhi udaas hain." (th, p2s9-panic-near, mouth closed: a thought), he takes the spoon himself (si, the spoon
# insert p2s9-spoon), then the idea face as before. Everything from the mic on moves +2.10 against FILLER.
V3 = __import__('os').environ.get('V3') == '1' and FILLER
THOUGHT_AT = 3.20 if V3 else None   # media/voice/s9i/approved/thought.wav (2.30 s) from 0.10 into th
# V3B (2026-10-08, Sourabh: "after the spoon pick until the singing starts: 2 s, smooth, fewer frames"): from the spoon insert's
# end (6.80) to the first sung word exactly 2.00 s: the idea face 0.82, then ONE shot, the spoon raised as a mic with the AHEM
# (p2s8-two-ahem; the throat clear 0.20 in), then the kneel as before. Her "ye kya" (yk) and the mic shot (mc) go; the song
# and every song shot unchanged, 2.88 s sooner.
V3B = V3 and __import__('os').environ.get('V3B') == '1'
PRE_CUT = (((4.18 if V3B else 1.30) if V3 else 3.40) if FILLER else 1.50) if TIGHT else 0.0   # tight: qt -1.00, pk -0.50; filler: qt -1.50, pk -1.50, sl look -0.40
KH_CUT = (3.00 if FILLER else 1.50) if TIGHT else 0.0    # her line moves with qt and pk only
SHIFT = (9.10 if TRIM else 11.10) - PRE_CUT  # v7: every v5 time from the kneel on + SHIFT (trim: 9.10; tight: 7.60)
KHAANA_AT = -1.0 if V3 else round(4.80 - KH_CUT, 2)   # tight: 3.30;                 # her line (file 0.00) on the S9 clock; speech 4.97 to 7.10
IMG = ROOT / "video/assets/img"
LEAD = 2.90 + SHIFT              # v7 14.00: file 0.00 (the throat clear)
NARR_AT = 19.55 + SHIFT          # v7 30.65; S11 file 0.00: her last sound 19.38 + 0.17; his soft laugh (file 0.02 to 1.12) lands on the pull
NARR_LAST = 9.28                 # S11 file: his last word "karo" ends (RMS, -45 dBFS)
NARR_USE = 9.43                  # the approved cut of the S11 take ("cut at 9.43 s before the guard")
TAIL = 0.60 if FILLER else 1.00                      # the END CARD holds after his last word (no fade to black: the card is the last frame;
                                 # the pill lands on "follow karo" at 28.29, so 1.0 s more lets the handle be read)
DUR = round((NARR_AT + NARR_LAST + TAIL) * 30) / 30      # 29.8333 (895 frames)
# ---- END CARD (Sourabh, 2026-10-07): S1's PART 2 title family (Baloo 2 800/600, the thin gold rule #FFC46B), over a soft
# dark gradient rising on the lower 45 percent; inside the safe zone (x 60 to 940, y 230 to 1500), centred on x 500 so the
# right-side icons stay clear. Each element fades in with an 18 px rise, sine, 0.15 s apart: the label, rule and question
# on "Comment mein batao" (S11 file 4.06), the pill on "follow karo" (S11 file 8.74). Nothing bounces; held to the end.
CARD_Q = NARR_AT + 4.06          # 23.61
CARD_F = NARR_AT + 8.74          # 28.29
HANDLE = "@sourabh.anime"

# ---- STAND-INS: art not drawn yet. Each value is a fallback list: the first S9 name that exists as real art wins, else
# the last entry (an S7 v4 asset, the nearest existing panel with the same framing). The real file always wins.
STANDIN = {
    "quiet":      ["p2/p2s8-two-quiet"], "pick": ["p2/p2s8-two-pick"], "offer": ["p2/p2s8-two-offer"],   # v7: the S8 camera panels
    "look":       ["p2/p2s8-two-look"], "idea": ["p2/p2s8-two-idea"],
    "tmic": ["p2/p2s8-two-mic"], "tyekya": ["p2/p2s8-two-yekya"], "tahem": ["p2/p2s8-two-ahem"],   # same-camera two-shots (distance-jump fix)
    "ots2-well":  ["p2/p2s7-ots2-down-v4"],                 # eyes down at the card, same S7 camera
    "ots2-up":    ["p2/p2s7-ots2-recog-soft"],              # shining eyes, looking up at him
    "panic-look": ["panic"], "spoon-up": ["spoon"], "mic-ahem": ["mic"],
    "kneel":      ["p2/p2s7-two-step-v4"],                  # the side-on two-shot camera, him LEFT her RIGHT
    "low":        ["p2/p2s7-ots2-recog-soft"],              # her over his shoulder (standing height), unsure
    "low-glance": ["low", "p2/p2s7-ots2-down-v4"], "low-twitch": ["low", "p2/p2s7-ots2-v4"],
    "low-brow":   ["low", "p2/p2s7-ots2-recog-soft"], "low-break": ["low", "p2/p2s7-ots2-v4"],
    "ears":       ["low", "p2/p2s7-ots2-v4"],
    "sing-strain": ["sing"], "sing-caught": ["sing"], "sing-pop": ["sing"], "sing-peek": ["sing"],
    "hero":       ["sing"], "hero-wink": ["hero", "sing"],
    "side":       ["kneel", "p2/p2s7-two-step-v4"], "side-wince": ["side", "kneel", "p2/p2s7-two-step-v4"],
    "pull":       ["kneel", "p2/p2s7-palm-v4b"],            # her hand at his head, him LEFT her RIGHT
    "pull-b":     ["pull", "kneel", "p2/p2s7-palm-v4c"],
}
PLANNED = ["ots2-well", "ots2-up", "panic", "panic-look", "spoon", "spoon-up", "mic", "mic-ahem", "kneel", "sing", "low",
           "low-glance", "low-twitch", "low-brow", "low-break", "ears", "sing-strain", "sing-caught", "pull", "pull-b",
           "hero", "hero-wink", "side", "side-wince", "sing-pop", "sing-peek"]
MOUTHSETS = ["kneel", "sing", "ears", "hero", "hero-wink", "side", "side-wince", "sing-pop", "two-offer"]

# ---- crops (hd panel px x, y, width, 9:16), applied by make_art.py to the S9 copies. The S7 boxes are listed so the
# view centres of S7 stand-ins (already cropped by s7/make_art.py) map the same way.
OTS2C = (160, 470, 920)          # S7's ots2 family: shots 1 and 5 keep S7's camera exactly
MICC = (83, 113, 1203)           # mic/panic: the art agent's box (ART-MAP: scale 1.197, matches pov-grin's body within a few percent by overlay)
CROP = {n: OTS2C for n in ("ots2-well", "ots2-up")}
# v5 (2026-10-07 late): the new panic / mic art (him about 1 m from her door, half frame) is used uncropped: the old MICC
# box would make him bigger than half the frame. panic-look / mic-ahem are still the OLD framing: their swaps are off.
# CROP.update({n: MICC for n in ("panic", "panic-look", "mic", "mic-ahem")})
CROP.update({n: (0, 0, 1330) for n in ("spoon", "spoon-up")})                  # 1440x2364: keep the hand's left edge
CROP.update({n: (0, 0, 1440) for n in ("sing", "sing-strain", "sing-caught", "sing-pop", "sing-peek")})    # 1440x2781: top-aligned so his pushed face stays below the y 230 safe line (v1 at y 221 put it under the top bar); the hem shows less
KNEELC = (200, 450, 1040)        # kneel/pull: both full figure in the draw; in to both about half the frame, room above her head
CROP.update({n: KNEELC for n in ("kneel", "pull", "pull-b")})
# hero / side (v3): no crop, the full 1440x2559 draw (him about 63 / 56 percent tall already: any crop makes him bigger)
CROP7 = {"p2s7-ots2-v4": OTS2C, "p2s7-ots2-down-v4": OTS2C, "p2s7-ots2-recog-soft": OTS2C,
         "p2s7-two-step-v4": (240, 620, 960), "p2s7-palm-v4b": (220, 400, 1000), "p2s7-palm-v4c": (220, 400, 1000)}

def real(n): return (ROOT / f"media/art/p2s9-{n}-hd.png").exists()
def asset(n):
    """the asset path used for S9 panel n: the real S9 art, else its stand-in chain"""
    if real(n): return f"p2/p2s9-{n}"
    for f in STANDIN.get(n, []):
        if f.startswith("p2/"): return f
        if real(f): return f"p2/p2s9-{f}"
    return f"p2/p2s9-{n}"
ACTIVE_STANDINS = {n: asset(n) for n in PLANNED if not real(n)}

def cpt(a, x, y):
    """hd px of asset a -> px of the cropped asset (1440 wide)"""
    key = a.split("/")[-1]; box = CROP.get(key.replace("p2s9-", "")) if key.startswith("p2s9-") else CROP7.get(key)
    if not box: return (x, y)
    cx, cy, w = box; f = 1440 / w
    return (round((x - cx) * f), round((y - cy) * f))

# ---- view centres, hd px of each asset (the push origin); measured on the art (S7's for its panels)
PT = {"p2s7-ots2-v4": {"eye": (835, 840), "face": (840, 880)}, "p2s7-ots2-down-v4": {"eye": (835, 840), "face": (840, 880)},
      "p2s7-ots2-recog-soft": {"eye": (835, 840), "face": (840, 880)},
      "p2s7-two-step-v4": {"mid": (760, 1100)}, "p2s7-palm-v4b": {"mid": (710, 760)}, "p2s7-palm-v4c": {"mid": (710, 760)},
      "p2s9-panic": {"face": (800, 680)}, "p2s9-mic": {"face": (760, 700)},   # v6: the adult-scale regenerated panels (measured 2026-10-08)
      "p2s9-spoon": {"spoon": (560, 1350)}, "p2s9-sing": {"face": (650, 600)},
      "p2s9-kneel": {"mid": (750, 920), "face": (500, 1100)}, "p2s9-pull": {"mid": (710, 880), "hand": (610, 980)},
      "p2s9-low": {"face": (810, 740)}, "p2s9-ears": {"face": (880, 730)},
      "p2s9-hero": {"face": (720, 630)},                                   # mouth box 520,420,400 (ART-MAP S9 v3)
      "p2s9-side": {"face": (630, 850), "card": (1225, 940)}}              # face box 430,650,400; the card at her waist
for a, b in (("panic-look", "panic"), ("mic-ahem", "mic"), ("spoon-up", "spoon"), ("sing-strain", "sing"), ("sing-caught", "sing"),
             ("pull-b", "pull"), ("low-glance", "low"), ("low-twitch", "low"), ("low-brow", "low"), ("low-break", "low"),
             ("sing-pop", "sing"), ("sing-peek", "sing"), ("hero-wink", "hero"), ("side-wince", "side")):
    PT[f"p2s9-{a}"] = PT[f"p2s9-{b}"]
for n in ("ots2-well", "ots2-up"): PT[f"p2s9-{n}"] = PT["p2s7-ots2-v4"]
for _n in ("quiet", "pick", "offer", "look", "idea", "mic", "yekya", "ahem"): PT[f"p2s8-two-{_n}"] = {"mid": (750, 1000)}   # v7: between their faces, plate and spoon in frame
PT["p2s9-panic-near"] = {"face": (720, 440)}   # V3: measured on the panel (hd px)
PT_DEFAULT = {"eye": (720, 900), "face": (720, 950), "mid": (720, 1100), "spoon": (720, 1280), "hand": (720, 1000)}   # unmeasured real art: refine
def ctr(a, k):
    p = PT.get(a.split("/")[-1], {}).get(k) or PT.get(a.split("/")[-1], {}).get("face") or PT_DEFAULT[k]
    return cpt(a, *p)

# ---- shot table, scene time (STORYBOARD v3, 25 shots). Each row: (sid, S9 panel, t0, t1, (scale from, to), centre key,
# mouth set or None, [(pose panel, on, off or None)] hard swaps, cool grade, note). Push continuity per family: close
# (sing*) 1.00 -> 1.02 -> 1.04 -> 1.07 -> 1.09 -> 1.095; hero 1.00 -> 1.04 -> 1.05 -> 1.06; side 1.00 -> 1.03 -> 1.05;
# low as the table; ears 1.00 -> 1.04 -> 1.07; pull 1.00 -> 1.10.
SHOTS = [   # v5: layers are (pose, on, off or None, mouth set or None)
    ("w1", "ots2-well",   0.00,  1.10, (1.00, 1.03), "eye",   None, [], .03, "her eyes down at the card, welling (no drop); the card back in her hands on the cut"),
    ("pn", "panic",       1.10,  2.00, (1.00, 1.03), "face",  None, [("panic-look", 1.55, None, None)], .03, "HER POV: his grin gone, small panic; eyes dart to the plate (panic-look redrawn on the new panel)"),
    ("sp", "spoon",       2.00,  2.60, (1.00, 1.03), "spoon", None, [("spoon-up", 2.30, None, None)], 0, "INSERT: his right hand takes the spoon, then holds it up (spoon-up redrawn: one spoon)"),
    ("mc", "mic",         2.60,  3.66, (1.00, 1.03), "face",  None, [("mic-ahem", 2.88, None, None)], .03, "the mic pose; the AHEM on the swap (mic-ahem redrawn on the new panel); held through the silence"),
    ("kn", "kneel",       3.66,  4.86, (1.00, 1.02), "mid",   "kneel", [], .03, "L1, WIDE: down on one knee (thump on the cut): Hap-py birth-"),
    ("hr", "hero",        4.86,  6.40, (1.00, 1.04), "face",  "hero", [], .03, "L1: -day Mum-my... the grand held note, eyes shut, chin up"),
    # v5b (creator, late: whoever sings/speaks is on screen; her reactions only in pauses or the last part of a line)
    ("sd", "side",        6.40,  8.40, (1.00, 1.04), ("face", "card"), "side", [], .03, "L2 on HIM: (-my) Class 2 mein jo ba-: proud, his LEFT hand points at the card"),
    ("lo", "low-glance",  8.40,  9.60, (1.00, 1.02), "face",  None, [], .03, "HER REACTION 1: confused, eyes to the card, on the held -ya (the end of L2) and the gap"),
    ("hw", "hero-wink",   9.60, 10.80, (1.04, 1.06), "face",  "hero-wink", [], .03, "L3 on HIM: Aaj bhi wahi: the cheeky WINK"),
    ("tw", "low-twitch", 10.80, 12.00, (1.03, 1.05), "face",  None, [("low-brow", 11.40, None, None)], .03,
     "HER REACTION 2 on the end of L3 (banaya) and the gap: LIPS TWITCH, then the EYEBROW UP (face swap 11.40)"),
    ("sg", "sing",       12.00, 14.80, (1.04, 1.09), "face", "sing", [("sing-strain", 12.90, 13.70, None), ("sing-peek", 14.24, None, None)], .03,
     "L4 on HIM, one close: Kyunki drawing (sing + flap); the STRAIN on karna and the pause; ab tak (flap); the PEEK on na aaya and the crack"),
    ("e1", "ears",       14.80, 16.30, (1.00, 1.04), "face",  "ears", [], .03, "HER REACTION 3, BREAKING INTO LAUGHTER: ears shut; Bas karo, beta..."),
    ("ct", "sing-caught", 16.30, 16.94, (1.06, 1.08), "face", None, [], .03, "CAUGHT: eyes open, sheepish (in the pause between her two lines)"),
    ("e2", "ears",       16.94, 19.40, (1.04, 1.07), "face",  "ears", [], .03, "...toh tum game hi khel lo!"),
    ("pl", "pull",       19.40, DUR,   (1.00, 1.10), ("hand", "mid"), None,
     [("pull-b", 19.90, 20.75, None), ("pull-b", 21.50, None, None)], .03,
     "the ear pull (art mirrored, accepted: card in her LEFT, pinch with her RIGHT): tug 19.90, ease 20.75, tug 21.50 and hold under the narrator and the end card"),
]
# ---- v6: the new set-up, then v5 from the kneel shifted by SHIFT
def _sh(r):
    return (r[0], r[1], round(r[2] + SHIFT, 2), r[3] if r[3] is DUR else round(r[3] + SHIFT, 2)) + r[4:7] + \
           ([(l[0], round(l[1] + SHIFT, 2), None if l[2] is None else round(l[2] + SHIFT, 2), l[3]) for l in r[7]],) + r[8:]
PRE = [
    ("qt", "quiet",     0.00,  3.00, (1.00, 1.04), "mid",  None, [], .03, "the laugh gone: they look away, he rubs his neck; the bed fades out, then silence and the hall clock"),
    ("pk", "pick",      3.00,  4.50, (1.00, 1.03), "mid",  None, [], .03, "still the mother: she turns to the chest and lifts the spoon off the plate"),
    ("ho", "offer",     4.50,  7.70, (1.00, 1.04), "mid",  "two-offer", [], .03, "she holds the spoon out to him: Khaana kha lo, beta. (on her, her mouth set; mouth0 closed in the silences)"),
    ("sl", "look",      7.70, 10.70, (1.00, 1.04), "mid",  None, [("idea", 9.20, None, None)], .03, "the spoon in his hand, he looks at it; hard swap 9.20: he looks up at her, the idea, a slow mischievous smile"),
    # distance-jump fix (2026-10-08): the same two-shot camera as the spoon beats (was p2s9-mic / p2s9-low / p2s9-mic-ahem, far down the hall)
    ("mc", "tmic",     10.70, 12.00, (1.00, 1.03), "mid",  None, [], .03, "raised like a mic: eyes shut, hand on heart (two-shot)"),
    ("yk", "tyekya",   12.00, 13.50, (1.00, 1.02), "mid",  None, [], .03, "her 'ye kya?': confused, brows knit, the card in her hand (two-shot)"),
    ("ma", "tahem",    13.50, 14.76, (1.03, 1.05), "mid",  None, [], .03, "the AHEM (throat clear 14.00) on the two-shot; rides straight into the song"),
]
if TRIM:   # (sid, t0, t1) new times; sl keeps its idea swap at 9.20
    _NT = {"sl": (7.70, 10.20), "mc": (10.20, 11.00), "yk": (11.00, 11.80), "ma": (11.80, 3.66 + SHIFT + PRE_CUT)}
    PRE = [r[:2] + _NT[r[0]] + r[4:] if r[0] in _NT else r for r in PRE]
if PRE_CUT:   # tight: qt and pk shorter, the rest of PRE moves up
    _NT2 = {"qt": (0.00, 2.00), "pk": (2.00, 3.00)}
    if FILLER:   # qt 1.50, no pk, ho 1.50 to 4.70, sl 4.70 to 6.80 (the idea swap 1.10 in), then -3.40
        _NT2 = {"qt": (0.00, 1.50), "ho": (1.50, 4.70), "sl": (4.70, 6.80)}
        PRE = [r for r in PRE if r[0] != "pk"]
        PRE = [r[:7] + ([(l[0], 5.80) + tuple(l[2:]) for l in r[7]],) + r[8:] if r[0] == "sl" else r for r in PRE]
    if V3:
        _NT2 = {"qt": (0.00, 1.50), "hv": (1.50, 3.10), "th": (3.10, 5.80), "si": (5.80, 6.80), "sl": (6.80, 8.90)}
        if V3B: _NT2.update({"sl": (6.80, 7.62), "ma": (7.62, round(3.66 + 9.10 - PRE_CUT, 2))})
        _q = [r for r in PRE if r[0] == "qt"]
        PRE = _q + [
            ("hv", "ots2-well",  1.50, 3.10, (1.00, 1.03), "eye",   None, [], .03, "V3 HIS VIEW: her, still a little sad, eyes on the card in her hands (one drawing, slow push)"),
            ("th", "panic-near", 3.10, 5.80, (1.00, 1.03), "face",  None, [], .03, "V3 HIS FACE: his inner voice 'Mummy... abhi bhi udaas hain.' (a thought: mouth closed, no flap)"),
            ("si", "spoon",      5.80, 6.80, (1.00, 1.03), "spoon", None, [], 0,   "V3 INSERT: he takes the spoon off the plate himself"),
        ] + [r for r in PRE if r[0] not in ("qt", "ho") + (("mc", "yk") if V3B else ())]
    PRE = [r[:2] + (_NT2[r[0]] if r[0] in _NT2 else (round(r[2] - PRE_CUT, 2), round(r[3] - PRE_CUT, 2))) + r[4:]
           + () for r in PRE]
    PRE = [r[:7] + ([(l[0], round(l[1] - PRE_CUT, 2)) + tuple(l[2:]) for l in r[7]],) + r[8:] if r[0] not in _NT2 else r for r in PRE]
if TRIM:
    assert abs(LEAD - 0.20 - [r for r in PRE if r[0] == "ma"][0][2]) < 1e-6   # the throat clear 0.20 into ma
SHOTS = PRE + [_sh(r) for r in SHOTS if r[0] not in ("w1", "pn", "sp", "mc")]
# SINGLE (2026-10-08, Sourabh: one drawing per shot, only a slow push and the speaker's flap; no mid-shot swap between
# different drawings): sl holds the idea face (the comic turn), tw the eyebrow up, sg the singing face (flap through the
# whole line), pl the ear pull without the tug swaps. SINGLE=0 = the swaps as before.
if SINGLE:
    _BASE = {"sl": "idea", "tw": "low-brow"}
    SHOTS = [r[:1] + (_BASE.get(r[0], r[1]),) + r[2:7] + ([],) + r[8:] if r[0] in ("sl", "tw", "sg", "pl") else r for r in SHOTS]
# (creator, 2026-10-08: nothing cut at the frame edge) the ear pull pushed to 1.10 cut her head at the top: 1.00 -> 1.04 on the middle
SHOTS = [r[:4] + ((1.00, 1.04), "mid") + r[6:] if r[0] == "pl" else r for r in SHOTS]
assert all(abs(a[3] - b[2]) < 1e-6 for a, b in zip(SHOTS, SHOTS[1:])), [(a[0], a[3], b[2]) for a, b in zip(SHOTS, SHOTS[1:])]
START = {s[0]: s[2] for s in SHOTS}

# lip flap: mouth set -> (speaker, windows in scene s, max state)
FLAPW = {"kneel":      ("him", [(3.88, 4.84)], 3),                     # v5: Hap-py birth-
         "sing":       ("him", [(12.00, 14.80)] if SINGLE else [(12.00, 12.90), (13.70, 14.24)], 3),   # SINGLE: one drawing, the flap on the whole L4 line    # v5b: Kyunki drawing, ab tak (the L4 close)
         "hero":       ("him", [(4.88, 6.40)], 3),                      # v5: -day Mum-my
         "sing-pop":   ("him", [(6.84, 7.80)], 3),                      # (not used in v5)
         "side":       ("him", [(6.40, 8.40)], 3),                      # v5b: the -my tail, Class 2 mein jo ba-
         "hero-wink":  ("him", [(9.60, 10.80)], 3),                     # v5b: Aaj bhi wahi
         "side-wince": ("him", [(12.04, 12.32)], 3),                    # (not used in v5)
         "ears":       ("her", [(14.84, 14.98), (15.00, 16.28), (16.96, 19.38)], 3)}   # v5b: both her lines on screen
def mdir(m): return "p2s8-two-offer" if m == "two-offer" else f"p2s9-{m}"   # v7: her S8-camera talking panel's set
def mouth_box(m):
    d = ROOT / f"media/art/mouths/{mdir(m)}"
    if not ((real(m) or m == "two-offer") and (d / "box.json").exists() and all((d / f"mouth{k}.png").exists() for k in range(4))): return None
    return json.load(open(d / "box.json"))["box"]
FLAPW = {k: (w, [(a + SHIFT, b + SHIFT) for a, b in wins], c) for k, (w, wins, c) in FLAPW.items()}   # v6/v7
FLAPW["two-offer"] = ("khaana", [(round(KHAANA_AT + 0.17, 2), round(KHAANA_AT + 2.30, 2))], 3)   # (v7: 4.97 to 7.10)   # v7: Khaana kha lo, beta. (gated: mouth0 closed outside it)
MOUTH_OK = {m: mouth_box(m) is not None for m in MOUTHSETS}
ST = {w: json.load(open(HERE / f"states-{w}.json"))["states"] for w in ("him", "her", "khaana")}   # khaana: scripts/lipflap.py on the take
ST0 = {"him": None, "her": None, "khaana": KHAANA_AT}   # the file 0.00 of each states array (None = LEAD)

def flap_states(m, t0, t1):
    who, wins, cap = FLAPW[m]; st = ST[who]; out = []
    for k in range(round((t1 - t0) * 30)):
        t = t0 + k / 30; f = round((t - (ST0[who] if ST0[who] is not None else LEAD)) * 30)
        on = any(a - 1 / 30 <= t < b for a, b in wins) and 0 <= f < len(st)
        out.append(min(st[f], cap) if on else 0)
    if V3B and who in ("him", "her"):   # V3B: the mouth opens only on the sung / spoken sound of the song take
        if not SONG_DB: SONG_DB.extend(frame_db(ROOT / "media/voice/s9/approved/s9-audio.mp3"))
        en = [SONG_DB[f] if 0 <= f < len(SONG_DB) else None for f in (round((t0 + k / 30 - LEAD) * 30) for k in range(len(out)))]
        if __import__('os').environ.get('V3D') == '1':   # v3d: word-smooth
            if not SONG_DB2: SONG_DB2.extend(frame_db2(ROOT / "media/voice/s9/approved/s9-audio.mp3"))
            en2 = [SONG_DB2[f] if 0 <= f < len(SONG_DB2) else None for f in (round((t0 + k / 30 - LEAD) * 30) for k in range(len(out)))]
            out, _w = gate_flap3(out, en2)
        elif __import__('os').environ.get('GATE2') == '1':   # v3c: the stricter rule; blips logged for the report
            out, rm = gate_flap2(out, en); BLIPS.extend((round(t0 + i / 30, 3), round(t0 + j / 30, 3)) for i, j in rm)
        else: out = gate_flap(out, en)
    return out
BLIPS = []
SONG_DB = []; SONG_DB2 = []

_H = {}
def panel_h(a):
    if a not in _H:
        from PIL import Image
        p = IMG / f"{a}.png"; _H[a] = Image.open(p).size[1] if p.exists() else 2560
    return _H[a]

def view(a, s, c):
    h = panel_h(a); sc, ox, oy = fit(h)
    X, Y = c[0] * sc - ox, c[1] * sc - oy
    x = min(0, max(FW - FW * s, FW / 2 - s * X)); y = min(0, max(FH - FH * s, FH / 2 - s * Y))
    return round(x, 1), round(y, 1)

def img(src):
    if not (IMG / f"{src}.png").exists():
        return f'<div class="panel" style="position:absolute;inset:0;background:#141826;color:#8892b0;font:700 48px sans-serif;display:flex;align-items:center;justify-content:center">MISSING {src}</div>'
    return f'<img class="panel" src="assets/img/{src}.png" alt="" />'

def mouths(pre, m, a):
    x, y, sz = mouth_box(m); box = CROP.get(m)
    if box:
        cx, cy, w = box; f = 1440 / w; x, y, sz = (x - cx) * f, (y - cy) * f, sz * f
    s, ox, oy = fit(panel_h(a)); L, T, S = x * s - ox, y * s - oy, sz * s
    return "".join(f'<img class="mouth" id="s9v7-{pre}m{k}" src="assets/img/mouths/{mdir(m)}/mouth{k}.png" style="left:{L:.1f}px;top:{T:.1f}px;width:{S:.1f}px;height:{S:.1f}px;opacity:{1 if k == 0 else 0}" alt="" />' for k in range(4))

def build():
    shots, move, poses, flaps = [], [], [], []
    for sid, pn, t0, t1, (a, b), ck, mset, layers, cool, note in SHOTS:
        A = asset(pn); ck0, ck1 = ck if isinstance(ck, tuple) else (ck, ck); c, c1 = ctr(A, ck0), ctr(A, ck1)
        body = [img(A)]
        if mset and MOUTH_OK[mset]: body.append(mouths(sid, mset, A)); flaps.append([sid, t0, flap_states(mset, t0, t1)])
        for k, (pose, on, off, lm) in enumerate(layers):
            if asset(pose) == A: continue                       # a stand-in identical to its base: no fake swap
            inner = ""
            if lm and MOUTH_OK[lm]:                             # v5: a face swap carrying its own mouth set (the flap stays on)
                inner = mouths(f"{sid}d{k}", lm, asset(pose)); flaps.append([f"{sid}d{k}", t0, flap_states(lm, t0, t1)])
            body.append(f'<div id="s9v7-{sid}d{k}" style="position:absolute;inset:0;opacity:0">{img(asset(pose))}{inner}</div>')
            poses.append(f'  set0(P("{sid}d{k}"), {{ opacity: 0 }}); tl.set(P("{sid}d{k}"), {{ opacity: 1 }}, {on:.3f});'
                         + (f' tl.set(P("{sid}d{k}"), {{ opacity: 0 }}, {off:.3f});' if off else ""))
        if cool: body.append(f'<div class="cool" style="opacity:{cool}"></div>')
        body.append('<div class="vig"></div>')
        shots.append(f'<!-- {sid}: {pn} = {A} {t0:.2f} to {t1:.2f}: {note} -->\n<div class="shot" id="s9v7-{sid}" style="opacity:{1 if sid == SHOTS[0][0] else 0}"><div class="kb" id="s9v7-{sid}kb">\n  '
                     + "\n  ".join(body) + "\n</div></div>")
        xa, ya = view(A, a, c); xb, yb = view(A, b, c1)
        move.append(f'  gsap.set(P("{sid}kb"), {{ transformOrigin: "0px 0px" }}); set0(P("{sid}kb"), {{ scale: {a:.3f}, x: {xa}, y: {ya} }});')
        move.append(f'  tl.to(P("{sid}kb"), {{ scale: {b:.3f}, x: {xb}, y: {yb}, duration: {t1 - t0:.3f}, ease: "sine.inOut" }}, {t0:.2f});')
    shots_js = [[s[0], s[2], s[3]] for s in SHOTS]

    JS = f'''window.__timelines = window.__timelines || {{}};
(function () {{
  // generated by video-p2/s9/make_s9.py (edit there). {DUR:.4f} s; S9 0.00 = the end of S7; the song at {LEAD} s, the narrator at {NARR_AT} s.
  const SID = "{SID}", DUR = {DUR:.4f};
  const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
  const tl = gsap.timeline({{ paused: true }});
  const set0 = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};

  // ---- hard cuts
  const SHOTS = {json.dumps(shots_js)};
  SHOTS.forEach(([s, t0], i) => {{ set0(P(s), {{ opacity: i === 0 ? 1 : 0 }}); if (i > 0) {{ tl.set(P(SHOTS[i - 1][0]), {{ opacity: 0 }}, t0); tl.set(P(s), {{ opacity: 1 }}, t0); }} }});

  // ---- one slow whole-panel push per shot (all <= 1.10, sine)
{chr(10).join(move)}

  // ---- drawn poses: hard swaps
{chr(10).join(poses)}

  // ---- lip flap: only the on-screen singer / speaker, only on their own sound; mouth0 otherwise
  const FLAPS = {json.dumps(flaps)};
  FLAPS.forEach(([s, t0, st]) => {{
    const el = [0, 1, 2, 3].map((k) => P(s + "m" + k));
    el.forEach((e, k) => set0(e, {{ opacity: k === 0 ? 1 : 0 }}));
    let prev = 0;
    st.forEach((v, f) => {{ if (v === prev) return; el.forEach((e, k) => tl.set(e, {{ opacity: k === v ? 1 : 0 }}, t0 + f / 30)); prev = v; }});
    el.forEach((e, k) => tl.set(e, {{ opacity: k === 0 ? 1 : 0 }}, t0 + st.length / 30));
  }});

  // ---- END CARD: the gradient rises, then label / rule / question (0.15 s apart) on "Comment mein batao"; the pill on "follow karo"
  set0(P("egrad"), {{ opacity: 0, y: 60 }}); tl.to(P("egrad"), {{ opacity: 1, y: 0, duration: 0.9, ease: "sine.inOut" }}, {CARD_Q - 0.45:.3f});
  [["elab", 0], ["erule", 0.15], ["eq", 0.30]].forEach(([k, d]) => {{ set0(P(k), {{ opacity: 0, y: 18 }}); tl.to(P(k), {{ opacity: 1, y: 0, duration: 0.55, ease: "sine.out" }}, {CARD_Q:.3f} + d); }});
  set0(P("epill"), {{ opacity: 0, y: 18 }}); tl.to(P("epill"), {{ opacity: 1, y: 0, duration: 0.55, ease: "sine.out" }}, {CARD_F:.3f});

  tl.set({{}}, {{}}, DUR);
  window.__timelines[SID] = tl;
}})();'''

    html = f'''<!doctype html>
<html><head><meta charset="UTF-8" /></head><body>
<template>
<style>
[id="s9v7-root"] {{ position: absolute; inset: 0; }}
{BASE_CSS}
.mouth {{ position: absolute; display: block; }}
@font-face {{ font-family: "Baloo 2"; font-weight: 600; src: url("assets/fonts/baloo2-latin-600.woff2") format("woff2"); }}
/* END CARD: the PART 2 title family (S1): Baloo 2, the thin gold rule; stage level, outside every push */
.egrad {{ position: absolute; left: 0; top: 880px; width: 1080px; height: 1040px; background: linear-gradient(180deg, rgba(6,6,14,0) 0%, rgba(6,6,14,.45) 18%, rgba(6,6,14,.78) 34%, rgba(6,6,14,.86) 55%, rgba(6,6,14,.90) 100%); }}
.ecard {{ position: absolute; left: 60px; width: 880px; top: 1120px; text-align: center; font-family: "Baloo 2", sans-serif; }}
.elab {{ font-weight: 800; font-size: 38px; line-height: 44px; letter-spacing: 8px; color: #FFC46B; padding-left: 8px; text-shadow: 0 2px 10px rgba(0,0,0,.6); }}
.erule {{ height: 6px; width: 220px; margin: 16px auto 0; border-radius: 3px; background: #FFC46B; }}
.eq {{ font-weight: 800; font-size: 68px; line-height: 80px; margin-top: 22px; color: #FFF4E6; text-shadow: 0 4px 22px rgba(0,0,0,.7); }}
.epill {{ display: inline-flex; align-items: center; gap: 14px; margin-top: 28px; padding: 16px 40px 12px 30px; border-radius: 60px; background: #FFFFFF;
  box-shadow: 0 8px 28px rgba(0,0,0,.45); font-size: 46px; line-height: 56px; color: #1E1830; white-space: nowrap; }}
.epill .eheart {{ flex: none; margin-top: -4px; }}
.epill .ef {{ font-weight: 800; }}
.epill .eh {{ font-weight: 600; color: #4A3F63; margin-left: 4px; }}
</style>
<div id="s9v7-root" data-composition-id="s9v7" data-width="1080" data-height="1920">
<div class="stage">
{chr(10).join(shots)}
<div class="egrad" id="s9v7-egrad"></div>
<div class="ecard">
  <div class="elab" id="s9v7-elab">COMMENT KARO</div>
  <div class="erule" id="s9v7-erule"></div>
  <div class="eq" id="s9v7-eq">Aapne Mummy ko last gift<br />kya diya tha?</div>
  <div class="epill" id="s9v7-epill"><svg class="eheart" viewBox="0 0 24 24" width="40" height="40" aria-hidden="true"><path d="M12 21.2l-1.4-1.3C5.4 15.2 2 12.1 2 8.3 2 5.2 4.4 2.8 7.5 2.8c1.7 0 3.4.8 4.5 2.1 1.1-1.3 2.8-2.1 4.5-2.1 3.1 0 5.5 2.4 5.5 5.5 0 3.8-3.4 6.9-8.6 11.6L12 21.2z" fill="#E0475B"/></svg><span class="ef">Follow</span><span class="eh">{HANDLE}</span></div>
</div>
</div></div>
<script>
{JS}
</script>
</template></body></html>
'''
    out = ROOT / "video/compositions/s9v7.html"
    out.write_text(html)
    (ROOT / "video/specs").mkdir(exist_ok=True); (ROOT / "video/specs/s9v7.json").write_text(json.dumps({"duration": DUR}) + "\n")
    print("wrote", out, len(html), "bytes;", sum(len(f[2]) for f in flaps), "flap frames; mouths:", MOUTH_OK)
    if ACTIVE_STANDINS: print("STAND-INS active:", ", ".join(f"{k} -> {v}" for k, v in ACTIVE_STANDINS.items()))

# ---- foley.txt (the cue format of s7/mix.sh: time file gain [src_start src_dur] [filter]); scene time (STORYBOARD v3 SOUND LIST)
S9S, S7S = "video-p2/s9/sfx", "video-p2/s7/sfx"
CARD_G = 0.125                    # S7's CARD_G
FOLEY = [  # (time, file, gain, extra, note)
    (0.03, "P1/media/sfx/paper-fold-crease.mp3", round(CARD_G * 0.6, 4), "0 0.12 hp600", "the card back between her fingers (the hand-back, on the cut)"),
    (2.32, f"{S9S}/spoon-clink.wav", 1.0, "", "the spoon lifted off the steel plate (small; silence from 2.20)"),
    (3.64, "P1/media/sfx/swish-soft.mp3", 0.04, "0 0.15 2500", "his track pants as he drops"),
    (3.66, f"{S9S}/knee.wav", 1.0, "", "his knee on the tile, on the v5 cut to the kneel (in the silence before Hap-)"),
    (14.78, f"{S7S}/bangle.wav", 2.1, "", "her bangles as her hands go to her ears (0.7x S7)"),
    (19.43, f"{S7S}/bangle.wav", 2.4, "", "her bangles at the ear pull (0.8x S7)"),
    (19.55, "P1/media/sfx/swish-soft.mp3", 0.024, "0 0.15 600", "his slide scuffs the tile as he tips (S7's step scuff, 0.8x)"),
    (21.52, f"{S7S}/bangle.wav", 1.6, "", "her bangles, the second tug, softer"),
]
FOLEY = [  # v7: the set-up's sounds (the hall clock, soft, in the silence 0.80 to 11.10), then v5's from her ears on, + SHIFT
    (6.10 if V3 else -1.0 if FILLER else 2.50 if PRE_CUT else 3.60, f"{S9S}/spoon-clink.wav", 0.6, "", "pk: the spoon lifted off the steel plate, a soft tink (0.50 / 0.60 into pk)"),
    (round(3.64 + SHIFT, 2), "P1/media/sfx/swish-soft.mp3", 0.04, "0 0.15 2500", "his track pants as he drops"),
    (round(3.66 + SHIFT, 2), f"{S9S}/knee.wav", 1.0, "", "his knee on the tile, on the cut to the kneel"),
] + [(round(0.80 + k, 2), "P1/media/sfx/clock-tick.mp3", 0.02, f"{'0.495' if k % 2 == 0 else '0.995'} 0.205 1500", "the hall clock (S7's), soft") for k in range(11) if 0.80 + k < LEAD - 0.6] + [(round(t + SHIFT, 2), f, g, ex, n) for t, f, g, ex, n in FOLEY if t >= 14.0]
def write_foley():
    L = ["# GENERATED by make_s9v7.py (edit FOLEY there). Part 2 S9 v7 foley: time file gain [src_start src_dur] [filter]",
         "# (scene time; P1 = part 1 project dir; filter: a number = low-pass Hz, hpN = high-pass, lpN = low-pass).",
         "# Sad mode to 2.20 (only the card), then small real sounds; the throat clear is the first comic sound (in the voice)."]
    for t, f, g, ex, note in FOLEY:
        if t < 0: continue   # (FILLER: the pk spoon lift goes with its shot)
        L.append(f"# {note}"); L.append(f"{t:<6.2f} {f} {g} {ex}".rstrip())
    (HERE / "foley-v7.txt").write_text("\n".join(L) + "\n")

if __name__ == "__main__":
    if "--dur" in sys.argv: print(f"{DUR:.4f}")
    elif "--lead" in sys.argv: print(f"{LEAD:.2f}")
    elif "--khaana" in sys.argv: print(f"{KHAANA_AT:.2f}")
    elif "--thought" in sys.argv: print(f"{THOUGHT_AT:.2f}" if THOUGHT_AT is not None else "-1")
    elif "--narr" in sys.argv: print(f"{NARR_AT:.2f}")
    elif "--crops" in sys.argv: print(json.dumps(CROP))
    elif "--standins" in sys.argv: print(json.dumps(ACTIVE_STANDINS))
    elif "--start" in sys.argv: print(f"{START[sys.argv[sys.argv.index('--start') + 1]]:.2f}")
    else: build(); write_foley(); print("wrote foley-v7.txt;", " ".join(f"{s[0]}:{s[2]:.2f}" for s in SHOTS), "end", f"{DUR:.4f}")
