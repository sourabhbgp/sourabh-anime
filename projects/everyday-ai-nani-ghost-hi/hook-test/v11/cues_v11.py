"""One clock for picture AND sound of hook v11 (SCENES.md S1 + head of S2, SOUND-v11.md).
render_v11.py and mix_v11.py both import this. Run it to print the cue table and write cues_v11.json:
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/cues_v11.py
"""
import json
from pathlib import Path

H = Path(__file__).resolve().parent
P = H.parents[1]
FPS = 30
VERSION = "v11.1"  # v11.1: QA v11.0 fixes, morning M1-M3, N4c, S1/S2 crop, music bed


def fr(t):
    """snap a time to the frame grid so picture cuts and sound cues share one clock"""
    return int(t * FPS + 0.5 + 1e-9) / FPS


# lightning: fraction of the lit picture per frame (above 1 = a cold blue brightening of the drawn light, max 1.1)
FLASH1 = [1.1, 0.2, 0.9, 0.45, 0.30, 0.20, 0.14, 0.09, 0.05, 0.02]           # on N4, 2 pulses, then N4 dark
FLASH2 = [1.1, 0.25, 0.95, 0.5, 0.32, 0.22, 0.15, 0.10, 0.07, 0.05, 0.03, 0.02]  # on N3, 2 pulses, decays to cut at 4.2

C = {k: fr(v) for k, v in dict(
    door=0.0,       # N1, the door already swinging, push already moving
    n1b=0.5,        # N1b
    n2=1.0,         # N2 (half open)
    curtain=1.6,    # N4 dark: the curtain lifting, him asleep far away; wind gust
    flash1=2.5,     # lightning on N4 (2 pulses), thunder3
    n2b=3.0,        # N2 dark: the open door, black corridor
    flash2=3.8,     # lightning on N3: the long shadow on the corridor wall, thunder4
    n2c=4.2,        # N4 dark (the shadow gone with the light). Not back to N2: the door would close itself from wide to half
    gust2=4.4,      # v11.1: a last gust while the N4 curtain billows (it is drawn mid-billow)
    creep=4.6,      # N4 dark, slow creeping push toward the bed; wind dies, rain thins
    step=5.8,       # v11.1: hard cut to N4c, a step closer, the curtain hanging still, the wind gone
    close=7.0,      # S1: his sleeping face, the dark phone; near silence
    light_up=8.5,   # S2: the phone lights up; the RING (the hook's only hit)
    cut=8.8,        # hard cut mid-ring to M1 (morning, mid-jerk)
    ring_stop=9.6,  # the ring stops by itself (a missed call); M2 upright, breathing hard
    breath=10.6,    # M3: the breath out, hand on face, half smile
    cooker=11.0,    # one pressure-cooker whistle through the wall (v11.1: after the breath out)
    end=12.0,
).items()}

# picture segments: (start cue, panel, mode). mode: dark = night low exposure, flash = lightning pattern on the
# panel (its own dark in between), night = S1 dark-ish night grade, phone = S2 with the screen kept lit, day = morning
SHOTS = [
    ("door", "N1", "dark"),
    ("n1b", "N1b", "dark"),
    ("n2", "N2", "dark"),
    ("curtain", "N4", "dark"),
    ("flash1", "N4", "flash1"),
    ("n2b", "N2", "dark"),
    ("flash2", "N3", "flash2"),
    ("n2c", "N4", "dark"),  # held, then the creep starts at 4.6 (no cut there)
    ("step", "N4c", "dark"),
    ("close", "S1", "night"),
    ("light_up", "S2", "phone"),
    ("cut", "M1", "day"),
    ("ring_stop", "M2", "day"),
    ("breath", "M3", "day"),
]

SOUND_CUES = [  # display only (gains relative to the ring's peak = 0 dB; the mix is mix_v11.py)
    ("door", "room tone + rain_glass_a + wind_window_a + door_creak_a + music bed", None, "beds at full from frame 0, creak with the swing; bed -18 under the creak, fade in 0.5 s"),
    ("curtain", "wind gust (4.25 s of the file) peaks here, rain +2 dB", None, ""),
    ("flash1", "thunder3 (bite)", -17, "roll sinks 20 dB within 0.4 s of dark"),
    ("flash2", "thunder4 (bite)", -13, "roll dies by creep"),
    ("gust2", "a last wind gust under the billowing curtain", None, ""),
    ("creep", "rain -> -44 dB by close; bed swells to -8 under the creak by 6.5", None, "one dB-linear glide"),
    ("step", "wind gone", None, ""),
    ("close", "bed -30 dB in 80 ms, gone by 7.6; room tone + a whisper of rain", None, "the silence"),
    ("light_up", "ring_marimba from sample 0", 0, "the only hit, dry"),
    ("cut", "night beds out 2 frames, morning in 2 frames; ring carries, + room reverb", None, ""),
    ("ring_stop", "ring stops mid-cycle, 5 ms fade", None, ""),
    ("cooker", "cooker whistle through the wall", None, ""),
]


def segment_at(t):
    cur = SHOTS[0]
    for s in SHOTS:
        if t + 1e-6 >= C[s[0]]:
            cur = s
    return cur


if __name__ == "__main__":
    (H / "cues_v11.json").write_text(json.dumps({"fps": FPS, "cues": C, "shots": SHOTS}, indent=1))
    for k, v in sorted(C.items(), key=lambda kv: kv[1]):
        shot = [f"{p} ({m})" for (c, p, m) in SHOTS if c == k]
        snd = [f"{n}" + (f" {g:+g} dB" if g is not None else "") for (c, n, g, _) in SOUND_CUES if c == k]
        print(f"{v:6.2f} {k:10s} {' '.join(shot):14s} {'; '.join(snd)}")
