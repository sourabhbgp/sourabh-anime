#!/usr/bin/env python3
"""Ep 02 v9 (V9-BRIEF.md): every frame number of the reel (30 fps) and the reel timing dict. Base = v7.
Song: "Sar Jo Tera Chakraye" from frame 0, one contiguous stretch, source = reel t + (SONG_AT_P - P/30). P = 173 puts
frame 0 at source 59.09, just before the "Sar" vocal (59.18): the reel opens ON the phrase "Sar jo tera chakraaye"."""
FPS = 30
# ---- opening (one plate) ----
SNIP1, FALL1_END = 13, 24          # snip 1: cheek, brow, lash and right-edge clumps land 23..25
CROSS1, CROSS1_END = 25, 32        # cross-eyed at the hair on his face
WIG0, WIG1 = 25, 44                # nose scrunch-and-wiggle (cause first: the hair is on him)
SNIP2, FALL2_END = 33, 44          # snip 2: the bridge (across the nose), lip and left-edge clumps land 43..45
SNEEZE0, SNEEZE1 = 44, 54          # near-sneeze (10 frames): eyes squeezed, nostrils flared, "aah"; head tips back a little
TILT0, TILT1 = 54, 66              # tries to shake his head: tilt drawing held 12 frames, the barber's palm presses it still
BACK = 66                          # head back in place (pressed), pout
BLINK, SLIDE = 74, 76              # blink 2 frames, eyes slide to the brush to the cut
N_OPEN = 92
# ---- later shots ----
N_INS, N_WIDE, N_CLOSE = 24, 30, 27
WIDE_SEQ = [("S1-03Wr1", 8), ("S1-03Wr2", 14), ("S1-03Wr1", 8)]   # brush > barber ("please?") > brush
N_A, A_GRAB, A_HAPPY = 48, 10, 22
N_B, CONTACTS = 80, [26, 42, 58]   # stroke 1: smile + confusion; 2: smile freezes, slips; 3: jaw drops + snap push-in
N_C, C_KNOCK, C_BOUNCE = 21, 9, 14
N_D, N_E = 12, 14
N_LAST, L_SNIP, L_FALL0, L_LAND, L_CROSS = 55, 8, 9, 18, 20   # topper: fresh clump falls 9 frames onto his nose, tick, eyes cross
SONG_AT_P = 64.86                  # "aaja" onset in sarjo.wav, on the pickup cut P

SHOTS = [("open", N_OPEN, "one plate: hair builds in clumps, nose wiggle, near-sneeze, head-shake stopped by the palm, eyes to the brush"),
         ("02", N_INS, "brush insert (cut hair on the bristles and counter)"),
         ("03W", N_WIDE, "wide: brush > barber > brush"),
         ("03c", N_CLOSE, "close stare"),
         ("A", N_A, "pickup, big smile"),
         ("B", N_B, "3 strokes on the barber's own forearm; his face changes per stroke; push-in on stroke 3"),
         ("C", N_C, "brush set down"), ("D", N_D, "looks up at the barber"), ("E", N_E, "looks back at the brush"),
         ("last", N_LAST, "barber cuts on; a fresh clump lands on his nose; cross-eyed deadpan; hard cut to frame 0")]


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
    cue("snip", SNIP1, n=1, close=True, note="at his ear: cheek, brow and edge clumps fall")
    cue("snip", SNIP2, n=2, close=True, note="at his ear: the bridge, lip and edge clumps fall")
    cue("snip_soft", st["03W"] + 12, note="wide, the barber cuts on")
    cue("snip_soft", st["03c"] + 12, note="close stare, scissors at the top")
    cue("pickup", P + A_GRAB, note="hand grips the brush")
    for i, c in enumerate(CONTACTS):
        cue("stroke", st["B"] + c, n=i + 1, note="bristles along the barber's own forearm")
    cue("hit", st["B"] + CONTACTS[2], note="stroke 3: the jaw drops, quick push-in")
    cue("setdown", st["C"] + C_KNOCK, note="brush knocks the counter")
    cue("setdown_bounce", st["C"] + C_BOUNCE)
    cue("snip_soft", st["last"] + L_SNIP, note="the barber cuts on: the fresh clump drops")
    cue("tick", st["last"] + L_LAND, note="the clump lands on his nose (dry tick)")
    sfx.sort(key=lambda c: c["frame"])
    return dict(fps=FPS, total_frames=total, total=round(total / FPS, 3), P=P, P_t=round(P / FPS, 3), song_src_at_P=SONG_AT_P,
                song_src_at_0=round(SONG_AT_P - P / FPS, 3), music_in=0, music_in_t=0.0,
                music_in_note="song from frame 0, opening on the 'Sar jo tera chakraaye' phrase; 'aaja' on the pickup cut P",
                loop="last frame hard-cuts back to the opening's frame 0 (clean face)", shots=tl, sfx=sfx,
                open=dict(snips=[SNIP1, SNIP2], lands=[FALL1_END, FALL2_END], cross=CROSS1, wiggle=[WIG0, WIG1], sneeze=[SNEEZE0, SNEEZE1],
                          tilt=[TILT0, TILT1], blink=BLINK, slide=SLIDE),
                picture_beats=dict(smile=P + A_HAPPY, strokes=[st["B"] + c for c in CONTACTS], topper_land=st["last"] + L_LAND,
                                   topper_cross=st["last"] + L_CROSS),
                sounds_note="scissors, brush and small foley only (hit on stroke 3, tick on the topper); no bed")
