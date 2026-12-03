#!/usr/bin/env python3
"""Ep 02 v7 (BASELINE-BRIEF.md): v6 by subtraction. The opening's frame numbers (30 fps) and the reel timing dict.
Opening = ONE plate (S1-01a), no inserts: clean face, one landing (forehead + the brown eye's lashes and cheek), ONE light
face that tightens (half lids, nose scrunch, pout), the second snip drops the nose tuft (+ the rest of the map), cross-eyed
at it, pff, the tuft hops and lands back, a small tighten, blink, eyes slide to the brush. Every fall 9 to 12 frames.
From the brush insert on: v6 unchanged (v6/end/pre, v6/B, v6/end/frames).
Song: "Sar Jo Tera Chakraye" from frame 0, one contiguous stretch; source = reel t + (SONG_AT_P - P/30). The two opening
snips sit on beats of it: snip 1 on beat 4 of the fill bar (58.60), snip 2 on the "Sar" downbeat (59.26)."""
import json
from pathlib import Path

FPS = 30
SNIP1 = 13                       # beat 4 of the fill bar
FALL1_END = 24                   # clump 1 lands (forehead, lashes, cheek): about 10 frames in the air
FACE0 = 26                       # light face: half lids + a nose twitch ...
TIGHT_END = 36                   # ... tightening to a full nose scrunch, mouth into a pout (from 30)
SNIP2 = 33                       # "Sar" downbeat: the nose tuft and the rest of the hair fall
LAND3 = 44                       # tuft on the nose tip (11 frames in the air)
CROSS0 = 42                      # his eyes go cross-eyed as it arrives, held to the blow
BLOW, HOP, LAND4 = 62, 64, 76    # pff; the tuft hops (12 frames in the air) and lands back on the same spot
TIGHT2 = 77                      # it is back: nose scrunch, lids half (to 86)
TIGHT2_END = 87
BLINK = 87                       # 2 frames closed
SLIDE = 89                       # eyes on the brush (side look) to the cut
N_OPEN = 105

OPEN = dict(fps=FPS, frames=N_OPEN, snips=[SNIP1, SNIP2],
            lands=dict(clump1=FALL1_END, nose_tuft=LAND3, tuft_back=LAND4),
            reactions=dict(light_face=FACE0, tightens_to=TIGHT_END, cross_eyed=CROSS0, blow=BLOW, tuft_hop=HOP, tuft_lands_back=LAND4,
                           tighten2=TIGHT2, blink=BLINK, eyes_slide=SLIDE),
            shots=dict(main=[0, N_OPEN]))

SONG_AT_P = 64.86      # measured "aaja" onset in sarjo.wav: falls on P, the pickup cut (as v6)


def reel(B, END, PRE):
    tl = []; f = 0
    def shot(i, n, **kw):
        nonlocal f
        tl.append(dict(id=i, start_frame=f, end_frame=f + n, start=round(f / FPS, 3), end=round((f + n) / FPS, 3), **kw)); f += n
    shot("open", N_OPEN, what="one plate: hair lands, light face tightens, tuft, pff, it lands back, eyes slide to the brush")
    shot("02", 24, what="brush insert"); shot("03W", 48, what="wide, he looks at the brush"); shot("03c", 24, what="close stare")
    P = f
    shot("A", 48, what="pickup, he smiles"); shot("B", B["frames"], what="3 strokes on the barber's own forearm")
    E0 = f
    ks = list(END["shots"].items())
    for i, (k, s0) in enumerate(ks):
        s1 = ks[i + 1][1] if i + 1 < len(ks) else END["frames"]
        shot(k, s1 - s0)
    st = {s["id"]: s["start_frame"] for s in tl}
    sfx = []
    def cue(sound, frame, **kw):
        sfx.append(dict(sound=sound, frame=int(frame), t=round(frame / FPS, 3), **kw))
    for i, fr in enumerate(OPEN["snips"]):
        cue("snip", fr, n=i + 1, close=True, note="right at his ear, hair falls" if i == 0 else "right at his ear, the nose tuft falls")
    for s in PRE["snip_soft"]:
        cue("snip_soft", st["02"] + s, note="barber cuts on while he stares at the brush")
    cue("pickup", st["02"] + PRE["grab"], note="hand grips the brush")
    for i, c in enumerate(B["stroke_contacts"]):
        cue("stroke", st["B"] + c, n=i + 1, note="bristles run along the barber's own forearm, wrist to elbow")
    cue("setdown", E0 + END["setdown"], note="brush knocks the counter")
    cue("setdown_bounce", E0 + END["bounce"])
    for s in END["snip_soft"]:
        cue("snip_soft", E0 + s, note="barber cuts on, cold")
    sfx.sort(key=lambda c: c["frame"])
    pic = dict(open=OPEN["reactions"], smile=st["02"] + PRE["smile"],
               end_blow=E0 + END["blow"], end_tuft_hop=E0 + END["tuft_hop"], end_tuft_back=E0 + END["tuft_back"])
    return dict(fps=FPS, total_frames=f, total=round(f / FPS, 3), P=P, P_t=round(P / FPS, 3), song_src_at_P=SONG_AT_P,
                song_src_at_0=round(SONG_AT_P - P / FPS, 3), music_in=0, music_in_t=0.0,
                music_in_note="song from frame 0 (soft fade-in), one contiguous stretch; 'aaja' on the pickup cut P",
                loop="last frame hard-cuts back to the opening's frame 0 (clean face)", open=OPEN, shots=tl, sfx=sfx,
                picture_beats=pic, sounds_note="only scissors and brush sounds: no bed, no ticks, no breath, no pff")
