"""Film 02 audio v1: the ONE cue sheet. Cuts, lines, room beds, foley and music cues all live here; build.py renders
stems, the mix, timeline.json and the scene clips from it, so nothing can drift apart.
Times are film seconds. Cut lengths follow director/DIRECTOR-PLAN.md revision 1; every change is listed in CHANGES."""
import os
from common import OLD, DT, FS, AUDIO

# ---------------------------------------------------------------- cuts (id, length s) in order
HOOK_LAG = 0.148   # the posted hook.wav runs 0.148 s ahead of its timeline.json: hook cuts follow the real audio
CUTS = [
    ("H1", 2.900 - HOOK_LAG), ("H2", 1.50), ("H3a", 1.96), ("H3b", 0.94), ("H3c", 1.26), ("H4", 1.04), ("H5", 1.46),
    ("H6", 2.00), ("H7", 0.84 + HOOK_LAG),
    ("S1-01", 2.60), ("S1-02", 3.05), ("S1-03", 3.70), ("S1-04", 1.50), ("S1-05", 3.00), ("S1-06", 1.90), ("S1-07", 1.80),
    ("S1-08", 2.30),
    # v5 (render/QA-rough1.md section 2, fix 1, adapted to v4's S2): S2-03 and S5-15 dropped, S3-02 split in three
    ("S2-01", 2.50), ("S2-02", 2.50), ("S2-04", 2.00),
    ("S2-06", 2.00), ("S2-07", 2.00), ("S2-08", 2.00), ("S2-09", 2.00), ("S2-05", 2.50), ("S2-10", 3.50),
    ("S3-01", 2.20), ("S3-02", 2.50), ("S3-02b", 1.50), ("S3-02c", 2.00), ("S3-03", 2.30), ("S3-04", 1.50), ("S3-05", 3.00),
    ("S4-01", 3.00), ("S4-02", 2.50), ("S4-03", 3.00), ("S4-04", 2.50), ("S4-05", 4.00),
    ("S5-01", 2.00), ("S5-02", 2.78), ("S5-03", 2.27), ("S5-04", 1.00), ("S5-05", 4.20), ("S5-06", 1.00), ("S5-07", 0.94),
    ("S5-08", 1.26), ("S5-09", 1.04), ("S5-10", 3.50), ("S5-11", 1.50), ("S5-12", 2.50), ("S5-13", 1.50), ("S5-14", 2.50),
    ("S5-16", 5.00),
    ("S6-01", 2.50), ("S6-02", 2.00), ("S6-03", 3.50), ("S6-04", 4.00), ("S6-05", 4.50), ("S6-06", 3.50), ("S6-07", 3.50),
    ("S7-01", 1.50), ("S7-02", 1.50), ("S7-03", 2.83), ("S7-04", 2.00), ("S7-05", 2.50), ("S7-06", 2.10), ("S7-07", 2.50),
    ("S7-08", 2.00), ("S7-09", 1.50), ("S7-10", 2.00), ("S7-11", 3.50), ("S7-12", 3.00), ("S7-13", 4.00),
    ("S8-01", 3.50), ("S8-02", 3.50), ("S8-03", 4.50), ("S8-04", 4.00),
]
TAIL = 2.0          # the bed tails out after S8-04 (the ending is not decided)
HOOK_END = 13.90    # the posted hook audio is used verbatim up to here (cut as join-c.sh did)

CUT_T = {}
_t = 0.0
for _id, _d in CUTS:
    CUT_T[_id] = round(_t, 3)
    _t += _d
END_PICTURE = round(_t, 3)
TOTAL = round(_t + TAIL, 3)


def at(cut, dt=0.0):
    return round(CUT_T[cut] + dt, 3)


