# Scene 2 foley v10 (written by the Scene 2 motion builder; foley.py, the audio agent's, is untouched). The same clips
# and levels as foley.py, with the QA-v9 sync fixes: every sound on its picture (S2 v10), none without a cause.
#   turn cloth 7.51 (body on the head-lift swap 7.79) | door-full hinge 13.87, trimmed to end with the leaf (14.12 to
#   ~14.37) | door bangle 13.92 (its body on the swing start, her hidden hand pushing) | her first step in 14.95 (on
#   the soft cut away, not on her standing still) | bed creak trimmed to end by ~17.35 (the silence stays clear) |
#   lean cloth 3 dB down. The half-door creak (5.00 to 5.29) now matches the hard swap at 5.00: unchanged.
# Scene 2 foley, run inside mix_s2.py (uses its load, filt, fade, place, room, SPEECH_RMS, active_rms, B, SRC, SR, fx).
# Every clip: a short piece of a CC0 recording (CREDITS.md), its active part levelled to speech RMS, so the gain in
# each place() call reads as dB under speech. Pan: + = picture right (the door), - = picture left (the window).


def clip(name, a, b, lp=None, hp=60, fi=0.004, fo=0.08):
    x = load(SRC / name, start=a, dur=b - a, mono=True)
    x = filt(x, "highpass", hp)
    if lp:
        x = filt(x, "lowpass", lp)
    x = fade(x, fi, fo)
    return x * (SPEECH_RMS / active_rms(x))


def behind_door(x):
    """Heard through the shut door: highs gone, a little room of the corridor, a few dB down (in the gain)."""
    return filt(x, "lowpass", 1100, 4)


STEP_OUT = "fs-197404_1480854.mp3"   # barefoot on tile, slow (pro foley)
STEP_IN = "fs-575517_9771749.mp3"    # bare feet on tile, soft
BANGLES = "fs-175435_3263046.mp3"    # glass bangles
CHURI = "fs-646777_11830391.mp3"     # one bangle shake
LATCH = "fs-144824_2580450.mp3"      # a door latch
HINGE = "fs-125310_296888.mp3"       # a slow wooden door creak
BED = "fs-783802_12896641.mp3"       # a wooden bed frame creaking, with cloth
CLOTH = "fs-481075_6652872.mp3"      # cotton clothes rustling

# her approach outside the shut door: four slow bare steps, the bangles moving with her arm, stop at the door
for k, (at, src_t) in enumerate(zip(B["her_steps_outside"], [0.52, 5.37, 9.80, 13.25])):
    st = behind_door(clip(STEP_OUT, src_t, src_t + 0.34, fo=0.12))
    st = st * (SPEECH_RMS / active_rms(st))  # level AFTER the door filter, so the gain is what is heard
    place(fx, room(st, -16, 0.55), at, [-24, -22, -21, -20][k])
for at, src_t in [(B["her_steps_outside"][0] + 0.10, 2.02), (B["her_steps_outside"][2] + 0.08, 10.12)]:
    bg = filt(clip(BANGLES, src_t, src_t + 0.45, fo=0.2), "lowpass", 2400)
    bg = bg * (SPEECH_RMS / active_rms(bg))
    place(fx, room(bg, -16, 0.55), at, -28)

# the latch: one small click, the door at picture right, close to his ear but through the wood
lt = clip(LATCH, 1.30, 1.62, lp=5000, fo=0.06)
place(fx, room(lt, -18, 0.45), B["latch"], -18)
# the door to half: a short, slow, soft creak of the hinge
hg = clip(HINGE, 28.50, 29.30, lp=4500, hp=150, fi=0.08, fo=0.25)
place(fx, room(hg, -16, 0.45), B["door_half_hinge"][0], -20)

# his turn: soft cloth (the damp shirt), close
place(fx, room(clip(CLOTH, 0.20, 0.95, lp=6000, fi=0.05, fo=0.2), -22, -0.05), 7.51, -21)   # v10: body on 7.79

# the door fully open: the hinge again (another stretch of the same creak), one bangle click as her hand pushes
hg2 = clip(HINGE, 29.30, 29.80, lp=4500, hp=150, fi=0.08, fo=0.12)   # v10: trimmed, ends with the leaf
place(fx, room(hg2, -16, 0.5), 13.87, -23)                          # v10: body 14.12 on the swing (14.125 to 14.33)
place(fx, room(clip(CHURI, 0.30, 0.64, lp=7000, fo=0.12), -18, 0.45), 13.92, -22)   # v10: body on the swing start

# her bare steps in, arriving (picture right toward the centre, a little louder each step)
STEPS_IN = [14.95] + B["her_steps_in"][1:]      # v10: the first step on the cut away, not on her standing still
for k, (at, src_t) in enumerate(zip(STEPS_IN, [2.06, 7.00, 7.59, 8.07])):
    st = clip(STEP_IN, src_t, src_t + 0.30, lp=3800, fo=0.1)
    place(fx, room(st, -18, [0.5, 0.4, 0.3, 0.2][k]), at, [-21, -20, -19, -19][k])
place(fx, room(clip(BANGLES, 20.80, 21.25, lp=5000, fo=0.2), -18, 0.3), B["her_steps_in"][1] + 0.06, -28)

# she sits: the wooden bed creaks under her, her sari settles (cloth)
bed = clip(BED, 17.85, 18.45, lp=5000, fi=0.03, fo=0.2)   # v10: ends by ~17.35, the silence stays clear
place(fx, room(bed, -18, 0.15), B["she_sits"] - 0.15, -19)
place(fx, room(clip(CLOTH, 2.05, 2.85, lp=5500, fi=0.05, fo=0.25), -22, 0.15), B["she_sits"], -24)

# (the two-second silence: nothing)
# her hand lifts: one bangle
place(fx, room(clip(BANGLES, 8.62, 8.98, lp=6000, fo=0.15), -18, 0.15), B["hand_lifts"], -22)
# his fingers let go: silent on purpose

# S2-16: cloth as he folds into her, her arm round his back
place(fx, room(clip(CLOTH, 2.90, 4.10, lp=5000, fi=0.1, fo=0.35), -22, 0.05), B["head_to_shoulder"] - 0.15, -23)  # v10: -3 dB
