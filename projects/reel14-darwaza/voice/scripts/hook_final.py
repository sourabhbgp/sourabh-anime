"""Write the APPROVED hook (Sourabh 2026-12-04): old Mummy = hac-panting (Kahani, old-age cues, aged in post),
ringleader = Tinku (hb-tinku-3t: lead-in laugh trimmed). Runs the sound agent's mix_hook.py (unchanged on disk) three
times on the same timeline: full, Mummy only, boy only. Writes to sound/hook/: hook-final.wav, hook-final-tail.wav,
stems/final/{bell,beds,fx,voice,voice-mummy,voice-boy}.wav, hook-final.json (every line and key sound, reel clock)."""
import json, os, shutil, sys
from pathlib import Path

here = Path(__file__).resolve().parents[1]
snd = here.parent / "sound" / "hook"
MT, BT = "hac-panting", "hb-tinku-3t"
picks = here / "hook" / "final-picks.json"
picks.write_text(json.dumps({"s01": MT, "_beats": {"01-mummy-aa-rahi": MT, "01-boy-bhaag": BT}}))
base = (snd / "mix_hook.py").read_text()
SW = [('picks = json.load(open(VDIR + ("picks.json" if VOICE == "A" else "picks-B.json")))', 'picks = json.load(open(PICKS))'),
      ('os.makedirs("stems", exist_ok=True)', 'os.makedirs(OUTD + "/stems", exist_ok=True)'),
      ('sd = "stems" + ("/" + VOICE if VOICE else "")', 'sd = OUTD + "/stems"'),
      ('"stems/_mix_pre.wav"', 'OUTD + "/stems/_mix_pre.wav"'), ('"stems/_mix_lim.wav"', 'OUTD + "/stems/_mix_lim.wav"'),
      ('write(f"hook-mix{tag}.wav"', 'write(OUTD + "/hook-mix.wav"'),
      ('if os.path.exists(f"stems/{f}.wav"): os.remove(f"stems/{f}.wav")',
       'if os.path.exists(OUTD + f"/stems/{f}.wav"): os.remove(OUTD + f"/stems/{f}.wav")'),
      # stems are pre-limiter and can pass 0 dBFS: write float so they never clip (the final mix is limited, -1.9 dBFS)
      ('"-c:a", "pcm_s24le", path], input=', '"-c:a", "pcm_f32le", path], input=')]
MUTE_M = [("    voice.put(p1 + wet(p1, IR_HALL, -19), at, 0.15)", "    pass"),
          ("    voice.put(p2 + wet(p2, IR_HALL, -19), at, 0.0)", "    pass"),
          ("    voice.put(br + wet(br, IR_HALL, -24), T[\"breath\"], 0.05)", "    pass")]
MUTE_B = [("    voice.put(bb + wet(bb, IR_PORCH, -16), at, 0.1)", "    pass")]


def run(name, extra):
    src = base
    for a, b in SW + extra:
        if src.count(a) < 1:
            sys.exit(f"mix_hook.py changed, cannot find: {a}")
        src = src.replace(a, b)
    out = here / "hook" / "mix" / f"final-{name}"
    out.mkdir(parents=True, exist_ok=True)
    cwd = os.getcwd(); os.chdir(snd); os.environ["VOICE"] = "final"
    g = {"__name__": "__main__", "PICKS": str(picks), "OUTD": str(out)}
    exec(compile(src, str(snd / "mix_hook.py"), "exec"), g)
    os.chdir(cwd)
    return out, g


full, g = run("full", [])
mon, _ = run("mummy", MUTE_B)
bon, _ = run("boy", MUTE_M)
st = snd / "stems" / "final"; st.mkdir(parents=True, exist_ok=True)
import subprocess
for a, b in ((full / "hook-mix.wav", snd / "hook-final.wav"), (full / "stems" / "tail.wav", snd / "hook-final-tail.wav")):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(a), "-c:a", "pcm_s24le", str(b)], check=True)
for k in ("bell", "beds", "fx", "voice"):
    shutil.copy(full / "stems" / f"{k}.wav", st / f"{k}.wav")