# Every cut length that differs from the plan (plan value, reason)
CHANGES = {
    "H1": (2.90, "the posted hook.wav runs 0.148 s ahead of its timeline.json (cross-correlated on voice, clang and rewind); every hook cut moves 0.148 s earlier so picture meets sound"),
    "H7": (0.84, "takes the 0.148 s back so S1-01 still starts at 13.90 (the hook cut point of the posted join)"),
    "S1-02": (2.70, "+0.35: room after the narrator's last word before her line; the narrator take ends at 19.23 and her line starts 19.75 on S1-03"),
    "S1-03": (3.20, "+0.50: her line is 2.80 s and starts 0.2 s into the shot; his 'Haan haan' starts 0.2 s after her last word, still on her settle"),
    "S2-01": (3.00, "unchanged length; every S2 to S8 time is later than the plan by the S1 additions"),
    "S5-02": (2.40, "+0.38: the take runs continuous from 'Beta!' to the split before 'halwa' (2.98 s); her 'Beta!' starts 0.2 s before this cut, over her back in S5-01"),
    "S5-03": (2.70, "-0.43: his shout comes 0.05 s after her 'Aaj toh...' as posted (he cuts her off), and starts 0.15 s before his face"),
    "S5-04": (1.50, "-0.50: the cut back to her face lands right after 'Mummy!' (the take runs on unbroken: no pause added)"),
    "S7-03": (2.40, "+0.43: Neha's 'Bhaiya! ... wish kiya na?' is 2.28 s with no gap; the cut lands in her real pause before 'Kya gift diya?'"),
    "S8-01": (4.00, "-0.50: so 'bas ek ghanta bacha hai' lands on S8-03 with the narrator take unchanged"),
    "S8-02": (4.00, "-0.50: same reason"),
    # v5 trims (render/QA-rough1.md section 2): the drag cut, the big holds kept
    "S1-08": (3.50, "v5 QA trim: tail 1.2 s"), "S2-01": (3.00, "v5 QA trim: tail 0.5 s"),
    "S2-04": (2.50, "v5 QA trim: head 0.5 s (the door close moves with the picture)"),
    "S2-05": (3.00, "v5 QA trim: tail 0.5 s (the ring stays; its tail over the cut is shorter)"),
    "S3-01": (3.00, "v5 QA trim: head 0.8 s (latch, step and his laugh move with the picture)"),
    "S3-02": (6.00, "v5 QA split: 2.5 her 'Lo beta, mandir ka prasad' / S3-02b 1.5 him laughing on the call, not hearing / S3-02c 2.0 her '...bhi laayi hoon'"),
    "S3-02b": (0.0, "v5 new: the middle of the old S3-02 (him on the call, her line runs on over him)"),
    "S3-02c": (0.0, "v5 new: the end of the old S3-02 (her, '...kaju katli bhi laayi hoon')"),
    "S3-03": (3.00, "v5 QA trim: tail 0.7 s"), "S3-05": (5.50, "v5 QA trim: head 1.5 s, tail 1.0 s"),
    "S4-01": (4.00, "v5 QA trim: tail 1.0 s"), "S4-02": (3.50, "v5 QA trim: tail 1.0 s"),
    "S4-03": (4.00, "v5 QA trim: head 1.0 s (his far laugh and the click move with the picture)"),
    "S4-04": (4.50, "v5 QA trim: tail 2.0 s"), "S4-05": (6.00, "v5 QA trim: tail 2.0 s"),
    "S5-01": (3.00, "v5 QA trim: head 1.0 s (the ladle moves with the picture)"), "S5-05": (4.50, "v5 QA trim: tail 0.3 s"),
    "S5-06": (1.50, "v5 QA trim: head 0.5 s"), "S5-11": (2.00, "v5 QA trim: tail 0.5 s"),
    "S5-12": (5.00, "v5 QA trim: head 1.0 s, tail 1.5 s"), "S5-13": (3.00, "v5 QA trim: head 1.0 s, tail 0.5 s"),
    "S5-14": (3.00, "v5 QA trim: tail 0.5 s"), "S5-16": (6.00, "v5 QA trim: head 0.5 s, tail 0.5 s (S5-15 dropped before it)"),
    "S6-02": (3.00, "v5 QA trim: tail 1.0 s"), "S6-03": (4.00, "v5 QA trim: tail 0.5 s"), "S6-05": (5.00, "v5 QA trim: tail 0.5 s"),
    "S6-06": (6.00, "v5 QA trim: tail 2.5 s"), "S6-07": (7.00, "v5 QA trim: tail 3.5 s"),
    "S7-01": (2.00, "v5 QA trim: tail 0.5 s (one gunshot goes)"), "S7-04": (3.00, "v5 QA trim: tail 1.0 s"),
    "S7-05": (3.00, "v5 QA trim: tail 0.5 s"), "S7-09": (2.00, "v5 QA trim: tail 0.5 s"), "S7-10": (3.00, "v5 QA trim: tail 1.0 s"),
    "S7-11": (4.50, "v5 QA trim: tail 1.0 s"), "S7-12": (4.00, "v5 QA trim: tail 1.0 s"), "S8-03": (6.00, "v5 QA trim: tail 1.5 s"),
    "S2-06": (2.50, "new in v4 (director/S2-STRUGGLE.md, approved 2026-11-14): out of the gate, the lane; v5 2.0 (tail)"),
    "S2-07": (2.00, "new in v4: the auto that does not stop"),
    "S2-08": (2.50, "new in v4: the walk in the sun; v5 2.0 (tail)"),
    "S2-09": (2.50, "new in v4: the temple steps; v5 2.0 (tail)"),
    "S2-10": (4.00, "new in v4: back at her own front door, the smile put back on; v5 3.5 (tail)"),
}

