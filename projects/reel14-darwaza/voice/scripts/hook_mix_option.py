"""Run the sound agent's hook mix (../sound/hook/mix_hook.py, unchanged on disk) with one audition's voices.

Usage: <voice-venv python> hook_mix_option.py <tag> <mummy-take> <boy-take>
  e.g. hook_mix_option.py a-panting ho3-2 hb-tinku-3   (takes = folders in voice/beats/)
The mix source is read and run in memory with three swaps: the picks come from these takes, and every output
(stems, temp files, the mix) goes to voice/hook/mix/<tag>/ instead of sound/hook/. Writes voice/hook/mix/<tag>.wav.
"""
import json, os, sys
from pathlib import Path

here = Path(__file__).resolve().parents[1]
tag, mt, bt = sys.argv[1:4]
out = here / "hook" / "mix" / tag
out.mkdir(parents=True, exist_ok=True)
picks = out / "picks.json"
picks.write_text(json.dumps({"s01": mt, "_beats": {"01-mummy-aa-rahi": mt, "01-boy-bhaag": bt}}))
snd = here.parent / "sound" / "hook"
src = (snd / "mix_hook.py").read_text()
swaps = [
    ('picks = json.load(open(VDIR + ("picks.json" if VOICE == "A" else "picks-B.json")))', 'picks = json.load(open(PICKS))'),
    ('os.makedirs("stems", exist_ok=True)', 'os.makedirs(OUTD + "/stems", exist_ok=True)'),
    ('sd = "stems" + ("/" + VOICE if VOICE else "")', 'sd = OUTD + "/stems"'),
    ('"stems/_mix_pre.wav"', 'OUTD + "/stems/_mix_pre.wav"'),
    ('"stems/_mix_lim.wav"', 'OUTD + "/stems/_mix_lim.wav"'),
    ('write(f"hook-mix{tag}.wav"', 'write(OUTD + "/hook-mix.wav"'),
    ('if os.path.exists(f"stems/{f}.wav"): os.remove(f"stems/{f}.wav")',
     'if os.path.exists(OUTD + f"/stems/{f}.wav"): os.remove(OUTD + f"/stems/{f}.wav")'),
]
for a, b in swaps:
    if src.count(a) < 1:
        sys.exit(f"mix_hook.py changed, cannot find: {a}")
    src = src.replace(a, b)
os.chdir(snd)
os.environ["VOICE"] = tag
g = {"__name__": "__main__", "PICKS": str(picks), "OUTD": str(out)}
exec(compile(src, str(snd / "mix_hook.py"), "exec"), g)
os.replace(out / "hook-mix.wav", here / "hook" / "mix" / f"{tag}.wav")
print("->", here / "hook" / "mix" / f"{tag}.wav")
