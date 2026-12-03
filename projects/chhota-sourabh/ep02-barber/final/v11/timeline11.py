#!/usr/bin/env python3
"""Ep 02 v11 (V11-BRIEF.md): every frame number of the reel (30 fps) and the reel timing dict. Base = v10.
Song: "Sar Jo Tera Chakraye" from frame 0, one contiguous stretch, source = reel t + SONG_AT_0. SONG_AT_0 = 59.15 opens the
reel on the "Sar" vocal; "aaja" (64.86) sings 3 frames after the pickup cut P = 168 (as v10); the SNEEZE lands on frame 397
= reel 13.233 = source 72.383, the bar line of the held last "ghabraaye" (the phrase's resolution)."""
FPS = 30
# ---- opening (one plate, v10 frame numbers; the side look now has needy brows, F-need) ----
SNIP1, FALL1_END = 13, 24
CROSS1, CROSS1_END = 25, 32
WIG0, WIG1 = 25, 44
SNIP2, FALL2_END = 33, 44
SNEEZE0, SNEEZE1 = 44, 54
TILT0, TILT1 = 54, 66
BACK = 66
BLINK, SLIDE = 74, 76
N_OPEN = 92
# ---- middle: insert 16, the wide CUT (its 18 frames go to the close), close 60 ----
N_INS, INS_DROP0, INS_LAND = 16, 2, 12
N_CLOSE = 60
# stare, squirm (effort face + body wriggle, twice), nose twitch x2, puppy-eye "please?" up at the barber, back to the brush
CLOSE_SEQ = [("S03", 6), ("BUL", 5), ("S03", 2), ("BUL", 5), ("S03", 3), ("C-twitch", 2), ("S03", 2), ("C-twitch", 2), ("S03", 3),
             ("C-up2", 16), ("S03", 14)]
SQUIRM = [(6, 11), (13, 18)]
# ---- A: pickup (as v10)
N_A, A_GRAB, A_HAPPY = 52, 1, 14
# ---- B: wide (stroke 1) / BARBER CLOSE (bliss, stroke 2 heard, puff) / boy close (stroke 3, the clump falls 15 f, flinch) / jaw drop
N_B, CONTACTS = 110, [30, 46, 62]
B_CUT1, B_CUT2, B_CUT3 = 36, 56, 84
B_SPECK0, B_SPECK_LAND, B_BLINK0, B_BLINK1 = 62, 77, 77, 81
B_BAR1 = 32                                       # half-closed pleased eyes in the wide, just after stroke 1
B_BLISS0, B_PUFF0 = 36, 49                        # barber close: eyes shut smug smile, then the proud puff (49..55)
B_S2 = 58                                         # boy close: confused smile until 58, then the frozen grin
# ---- tail: C (set-down) and D (wet-eyed look up) trimmed
N_C, C_KNOCK, C_BOUNCE = 12, 5, 10
N_D = 9
# ---- last shot: the lock lands sooner; the build; the SNEEZE (hair bursts off toward the barber's forearm)
N_LAST, L_SNIP, L_FALL0, L_LAND = 56, 3, 4, 18
L_UP0, L_CROSS, L_TW0, L_TW1, L_PRE1, L_PRE2, L_SNEEZE = 5, 18, 26, 29, 32, 38, 46
# ---- payoff: forearm insert (hair on it), barber close (smug -> stunned), wide (hand back to the brush, boy sniffs), loop
N_ARM, ARM_LAST = 15, 3                            # last strands thwip in on frames 0..2
N_BAR, BAR_STUN = 18, 5
N_WIDE2, W2_GRIP = 12, 3                           # DA1 reach 0..2, DA2 grip from 3; hard cut to frame 0
SONG_AT_0 = 59.15

SHOTS = [("open", N_OPEN, "one plate: hair builds in clumps, nose wiggle, near-sneeze, head-shake stopped by the palm, needy eyes to the brush"),
         ("02", N_INS, "brush insert (shop wall behind); one cut hair drops onto the counter"),
         ("03c", N_CLOSE, "close: stare at the brush, squirms twice (effort face), nose twitch, puppy-eye 'please?' up at the barber, back"),
         ("A", N_A, "pickup: grip, lift, big smile (hair on his face)"),
         ("B", N_B, "wide: stroke 1 on the barber's own forearm > CLOSE on the barber: eyes shut, smug smile, proud puff (stroke 2) > "
                    "close on the boy: smile freezes, stroke 3 sweeps a clump off the arm, it falls 0.5 s onto his face, flinch > jaw-drop close"),
         ("C", N_C, "brush set down"), ("D", N_D, "looks up at the barber (wet eyes)"),
         ("last", N_LAST, "barber cuts on; a lock falls onto his nose tip, cross-eyed, twitch, sneeze builds, AACHOO: the hair on his face "
                          "bursts off toward the barber's forearm"),
         ("arm", N_ARM, "insert: the barber's freshly dusted forearm, covered in the boy's hair again"),
         ("bar", N_BAR, "barber close: smug -> stunned/annoyed, eyes down at his arm"),
         ("wide2", N_WIDE2, "wide: his hand goes back for the brush (same spot); the boy, face nearly clean, a small relieved sniff; "
                            "hard cut to frame 0 (clean face: the loop)")]