# ---------------------------------------------------------------- voice lines
# Sources: the posted voice track video-v9b/voice/voice-full-b.wav (the approved takes as posted, -18 LUFS per beat;
# Neha's phone band and the grey echoes are already in it). (b0, b1) = slice in that file; split points sit in measured
# pauses (envelope) or, for "gajar ka | halwa", in the -53 dB stop gap at 2.98 s into the take.
VB = os.path.join(OLD, "video-v9b/voice/voice-full-b.wav")
LINES = [
    # id, who, text, b0, b1, film_in, perspective, gain_db
    ("L01", "NARRATOR", "Aaj Sourabh ki Mummy ka birthday hai... aur Sourabh ko yaad hi nahi.", 0.00, 5.33, 13.90, "narrator", 0.0),
    ("L02", "MUMMY", "Beta! Dekho na... kaisi lag rahi hoon?", 6.83, 9.63, 19.75, "hall", 0.0),
    ("L03", "BETA", "Haan haan... theek lag rahi ho.", 10.23, 11.99, at("S1-04", -0.50), "hall-far", -1.5),
    ("L04a", "MUMMY", "Beta,", 14.59, 15.25, at("S1-06", 1.10), "hall", 0.0),
    ("L04b", "MUMMY", "mujhe mandir tak le... (muffled, from inside his earbud)", 15.25, 16.67, at("S1-06", 1.76), "earbud", -8.0),
    ("L05", "MUMMY", "Lo beta, mandir ka prasad. Tumhari pasand ki kaju katli bhi laayi hoon.", 33.41, 38.71, at("S3-02", 0.20), "hall", 0.0),
    ("L06", "BETA", "Mummy, baad mein! Rakh do wahin.", 39.01, 40.88, at("S3-03", 0.20), "hall", 0.0),
    ("L07a", "MUMMY", "Beta! Aaj kheer banaun ya gajar ka", 54.28, 57.26, at("S5-02", -0.20), "kitchen", 0.0),
    ("L07b", "MUMMY", "halwa? Aaj toh... (far, through his door)", 57.26, 59.33, at("S5-03"), "far-door", -7.0),
    ("L08a", "BETA", "Kya hai yaar Mummy!", 59.38, 60.53, at("S5-04", -0.15), "his-room", 1.4),
    ("L08b", "BETA", "Subah se dimaag kha rahi ho! Jo banana hai bana lo, abhi game chal raha hai! (through the doorway, her side)", 60.53, 64.46, at("S5-05"), "doorway-hook", 1.4),
    ("L09", "MUMMY", "Khaana rakh diya hai, beta... jab time mile, kha lena.", 70.46, 74.34, at("S5-16", 0.36), "his-room-door", -1.5),
    ("L10a", "NEHA", "Bhaiya! Mummy ko birthday wish kiya na? (phone speaker)", 90.14, 92.56, at("S7-03", 0.41), "phone", -0.5),
    ("L10b", "NEHA", "Kya gift diya? (phone speaker)", 92.56, 93.45, at("S7-04"), "phone", -0.5),
    ("L11", "MUMMY", "kaisi lag rahi hoon? (echo)", 94.35, 96.09, at("S7-06", -0.02), "echo", 0.0),
    ("L12", "MUMMY", "kaju katli bhi laayi hoon (echo)", 96.44, 98.54, at("S7-07", 0.18), "echo", 0.0),
    ("L13", "BETA", "dimaag kha rahi ho! (echo, louder)", 98.88, 100.70, at("S7-08", -0.11), "echo", 0.0),
    ("L14", "NARRATOR", "Gyarah baj chuke hain... dukaanein bhi band ho gayi hain. Aur Mummy ka birthday khatam hone mein bas ek ghanta bacha hai.", 106.20, 114.06, at("S8-03", -6.15), "narrator", 0.0),
]
# his laugh on the phone call (v2, Sourabh 2026-11-14): ONE ElevenLabs take, Beta (Chinku), 67 characters,
# src/voice/laugh-take1.mp3; three variants cut from it at its silences. Not a script line: background only, never ducks
# the music, never on her words.
LAUGH = os.path.join(AUDIO, "src/voice/laugh-take1.mp3")
LINES += [
    ("LA1", "BETA", "(laughs on his call, near, back to us)", 2.58, 3.64, at("S3-01", 0.95), "laugh-near", -6.0, LAUGH),
    ("LA2", "BETA", "(laughs on his call, muffled, far)", 0.12, 1.36, at("S3-05", 1.5), "laugh-far", -10.0, LAUGH),
    ("LA3", "BETA", "(laughs on his call, far)", 4.72, 5.36, at("S4-03", 0.7), "laugh-far", -6.5, LAUGH),
]
# where the music turns: "Rakh" of "Rakh do wahin" (1.35 s into L06)
RAKH = round(LINES[6][5] + 1.35, 3)

