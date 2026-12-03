#!/usr/bin/env python3
"""Ep 02 v6: the opening's frame numbers (30 fps) and the reel timing dict (final/timing.json, sound stand-in).
The opening builder (v6/open/build_open_v6.py), the join (final/build_v6.py) and the sound scripts read this."""
import json
from pathlib import Path

FPS = 30
# ---- opening: main shot M (plate S1-01a), inserts ECU (nose) and BARB (barber's face) ----
SNIP1, LAND1 = 6, 13                 # clump 1: forehead
TWITCH, UP1, UP1_END = 15, 19, 31    # a: one nose twitch (15..18), then frozen, eyes up at his own forehead, to 30
SNIP2, LAND2 = 33, 41                # clump 2: lid and cheek of the brown eye
SCRUNCH, SCRUNCH_END = 42, 52        # b: the big "> <" scrunch + his head jerk on 42
PRESS = 46                           # the barber's palm presses the head back: 2 frames down, 2 back
UP2, UP2_END = 52, 59                # eyes flick up to the hand
HAND1, HAND2, HAND_HOLD_END = 59, 62, 78   # the hand under the cape: rises, stops at the collar, held 0.5 s
SNIP3 = 78
ECU0, ECU1 = 80, 99                  # insert: the tuft lands on his nose tip and trembles
LAND3 = 85
BREATH_IN, BREATH_OUT = 88, 93
CROSS0 = 99                          # c: cross-eyed at the tuft, held 0.6 s
SNIP4 = 108
BLOW, HOP, LAND4 = 117, 119, 129     # pff; the tuft hops up and lands back on the same spot
BARB0, BARB1 = 136, 160              # insert: the barber's stern face above him
SNIP5 = 147
GIVEUP = 160                         # d: shoulders drop, mouth corners down
STILL0, STILL1 = 162, 192            # held still 1 s
SIL0, SIL1 = 165, 191                # total silence inside the hold
SLIDE = 192                          # eyes slide to the brush (open on it at 195)
N_OPEN = 206

OPEN = dict(fps=FPS, frames=N_OPEN, snips=[SNIP1, SNIP2, SNIP3, SNIP4, SNIP5], snip_far=[SNIP4],
            lands=dict(forehead=LAND1, eyelid=LAND2, nose_tuft=LAND3, tuft_back=LAND4), sniff=TWITCH, head_jerk=SCRUNCH,
            palm_press=PRESS, cape_rustle=[HAND1, HAND2], breath_in=BREATH_IN, breath_out=BREATH_OUT, blow=BLOW, tuft_hop=HOP,
            exhale=GIVEUP, giveup=SIL0, giveup_end=SIL1, eyes_slide=SLIDE + 3,
            shots=dict(main_a=[0, ECU0], nose_closeup=[ECU0, ECU1], main_c=[ECU1, BARB0], barber_face=[BARB0, BARB1], main_d=[BARB1, N_OPEN]),
            reactions=dict(twitch=TWITCH, eyes_up_forehead=UP1, scrunch=SCRUNCH, palm_press=PRESS, eyes_up_hand=UP2, hand_under_cape=HAND1,
                           hand_stuck=HAND2, cross_eyed=CROSS0, blow=BLOW, tuft_lands_back=LAND4, frustrated_scrunch=LAND4 + 1, give_up=GIVEUP, eyes_slide=SLIDE + 3))

SONG_AT_P = 64.90      # source second of sarjo.wav ("aaja" word start) that falls on P, the pickup cut


