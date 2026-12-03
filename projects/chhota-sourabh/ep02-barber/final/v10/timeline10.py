#!/usr/bin/env python3
"""Ep 02 v10 (V10-BRIEF.md): every frame number of the reel (30 fps) and the reel timing dict. Base = v9.
Song: "Sar Jo Tera Chakraye" from frame 0, one contiguous stretch, source = reel t + SONG_AT_0. SONG_AT_0 = 59.15 opens the
reel on the "Sar" vocal (59.18); "aaja" (64.86) then sings at reel 5.71 = 3 frames after the pickup cut P = 168."""
FPS = 30
# ---- opening (one plate, v9 frame numbers) ----
SNIP1, FALL1_END = 13, 24
CROSS1, CROSS1_END = 25, 32
WIG0, WIG1 = 25, 44
SNIP2, FALL2_END = 33, 44
SNEEZE0, SNEEZE1 = 44, 54
TILT0, TILT1 = 54, 66
BACK = 66
BLINK, SLIDE = 74, 76
N_OPEN = 92
# ---- middle: insert 24 -> 16 (one cut hair drops onto the counter), wide 30 -> 18 (brush only), close 27 -> 42
N_INS, INS_DROP0, INS_LAND = 16, 2, 12
N_WIDE = 18
N_CLOSE = 42
CLOSE_SEQ = [("S1-03r1", 8), ("C-twitch", 2), ("S1-03r1", 2), ("C-twitch", 2), ("S1-03r1", 2), ("C-up", 14), ("S1-03r1", 12)]
# ---- A: pickup (no flat-hand reach drawing: starts on the grip), big smile WITH the clump map
N_A, A_GRAB, A_HAPPY = 52, 1, 14
# ---- B: wide / close / wide / close
N_B, CONTACTS = 98, [30, 46, 62]
B_CUT1, B_CUT2, B_CUT3 = 38, 60, 72              # close on his face, back to the wide for stroke 3, the jaw-drop close
B_SPECK0, B_SPECK_LAND, B_BLINK0, B_BLINK1 = 46, 53, 53, 56
B_BAR1, B_PUFF0, B_PUFF1 = 32, 64, 72            # barber: half-closed pleased eyes from 32; puff on his arm 64..71
# ---- tail: E (look back at the brush) cut; C without the flat-hand release
N_C, C_KNOCK, C_BOUNCE = 17, 8, 13
N_D = 12
N_LAST, L_SNIP, L_FALL0, L_LAND = 57, 8, 9, 24
L_UP0, L_CROSS, L_TW0, L_TW1, L_PRE1, L_PRE2 = 10, 19, 38, 41, 44, 50
SONG_AT_0 = 59.15

SHOTS = [("open", N_OPEN, "one plate: hair builds in clumps, nose wiggle, near-sneeze, head-shake stopped by the palm, eyes to the brush"),
         ("02", N_INS, "brush insert (shop wall behind, as the wide); one cut hair drops onto the counter"),
         ("03W", N_WIDE, "wide: he looks at the brush"),
         ("03c", N_CLOSE, "close: stare, nose twitch, 'please?' look up at the barber, back to the brush"),
         ("A", N_A, "pickup: grip, lift, big smile (hair on his face)"),
         ("B", N_B, "strokes on the barber's own forearm; barber enjoys it (half-closed eyes, puff on stroke 3); close on the boy for "
                    "strokes 1-2 (a swept hair lands on his face, he flinches); jaw-drop close"),
         ("C", N_C, "brush set down"), ("D", N_D, "looks up at the barber"),
         ("last", N_LAST, "barber cuts on; a clump falls slowly, eyes follow, lands on his nose tip, cross-eyed, twitch, sneeze builds; "
                          "hard cut to frame 0 on the inhale")]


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
    cue("snip_soft", st["03W"] + 8, note="wide, the barber cuts on")
    cue("snip_soft", st["03c"] + 22, note="close, under the 'please?' look: the barber cuts on")
    cue("pickup", P + A_GRAB, note="hand grips the brush")
    for i, c in enumerate(CONTACTS):
        cue("stroke", st["B"] + c, n=i + 1, note="bristles along the barber's own forearm")
    cue("puff", st["B"] + B_PUFF0, note="the barber blows the last hairs off his arm")
    cue("hit", st["B"] + B_CUT3, note="cut to the jaw-drop close")
    cue("setdown", st["C"] + C_KNOCK, note="brush knocks the counter")
    cue("setdown_bounce", st["C"] + C_BOUNCE)
    cue("snip_soft", st["last"] + L_SNIP, note="the barber cuts on: the fresh clump drops")
    cue("whoosh_fall", st["last"] + L_FALL0, end=st["last"] + L_LAND, note="tiny slow whoosh under the clump's fall")
    cue("tick", st["last"] + L_LAND, note="the clump lands on his nose tip (dry tick)")
    cue("inhale", st["last"] + L_PRE1, end=total, note="nasal sneeze inhale, chopped by the hard cut to frame 0")
    sfx.sort(key=lambda c: c["frame"])
    return dict(fps=FPS, total_frames=total, total=round(total / FPS, 3), P=P, P_t=round(P / FPS, 3), song_src_at_0=SONG_AT_0,
                song_src_at_P=round(SONG_AT_0 + P / FPS, 3), music_in=0, music_in_t=0.0,
                music_in_note="song from frame 0, opening on the 'Sar jo tera chakraaye' phrase; 'aaja' 3 frames after the pickup cut P",
                loop="last frame (the sneeze inhale) hard-cuts back to the opening's frame 0", shots=tl, sfx=sfx,
                picture_beats=dict(smile=P + A_HAPPY, strokes=[st["B"] + c for c in CONTACTS], speck_land=st["B"] + B_SPECK_LAND,
                                   puff=st["B"] + B_PUFF0, topper_land=st["last"] + L_LAND, topper_cross=st["last"] + L_CROSS,
                                   twitch=st["last"] + L_TW0, sneeze_build=st["last"] + L_PRE1),
                sounds_note="scissors, brush and small foley only; no bed")