# ---------------------------------------------------------------- room beds
# (place, file, src_start, film_start, film_end, level_dB K-RMS, chain, fade_in, fade_out, note)
# Beds ebb by a slow seeded wobble (+-2 dB over 6 to 11 s) in build.py; none is looped. A file that must cover more
# than its length plays forward, then on in reverse from where it ended (stationary air: no audible loop point).
F = lambda n: os.path.join(FS, n)
D = lambda n: os.path.join(DT, n)
S = lambda n: os.path.join(AUDIO, "src/synth", n)
O = lambda n: os.path.join(OLD, "media/sfx", n)
S1, S2, S3, S4, S5, S6, S7, S8 = (CUT_T[k] for k in ("S1-01", "S2-01", "S3-01", "S4-01", "S5-01", "S6-01", "S7-01", "S8-01"))
BEDS = [
    # morning hall S1 + S2 (out at the temple cut), then late morning S3 + S4
    ("hall-am", F("455671_612689.mp3"), 0.0, S1, at("S2-06"), -50, "lowpass=f=5000,highpass=f=70", 0.4, 0.06, "ceiling fan, far side of the hall: air, not hum"),
    ("hall-am", D("690626_15050538.mp3"), 3.0, S1, at("S2-06"), -46, "highpass=f=900,lowpass=f=7000", 0.8, 0.06, "morning birds through the north window (Do Thaliyan's vetted recording)"),
    ("hall-am", F("464764_9159316.mp3"), 0.0, S1, S1 + 17.0, -52, "lowpass=f=3500,highpass=f=120", 0.8, 3.0, "far crows and a distant road: the city outside (the file's 17 s, fading out)"),
    ("temple", F("464764_9159316.mp3"), 9.0, at("S2-09"), at("S2-10", 0.4), -38, "lowpass=f=6000", 0.06, 0.4, "outside at the temple: open air, crows (the steps and the bell)"),
    # v4 S2 exteriors (S2-STRUGGLE.md): the lane and the road are a Bengaluru recording (JP Nagar traffic, CC0)
    ("lane", F("439218_8998638.mp3"), 0.0, at("S2-06"), at("S2-09"), -40, "lowpass=f=6000,highpass=f=80", 0.06, 0.06, "the lane outside the gate and the roadside: Bengaluru street air, far toots"),
    ("lane", F("585570_12833693.mp3"), 30.0, at("S2-08"), at("S2-09"), -38, "lowpass=f=2500,highpass=f=120", 0.3, 0.06, "the road: traffic far, in the heat"),
    ("front-door", F("439218_8998638.mp3"), 20.0, at("S2-10"), at("S3-01", 0.25), -42, "lowpass=f=4000,highpass=f=100", 0.06, 0.25, "the street behind her at her own front door (the door opens into the hall on S3-01)"),
    ("hall-day", F("455671_612689.mp3"), 21.0, at("S3-01"), at("S5-01"), -49, "lowpass=f=5000,highpass=f=70", 0.06, 0.06, "the same fan, late morning to evening"),
    ("hall-day", D("690626_15050538.mp3"), 36.0, at("S3-01"), at("S4-05"), -53, "highpass=f=900,lowpass=f=6000", 0.06, 4.0, "late morning: sparse birds, lower, thinning out into the afternoon"),
    ("hall-day", F("464764_9159316.mp3"), 3.0, at("S3-01"), at("S3-01", 14.0), -51, "lowpass=f=3000,highpass=f=120", 0.06, 3.0, "distant road, fading out"),
    # kitchen evening (hook look) and his room at dusk
    ("kitchen", F("635619_612689.mp3"), 70.0, at("S5-01"), at("S5-03"), -45, "highpass=f=300", 0.06, 0.04, "milk simmering in the steel pot (AST: Water)"),
    ("kitchen", F("730089_6637516.mp3"), 8.0, at("S5-05"), at("S5-11"), -46, "highpass=f=200", 0.04, 0.04, "simmer (AST: Boiling)"),
    ("kitchen", F("635619_612689.mp3"), 78.0, at("S5-12"), at("S5-14"), -45, "highpass=f=300", 0.04, 0.04, "simmer as she cooks alone"),
    ("kitchen", F("439218_8998638.mp3"), 150.0, at("S5-01"), at("S5-03"), -54, "lowpass=f=1500,highpass=f=120", 0.06, 0.04, "night (about 8 pm, DETAILS.md): far Bengaluru traffic through the dark sink window, no birds"),
    ("kitchen", F("439218_8998638.mp3"), 200.0, at("S5-12"), at("S5-14"), -54, "lowpass=f=1500,highpass=f=120", 0.04, 0.04, "night: far traffic through the dark window, no birds"),
    ("his-room", S("game-pc-music.wav"), 0.0, at("S5-03"), at("S5-05"), -33, "", 0.03, 0.04, "the battle game, close: his speakers and headphones half on"),
    ("his-room", S("game-pc-music.wav"), 20.0, at("S5-11", 0.55), at("S5-12"), -30, "lowpass=f=6000", 0.05, 0.04, "the game comes back with the beep (half a second of nothing before it)"),
    # her room at night, his room at night, the hall at night
    ("her-room", F("651321_12262517.mp3"), 0.0, at("S6-01"), at("S7-01"), -49, "lowpass=f=4000,highpass=f=70", 0.04, 0.02, "her ceiling fan (another fan, another room)"),
    ("her-room", D("400353_3722909.mp3"), 2.0, at("S6-01"), at("S7-01"), -56, "lowpass=f=3000,highpass=f=300", 0.6, 0.02, "night outside through the closed window: far crickets (Do Thaliyan's vetted recording)"),
    ("his-night", S("game-pc-music.wav"), 45.0, at("S7-01"), at("S7-03", 0.5), -23, "", 0.0, 0.35, "the game: the loudest sound in the film (hard cut in)"),
    ("his-night", S("game-pc-music.wav"), 45.0 + (at("S7-03", 0.15) - at("S7-01")), at("S7-03", 0.15), at("S7-05", 0.9), -31, "", 0.35, 0.25, "the game keeps going under the voice note (lower so her words read)"),
    ("his-night", S("game-pc-music.wav"), 55.0, at("S7-05", 0.6), at("S7-06", 0.2), -40, "highpass=f=500,lowpass=f=2500", 0.3, 0.6, "the game from the headphones at his neck: small, muffled"),
    ("his-night", D("400353_3722909.mp3"), 40.0, at("S7-05", 0.6), at("S8-01"), -58, "lowpass=f=2500,highpass=f=300", 1.5, 0.06, "night outside his window, very low crickets"),
    ("hall-night", F("455671_612689.mp3"), 25.0, at("S8-01"), TOTAL, -51, "lowpass=f=4500,highpass=f=70", 0.06, 2.0, "the hall fan at night (the same fan as the morning)"),
    ("hall-night", D("400353_3722909.mp3"), 60.0, at("S8-01"), TOTAL, -55, "lowpass=f=3500,highpass=f=300", 0.06, 2.0, "night outside the hall window: crickets, far"),
]