def reel(B=None, END=None, PRE=None):
    """Timing dict of the whole reel. B, END, PRE: the helpers' timing.json dicts (None = the planned stand-in values)."""
    B = B or dict(frames=80, stroke_contacts=[26, 42, 58])
    END = END or dict(frames=134, shots=dict(C=0, D=30, E=52, last=74), setdown=9, bounce=14, snip_soft=[74 + 36])
    PRE = PRE or dict(grab=10)
    tl = []; f = 0
    def shot(i, n, **kw):
        nonlocal f
        tl.append(dict(id=i, start_frame=f, end_frame=f + n, start=round(f / FPS, 3), end=round((f + n) / FPS, 3), **kw)); f += n
    shot("open", N_OPEN); shot("02", 24); shot("03W", 48); shot("03c", 24)
    P = f
    shot("A", 48, what="pickup, he smiles"); shot("B", B["frames"], what="3 strokes on his own forearm")
    E0 = f
    ks = list(END["shots"].items())
    for i, (k, s0) in enumerate(ks):
        s1 = ks[i + 1][1] if i + 1 < len(ks) else END["frames"]
        shot(k, s1 - s0)
    for k, (a, b) in OPEN["shots"].items():
        tl.append(dict(id="open-" + k, start_frame=a, end_frame=b, start=round(a / FPS, 3), end=round(b / FPS, 3)))
    st = {s["id"]: s["start_frame"] for s in tl}
    sfx = []
    def cue(sound, frame, **kw):
        sfx.append(dict(sound=sound, frame=int(frame), t=round(frame / FPS, 3), **kw))
    for i, fr in enumerate(OPEN["snips"]):
        cue("snip", fr, n=i + 1, close=True, note="right at his ear" if fr != SNIP5 else "seen on the barber's face insert")
    for k, fr in OPEN["lands"].items():
        cue("tick", fr, where=k, note="a clump of cut hair lands" if k != "tuft_back" else "the tuft lands back on his nose")
    cue("sniff", OPEN["sniff"], note="one nose twitch")
    cue("thump", OPEN["palm_press"], note="the barber's palm presses his head back to centre (soft)")
    cue("rustle", HAND1, note="his hand pushes up under the cape"); cue("rustle", HAND2, note="it stops at the collar")
    cue("breath_in", BREATH_IN, note="nose close-up, the tuft trembles"); cue("breath_out", BREATH_OUT)
    cue("blow", BLOW, note="pff at the tuft"); cue("flutter", HOP, note="the tuft hops up")
    cue("exhale", GIVEUP, note="shoulders drop")
    cue("snip_soft", st["03W"] + 14, note="barber cuts on while he stares at the brush")
    cue("snip_soft", st["03W"] + 38, note="barber cuts on while he stares at the brush")
    cue("snip_soft", st["03c"] + 12, note="scissors at the top of frame close")
    cue("pickup", P + PRE.get("grab", 10), note="hand grips the brush")
    for i, c in enumerate(B["stroke_contacts"]):
        cue("stroke", st["B"] + c, n=i + 1, note="bristles run along his own forearm, wrist to elbow")
    if END.get("setdown") is not None:
        cue("setdown", E0 + END["setdown"], note="brush knocks the counter")
    if END.get("bounce") is not None:
        cue("setdown_bounce", E0 + END["bounce"])
    for s in END.get("snip_soft", []):
        cue("snip_soft", E0 + s, note="barber cuts on, cold")
    if END.get("blow") is not None:
        cue("blow", E0 + END["blow"], note="one small defeated pff at the hair on his nose")
    if END.get("tuft_hop") is not None:
        cue("flutter", E0 + END["tuft_hop"], note="the tuft hops up again")
    if END.get("tuft_back") is not None:
        cue("tick", E0 + END["tuft_back"], where="tuft_back", note="and lands back on his nose: the button")
    sfx.sort(key=lambda c: c["frame"])
    return dict(fps=FPS, total_frames=f, total=round(f / FPS, 3), P=P, P_t=round(P / FPS, 3), song_src_at_P=SONG_AT_P,
                music_in=P - 11, music_in_t=round((P - 11) / FPS, 3),
                music_in_note="song fades in from the bar line 64.53 so that 'aaja' starts on the pickup cut P; no song before it",
                silence=[SIL0, SIL1], silence_t=[round(SIL0 / FPS, 3), round(SIL1 / FPS, 3)],
                loop="last frame hard-cuts back to the opening's frame 0 (clean face)", open=OPEN, shots=tl, sfx=sfx)


if __name__ == "__main__":
    H = Path(__file__).resolve().parent
    json.dump(reel(), open(H / "sound/timing-standin.json", "w"), indent=1)
    json.dump(OPEN, open(H / "open/timing-open6.json", "w"), indent=1)
    t = reel(); print(t["total_frames"], t["total"], "P", t["P"], t["P_t"])