def starts():
    st, f = {}, 0
    for k, n, _ in SHOTS:
        st[k] = f; f += n
    return st, f


def reel():
    st, total = starts()
    P = st["A"]
    tl = [dict(id=k, start_frame=st[k], end_frame=st[k] + n, start=round(st[k] / FPS, 3), end=round((st[k] + n) / FPS, 3), what=w)
          for k, n, w in SHOTS]
    sfx = []
    def cue(sound, frame, **kw):
        sfx.append(dict(sound=sound, frame=int(frame), t=round(frame / FPS, 3), **kw))
    cue("snip", SNIP1, n=1, close=True, note="at his ear: cheek, temple, lash and edge clumps fall")
    cue("snip", SNIP2, n=2, close=True, note="at his ear: the bridge, lip and edge clumps fall")
    cue("snip_soft", st["03c"] + 40, note="close, under the 'please?' look: the barber cuts on")
    cue("pickup", P + A_GRAB, note="hand grips the brush")
    for i, c in enumerate(CONTACTS):
        cue("stroke", st["B"] + c, n=i + 1, note="bristles along the barber's own forearm")
    cue("puff", st["B"] + B_PUFF0, note="the barber blows on his arm (barber close)")
    cue("whoosh_fall", st["B"] + B_SPECK0, end=st["B"] + B_SPECK_LAND, note="the swept clump falls onto the boy")
    cue("tick", st["B"] + B_SPECK_LAND, note="the clump lands on his face")
    cue("hit", st["B"] + B_CUT3, note="cut to the jaw-drop close")
    cue("setdown", st["C"] + C_KNOCK, note="brush knocks the counter")
    cue("setdown_bounce", st["C"] + C_BOUNCE)
    cue("snip_soft", st["last"] + L_SNIP, note="the barber cuts on: the fresh lock drops")
    cue("whoosh_fall", st["last"] + L_FALL0, end=st["last"] + L_LAND, note="tiny slow whoosh under the lock's fall")
    cue("tick", st["last"] + L_LAND, note="the lock lands on his nose tip (dry tick)")
    cue("inhale", st["last"] + L_PRE1, end=st["last"] + L_SNEEZE, note="the sneeze build: a child's inhale")
    cue("sneeze", st["last"] + L_SNEEZE, note="AACHOO (child)")
    cue("whoosh_burst", st["last"] + L_SNEEZE, note="the hair bursts off his face toward the barber")
    cue("huh", st["bar"] + BAR_STUN, note="the barber's small 'huh' breath on the drop (or silence)")
    cue("pickup", st["wide2"] + W2_GRIP, note="his hand grabs the brush again")
    cue("sniff", st["wide2"] + 1, note="the boy's small relieved sniff")
    sfx.sort(key=lambda c: c["frame"])
    return dict(fps=FPS, total_frames=total, total=round(total / FPS, 3), P=P, P_t=round(P / FPS, 3), song_src_at_0=SONG_AT_0,
                song_src_at_P=round(SONG_AT_0 + P / FPS, 3), music_in=0, music_in_t=0.0,
                music_in_note="song from frame 0 on 'Sar jo tera chakraaye'; 'aaja' 3 frames after P; the sneeze on bar 72.38 (held 'ghabraaye')",
                loop="last frame (the hand on the brush again) hard-cuts back to frame 0 (clean face, the scissors): the sneeze cleaned his face, the haircut starts again",
                shots=tl, sfx=sfx,
                picture_beats=dict(smile=P + A_HAPPY, strokes=[st["B"] + c for c in CONTACTS], barber_close=st["B"] + B_CUT1,
                                   clump_land=st["B"] + B_SPECK_LAND, topper_land=st["last"] + L_LAND, sneeze=st["last"] + L_SNEEZE,
                                   arm=st["arm"], barber_stun=st["bar"] + BAR_STUN, grip=st["wide2"] + W2_GRIP),
                sounds_note="scissors, brush, the sneeze and small foley only; no bed")


if __name__ == "__main__":
    st, total = starts()
    print(st, total, total / FPS, "sneeze", st["last"] + L_SNEEZE, (st["last"] + L_SNEEZE) / FPS + SONG_AT_0)