# ---------------------------------------------------------------- foley and specifics
# (time, file, src_start, src_dur, level, chain, note)  level: peak dBFS before the master (voices peak about -3 to -6)
# Rules kept: nothing on a word unless the action is seen; nothing new on a face hold; small and real, under the lines.
K_IMP = os.path.join(OLD, "media/sfx/make/kenney/kenney_impact-sounds/Audio/")
K_RPG = os.path.join(OLD, "media/sfx/make/kenney/kenney_rpg-audio/Audio/")
K_UI = os.path.join(OLD, "media/sfx/make/kenney/kenney_interface-sounds/Audio/")
P = lambda n: os.path.join(AUDIO, "parts", n)
FOLEY = [
    # S1: his phone game in his earbuds (faint), her bangles behind the door, the latch, silk and bangles on the twirl
    (at("S1-02", 1.20), D("175435_3263046.mp3"), 2.5, 1.2, -33, "lowpass=f=2500", "her bangles behind her door, heard before seen"),
    (at("S1-02", 1.70), F("757195_10938187.mp3"), 0.0, 0.45, -30, "lowpass=f=4000", "her door latch, the door opens"),
    (at("S1-03", 1.25), O("saree-swish.mp3"), 0.0, 0.44, -34, "", "silk on the twirl (under her line, seen)"),
    (at("S1-03", 1.45), F("646777_11830391.mp3"), 0.0, 0.84, -35, "", "bangles on the twirl"),
    (at("S1-06", 0.30), os.path.join(K_RPG, "cloth1.ogg"), 0.0, None, -36, "lowpass=f=5000", "purse lifted off the chair"),
    (at("S1-06", 0.45), F("646777_11830391.mp3"), 0.1, 0.5, -38, "", "a bangle on the purse strap"),
    (at("S1-07"), S("game-phone-music.wav"), 10.0, 1.80, -26, "", "S1-07 inside his ear: the game fills the mix"),
    (at("S1-07", 0.35), S("game-hit.wav"), 0.0, None, -30, "", "game hit, in his ear"),
    (at("S1-07", 1.10), S("game-hit.wav"), 0.0, None, -32, "", "game hit, in his ear"),
    (at("S1-08", 1.40), F("218311_1480854.mp3"), 12.0, 0.9, -44, "highpass=f=150", "a small breath: she decides not to ask (EXPRESSION-ARC S1-08)"),
    # S2: silk at the door, his game tiny and far, the soft door close, the temple bell (one ring, carries into S3)
    (at("S2-01", 1.90), os.path.join(K_RPG, "cloth2.ogg"), 0.0, None, -40, "lowpass=f=4000", "silk as she settles at the door (far)"),
    (at("S2-04", 0.50), D("352439_2247456.mp3"), 1.6, 0.55, -31, "lowpass=f=3000", "the front door closes softly"),
    # v4: the way to the temple and back (S2-STRUGGLE.md)
    (at("S2-06", 0.30), D("457977_25142.mp3"), 16.4, 3.3, -40, "lowpass=f=2500,highpass=f=300,aecho=0.8:0.5:90:0.25", "a far pressure cooker whistle from a neighbour's kitchen, the lane"),
    (at("S2-06", 1.70), F("563346_12606404.mp3"), 0.45, 0.5, -42, "lowpass=f=2200,highpass=f=300,aecho=0.8:0.6:140:0.3", "a far horn down the lane"),
    (at("S2-07", 0.30), F("563346_12606404.mp3"), 0.45, 0.5, -24, "highpass=f=250", "the auto's short horn as it comes"),
    (at("S2-07", -0.40), F("723808_15504679.mp3"), 0.5, 2.9, -13, "SWEEP", "the auto passing close, left to right, it does not stop"),
    (at("S2-08", 1.30), F("646777_11830391.mp3"), 0.0, 0.84, -40, "", "her bangles once, wiping her forehead"),
    (at("S2-09", 0.40), F("876449_14047045.mp3"), 10.10, 1.6, -36, "lowpass=f=2500,highpass=f=200", "temple bells far, up the steps"),
    (at("S2-09", 1.80), F("218311_1480854.mp3"), 0.40, 0.9, -42, "highpass=f=150", "a breath as she climbs"),
    (at("S2-05", 1.10), F("876449_14047045.mp3"), 12.78, 4.6, -16, "", "ONE temple bell ring, its tail carries over the cut into S2-10"),
    (at("S2-10", 0.45), F("218311_1480854.mp3"), 15.60, 1.3, -38, "highpass=f=150", "her tired breath out at the door"),
    (at("S2-10", 1.40), os.path.join(K_RPG, "cloth2.ogg"), 0.0, None, -40, "", "she wipes her forehead with the pallu"),
    (at("S2-10", 2.05), F("646777_11830391.mp3"), 0.1, 0.5, -40, "", "bangles as she tucks the strand and straightens the gajra"),
    # S3: the front door, the box set down (dry), nothing on her face
    (at("S3-01", 0.10), F("757195_10938187.mp3"), 0.0, 0.45, -30, "lowpass=f=5000", "front door latch as she comes in"),
    (at("S3-01", 0.80), os.path.join(K_RPG, "cloth2.ogg"), 0.0, None, -38, "", "her step in, sari and the shop bag"),
    (at("S3-04", 0.75), F("491094_1436516.mp3"), 6.42, 0.6, -24, "", "the mithai box set on the dining table: dry, no music hit"),
    # the hall clock where the plan names it (S3-05 "fan, clock", S4-02 "fan, clock"): single ticks, one per second
    *[(at("S3-05", 0.9 + k), O("clock-tick.mp3"), 0.40 if k % 2 else 0.90, 0.30, -48, "lowpass=f=3500", "the hall clock") for k in range(3)],
    *[(at("S4-02", 0.3 + k), O("clock-tick.mp3"), 0.40 if k % 2 else 0.90, 0.30, -48, "lowpass=f=3500", "the hall clock") for k in range(3)],
    # S4: screen off
    (at("S4-03", 2.20), os.path.join(K_UI, "click_003.ogg"), 0.0, None, -36, "lowpass=f=5000", "phone side button: screen off"),
    # S5: steel ladle, the game, his mouse, the swell and clang (the hook's), beep, steel cover, plate, her sari leaving
    (at("S5-01", 0.20), F("741357_16104671.mp3"), 0.12, 0.9, -32, "lowpass=f=6000", "steel ladle on the pot rim"),
    (at("S5-03", 0.50), S("game-shot-1.wav"), 0.0, None, -28, "", "gunfire, close (his room), in her pause after 'halwa?'"),
    (at("S5-03", 0.72), S("game-shot-3.wav"), 0.0, None, -30, "", "gunfire, in her pause"),
    (at("S5-03", 1.98), S("game-shot-2.wav"), 0.0, None, -29, "", "gunfire as her voice ends"),
    (at("S5-03", 0.45), F("334998_5863857.mp3"), 6.5, 1.6, -34, "", "mouse and keys"),
    (at("S5-04", 0.35), S("game-shot-4.wav"), 0.0, None, -30, "lowpass=f=4000", "gunfire under his shout, lower"),
    (at("S5-07"), P("swell.wav"), 0.0, None, None, "", "the hook's slow-motion swell (exact part, hook gain)"),
    (at("S5-09"), P("clang.wav"), 0.0, None, None, "", "the hook's clang, bounces and ring (exact part, hook gain)"),
    (at("S5-10", 1.20), F("218311_1480854.mp3"), 2.0, 0.9, -46, "highpass=f=150", "one small breath, still at the stove (EXPRESSION-ARC S5-10)"),
    (at("S5-11", 0.60), S("game-beep.wav"), 0.0, None, -30, "", "one game beep pulls him back"),
    (at("S5-11", 1.00), F("555796_3472835.mp3"), 0.0, 0.5, -36, "", "his hand moves on: mouse click"),
    (at("S5-12", 0.40), F("741357_16104671.mp3"), 0.12, 0.9, -36, "lowpass=f=5000", "steel, she cooks alone"),
    (at("S5-12", 2.30), os.path.join(K_IMP, "impactMetal_light_002.ogg"), 0.0, None, -38, "", "a spoon touch on steel"),
    (at("S5-13", 0.60), F("507452_4129624.mp3"), 0.0, 0.7, -30, "lowpass=f=7000", "the domed steel cover comes down on the plate"),
    (at("S5-14", 1.00), D("257939_4206108.mp3"), 1.04, 0.35, -30, "", "the covered plate set on his desk"),
    (at("S5-14", 1.05), D("507103_7554526.mp3"), 0.0, None, -40, "", "steel on the desk, tiny ring"),
    (at("S5-16", 0.05), os.path.join(K_RPG, "cloth1.ogg"), 0.0, None, -42, "lowpass=f=3000", "her sari as she stops in his doorway (S5-15 dropped; no bangles at night: DETAILS.md)"),
    # S6: switch, a far dog, a far scooter; nothing on the tear
    (at("S6-01", 1.20), F("440499_4629347.mp3"), 0.0, 0.36, -30, "", "her light switch: off"),
    (at("S6-02", 0.60), D("772715_16303686.mp3"), 4.55, 2.1, -42, "lowpass=f=2200,highpass=f=300,aecho=0.8:0.6:120:0.3", "a far dog, two barks"),
    (at("S6-02", 1.00), F("3185_2211.mp3"), 1.0, 7.0, -44, "lowpass=f=1500,highpass=f=120", "a far scooter passes (fades under S6-03)"),
    # S7: the loud game, buzz, tap, headphones off, the far elimination, the clang alone, the cover lifted
    (at("S7-01", 0.05), S("game-shot-1.wav"), 0.0, None, -18, "", "gunfire at the hard cut"),
    (at("S7-01", 0.30), S("game-shot-3.wav"), 0.0, None, -19, "", "gunfire"),
    (at("S7-01", 0.55), S("game-shot-2.wav"), 0.0, None, -18, "", "gunfire"),
    (at("S7-01", 1.10), S("game-shot-4.wav"), 0.0, None, -19, "", "gunfire"),
    (at("S7-01", 1.35), S("game-hit.wav"), 0.0, None, -20, "", "hit marker: he is winning"),
    (at("S7-02", 0.30), S("game-shot-6.wav"), 0.0, None, -23, "", "gunfire"),
    (at("S7-02", 0.60), F("334998_5863857.mp3"), 2.0, 1.0, -30, "", "mouse clicks"),
    (at("S7-02", 0.96), F("369839_1480854.mp3"), 0.22, 1.25, -30, "", "the phone buzzes on the desk"),
    (at("S7-03", 0.20), F("469297_5875299.mp3"), 0.25, 0.25, -30, "", "his finger taps the voice note"),
    (at("S7-05", 0.80), F("415784_6702737.mp3"), 0.15, 0.6, -30, "", "headphones slide off"),
    (at("S7-05", 0.85), os.path.join(K_RPG, "cloth1.ogg"), 0.0, None, -36, "", "cloth at his neck"),
    (at("S7-05", 1.55), S("game-shot-2.wav"), 0.0, None, -40, "highpass=f=500,lowpass=f=2000", "hit, muffled at his neck"),
    (at("S7-05", 1.95), S("game-elim.wav"), 0.0, None, -42, "highpass=f=500,lowpass=f=2000", "'eliminated', unnoticed"),
    (at("S7-09", 0.20), P("clang.wav"), 0.0, None, -2.0, "", "the clang alone with its ring (the hook's part, 2 dB down: memory)"),
    (at("S7-11", 0.80), D("634156_522747.mp3"), 0.1, 0.5, -34, "", "the steel cover lifted off the plate"),
    (at("S7-11", 0.84), D("507103_7554526.mp3"), 0.0, None, -38, "", "a soft steel clink as it lifts"),
    # S8: the hall clock, one tick per second on the clock shot, faint on the night wide
    *[(at("S8-01", 0.25 + k), O("clock-tick.mp3"), 0.40 if k % 2 else 0.90, 0.30, -34, "", "clock tick (S8-01)") for k in range(4)],
    *[(at("S8-02", 0.25 + k), O("clock-tick.mp3"), 0.40 if k % 2 else 0.90, 0.30, -46, "lowpass=f=3500", "clock, far") for k in range(3)],
    *[(at("S8-04", 0.25 + k), O("clock-tick.mp3"), 0.40 if k % 2 else 0.90, 0.30, -44, "lowpass=f=3500", "the clock in the night wide") for k in range(4)],
]