shutil.copy(mon / "stems" / "voice.wav", st / "voice-mummy.wav")
shutil.copy(bon / "stems" / "voice.wav", st / "voice-boy.wav")
T = g["T"]; f = lambda v: round(float(v), 3)  # noqa: E731
meta = {
    "approved": "Sourabh 2026-12-04: old Mummy (a)+(c), ringleader Tinku",
    "length_s": f(g["END"]), "planned_length_s": 9.6, "fps": 30,
    "note": "Reel clock, seconds. END includes the 1 s dissolve into scene 2 (as the plan's 9.60). hook-final-tail.wav "
            "is 3.0 s more for the scene 2 join. The bell stop and every cue after it moved by shift_s (the bell stops "
            "right after the ringleader's last 'bhaag!').",
    "shift_s": f(g["SHIFT"]),
    "lines": [
        {"id": "01-mummy-aa-rahi (part 1)", "speaker": "MUMMY", "text": "Aa rahi hoon...", "start": f(T["v_mummy1"][0]), "end": f(T["v_mummy1"][1]),
         "take": MT, "note": "includes her panting breath after the words"},
        {"id": "01-mummy-aa-rahi (part 2)", "speaker": "MUMMY", "text": "...aa rahi hoon!", "start": f(T["v_mummy2"][0]), "end": f(T["v_mummy2"][1]), "take": MT},
        {"id": "01-boy-bhaag", "speaker": "LANEBOY", "text": "[laughing] Aa rahi hai! Bhaag, bhaag!", "start": f(T["v_boy"][0]),
         "end": f(T["v_boy"][1]), "take": BT, "laugh_from": f(g["VPLAN"]["boy"][0]),
         "note": "start = first word; laugh_from = his giggle on the snap cut, before the words"}],
    "sounds": {k: f(T[k]) for k in ("creak", "phone", "step1", "slap1", "step2", "slap2", "catch", "gasp", "thud", "snap",
                                     "giggle", "stop", "run", "moth", "scooter", "crow", "young_bell", "breath")},
    "sound_notes": {"thud": "her forehead hits the floor (hard cut ON it)", "snap": "cut outside, sound snaps back",
                    "stop": "the finger lifts, the bell STOPS DEAD", "young_bell": "the young bell starts inside the dissolve",
                    "gasp": "sound QA 2026-12-04: moved from 3.24 (it sat under her words) to right after 'hoon!'",
                    "breath": "her stunned breath on the floor (H5), her own voice, cut by the snap"},
    "files": {"mix": "hook-final.wav", "tail": "hook-final-tail.wav",
              "stems": {k: f"stems/final/{k}.wav" for k in ("bell", "beds", "fx", "voice", "voice-mummy", "voice-boy")}},
    "watch": "Her second call is late against the plan: the aged take pants between the halves, so in part 2 the words 'aa rahi hoon!' sit at about 3.0 to 3.73 (the panting fills 2.05 to 3.0), over the slipper catch (2.93); the gasp now follows the words at 3.66 (sound QA), ending 0.27 s before the thud (4.00). This is exactly what Sourabh approved by ear on hook.html (m-ac-panting). The picture should show her calling as she trips.",
    "words": "Measured (sound QA 2026-12-04): part 1 = an effort grunt 0.15-0.26 and two pants 0.26-1.12; the WORDS 'Aa rahi hoon...' are 1.14-1.88 (they start just before the H2 cut at 1.30). Part 2 = pants 2.05-2.84, words 'aa rahi hoon!' 2.84-3.66. H1 lip sync: pant shapes 0.15-1.12, the words only from 1.14.",
}
(snd / "hook-final.json").write_text(json.dumps(meta, indent=1))
print(json.dumps({k: meta[k] for k in ("length_s", "shift_s")}), meta["lines"], meta["sounds"]["thud"], meta["sounds"]["stop"])