# ---------------------------------------------------------------- music: one continuous bed
XF = 2.8  # every change: equal-power (qsin) crossfade
MUSIC = [
    # id, file (build/music), src offset, film_in, film_out, fade_in, fade_out
    # v3 (Sourabh 2026-11-14): the music is not continuous. Where an action carries its own strong sound the music fades
    # out smoothly (XF s equal-power, never a hard stop) and the room carries it; never music and his game together.
    # A cue that pauses resumes from where it faded, so nothing is skipped or repeated.
    ("light", "light.wav", 0.0, S1, at("S1-07"), 0.3, XF, "Mummy's theme: Touching Moments Two - Higher from 0.8 s (as posted), under the narrator; fades out under 'Beta,' so it is gone before the game in his ear (S1-07)"),
    ("light-2", "light.wav", at("S1-08") - S1, at("S1-08"), at("S2-07", 0.4), XF, XF, "the theme returns on her held decision (S1-08) and carries the door beat; thins out across S2-06 as she steps into the lane, gone before the auto"),
    ("light-3", "light.wav", at("S2-07", 0.4) - S1, at("S2-10", 2.6), RAKH + XF, XF, XF, "back softly on her smile at her own front door (S2-10), resumed where it faded; carries the sweets; crossfades into the sad bed on 'Rakh'"),
    ("sad-a", "sad-a.wav", 0.0, RAKH, at("S6-04") + XF / 2, XF, XF, "the sad bed: Sad Trio from 35.6 s (as posted), from 'Rakh do wahin' through S3-05, S4, the kitchen in S5 (ducked deep, gated out only where his game is heard), S5-16 and S6 to S6-04"),
    ("leit", "leit.wav", 0.0, at("S6-04") - XF / 2, at("S7-01"), XF, XF, "her theme returns inside the bed (Touching Moments Two slowed to 0.75); fades out over the end of S6-07's hold, gone before the S7-01 game"),
    ("sad-b", "sad-b.wav", 0.0, at("S7-05", 0.8), at("S8-01") + XF / 2, XF, XF, "the bed comes back as the headphones come off and the game goes muffled: Sad Trio continued from 121 s"),
    ("leit8", "leit8.wav", 0.0, at("S8-01") - XF / 2, TOTAL, XF, 3.0, "the opening of her theme (Touching Moments Two, slowed) under the S8 narrator, tailing out"),
]
# Gates (v5): (fade-out start, silent from, silent until, fully back) in film seconds. The cue keeps time underneath.
_l08b = [l for l in LINES if l[0] == "L08b"][0]
_scold_end = round(_l08b[5] + (_l08b[4] - _l08b[3]), 3)        # end of "...abhi game chal raha hai!" (L08b)
GATES = [
    (at("S5-02"), at("S5-03"), at("S5-05"), at("S5-05") + XF,
     "out across her call so it is gone when his game is heard (S5-03, S5-04); back, deep, under the rest of the scold on her face"),
    (_scold_end, _scold_end + 0.15, _scold_end + 1.15, _scold_end + 4.15,
     "the true 1 s hole after 'abhi game chal raha hai!' (0.15 s down, as the posted reel's hole; the one quick drop in the film, asked for by the QA fix), back in over 3 s from the end of the hand on the spoon through the fall"),
    (at("S5-11", 0.6) - XF, at("S5-11", 0.6), at("S5-12"), at("S5-12") + XF,
     "recedes over the end of her still face so it is gone when the game beeps (S5-11); back as she cooks alone"),
]
# Ducking: dB relative to each cue's levelled loudness (-22.5 LUFS; voices sit at -18 LUFS).
GAP_DB, SPEECH_DB, SPEECH_SAD_DB = -3.5, -14.5, -12.0   # v4: light theme 1 dB lower under speech, as the posted mix sat
# section offsets (start, end, dB, ramp s): shaping named in the plan; "deep" never means stopped
SECTIONS = [
    (at("S1-05"), at("S1-06"), -1.5, 0.8, "S1-05: the theme thins a little under her held smile (v4: the posted reel kept it fuller)"),
    (at("S1-07"), at("S1-08"), -9.0, 0.08, "S1-07: inside his ear the game fills the mix"),
    (at("S2-01"), at("S2-06"), +1.5, 0.8, "S2 silent door beat: the theme carries it"),
    (at("S2-10"), at("S3-01", 1.5), -3.0, 1.5, "S2-10: the theme comes back softly on her smile"),
    (at("S2-02"), at("S2-04"), -3.0, 0.8, "S2-02: the theme drops to a few notes"),
    (at("S3-04"), at("S4-01"), -5.0, 1.5, "S3-04/05: the sad bed low (the plan; the posted reel sat lower here)"),
    (at("S4-01"), at("S5-01"), +0.5, 0.6, "S4 silent: the bed carries it (v4: at the posted reel's level, about 6 dB under speech)"),
    (at("S4-04"), at("S4-05", 6.0), +1.5, 1.0, "the bed rises a little after the screen-off click"),
    (at("S5-01"), at("S5-06"), -9.0, 1.0, "v5: the kitchen: the bed ducked deep under the call and the shout"),
    (at("S5-06"), at("S5-09"), -4.0, 0.6, "back under the hand on the spoon and the fall, the hook's swell inside it"),
    (at("S5-09"), at("S5-10"), -7.0, 0.3, "under the clang and its ring"),
    (at("S5-10"), at("S5-11"), 0.0, 1.0, "rising under her still face (back to the bed's own gap level after the deep clang duck)"),
    (at("S5-12"), at("S5-14"), -1.0, 1.0, "rising as she cooks alone and covers his plate (from silence after the beep, to just under gap level as the posted reel sat)"),
    (at("S6-01"), at("S7-01"), +0.5, 0.8, "S6 silent: the bed carries it (about 6 dB under speech)"),
    (at("S6-07"), at("S7-01"), -8.0, 1.5, "S6-07: the long hold, the bed at its deepest"),
    (at("S7-01"), at("S7-05", 1.6), -14.0, (0.05, 2.0), "S7-01 to the headphones: the game in front, the bed deep under it; it comes up over 2 s as they come off"),
    (at("S7-06"), at("S7-09"), -2.0, 0.5, "the echoes"),
    (at("S7-09"), at("S7-10"), -12.0, 0.25, "the clang alone"),
    (at("S7-11"), at("S7-13"), +0.5, 1.0, "silence above the bed: the bed is the only sound"),
    (at("S7-13"), at("S8-01"), +2.5, 1.5, "the sad bed rises a little"),
]
