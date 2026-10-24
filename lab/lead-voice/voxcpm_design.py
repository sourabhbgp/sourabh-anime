# Lead (Beta) voice seed: design candidates in VoxCPM2 (openbmb/VoxCPM2, Apache-2.0) from TEXT ONLY, on a Modal GPU.
# No reference audio from ElevenLabs or any person goes in, so the seed voice is ours (docs/research/reports/
# "Owned voice for the lead.md"). Whisper large-v3 transcribes each take back (Hindi CER) and pyin measures pitch,
# so candidates can be ranked before Sourabh listens.
# Usage (from the repo root, M = ~/.local/bin/uvx modal):
#   M run lab/lead-voice/voxcpm_design.py::check                  # versions + generate() signature
#   M run lab/lead-voice/voxcpm_design.py::main [--seeds 6 --keep 6]
# Stage 1: every voice description x seeds on the neutral + trap lines. Stage 2: the top --keep candidates (by CER,
# then pitch near 170 Hz) speak the 8 mood lines, cloned from their own neutral take (prompt audio + transcript) with
# a style prefix. Output: lab/lead-voice/out/ (WAV + results.json, local only).
import modal, io, json, pathlib, time

GPU = "L40S"
VOXCPM = "voxcpm==2.0.3"
image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("ffmpeg", "git")
    .env({"HF_HOME": "/w/hf", "MODELSCOPE_CACHE": "/w/ms", "PYTHONUNBUFFERED": "1"})
    .pip_install("torch==2.8.0", "torchaudio==2.8.0", index_url="https://download.pytorch.org/whl/cu128")
    .pip_install(VOXCPM, "openai-whisper", "soundfile", "librosa", "numpy<2.3")
)
app = modal.App("lead-voice-voxcpm", image=image)
vol = modal.Volume.from_name("lead-voice-weights", create_if_missing=True)
HERE = pathlib.Path(__file__).parent
TARGET_HZ = 170.0  # Beta's slot in the family: Papa ~139 < Beta < Mummy ~215 (brand/voice/README.md)


def _cer(ref, hyp):
    import re
    norm = lambda s: re.sub(r"[\s\.\,\?\!।॥\-…'\"]", "", s.lower())
    a, b = norm(ref), norm(hyp)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1] / max(1, len(a))


@app.cls(gpu=GPU, volumes={"/w": vol}, timeout=3600, max_containers=3, scaledown_window=60)
class Voice:
    @modal.enter()
    def load(self):
        import whisper
        from voxcpm import VoxCPM
        self.tts = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
        self.asr = whisper.load_model("large-v3", download_root="/w/whisper")
        vol.commit()

    def _gen(self, seed, **kw):
        import numpy as np, random, torch
        random.seed(seed); np.random.seed(seed); torch.manual_seed(seed); torch.cuda.manual_seed_all(seed)
        return self.tts.generate(cfg_value=2.0, inference_timesteps=10, **kw)

    def _measure(self, wav, sr, text):
        import librosa, numpy as np
        y16 = librosa.resample(np.asarray(wav, dtype=np.float32), orig_sr=sr, target_sr=16000)
        hyp = self.asr.transcribe(y16, language="hi", fp16=True)["text"].strip()
        f0, vflag, _ = librosa.pyin(y16, fmin=70, fmax=400, sr=16000)
        f0 = f0[vflag] if vflag is not None else f0
        hz = float(np.nanmedian(f0)) if f0 is not None and len(f0) else 0.0
        return {"cer": round(_cer(text, hyp), 3), "hz": round(hz, 1), "secs": round(len(wav) / sr, 2), "asr": hyp}

    def _wav_bytes(self, wav, sr):
        import soundfile as sf
        buf = io.BytesIO(); sf.write(buf, wav, sr, format="WAV"); return buf.getvalue()

    @modal.method()
    def design(self, vid, desc, seed, lines):
        sr = self.tts.tts_model.sample_rate
        out = []
        for ln in lines:
            t0 = time.time()
            wav = self._gen(seed, text=f"({desc}){ln['text']}")
            m = self._measure(wav, sr, ln["text"])
            out.append({"voice": vid, "seed": seed, "line": ln["id"], "gen_s": round(time.time() - t0, 1), **m,
                        "wav": self._wav_bytes(wav, sr)})
        return out

    @modal.method()
    def moods(self, cand, ref_wav, ref_text, lines):
        import tempfile
        sr = self.tts.tts_model.sample_rate
        ref = tempfile.NamedTemporaryFile(suffix=".wav", delete=False); ref.write(ref_wav); ref.close()
        out = []
        for ln in lines:
            # style control works with reference_wav_path only; with prompt_wav_path (continuation) the
            # parenthesised style is spoken aloud (run 1, 2026-10-24)
            wav = self._gen(cand["seed"], text=f"({ln['style']}){ln['text']}", reference_wav_path=ref.name)
            m = self._measure(wav, sr, ln["text"])
            out.append({"cand": cand["name"], "line": ln["id"], **m, "wav": self._wav_bytes(wav, sr)})
        return out


@app.function(gpu=GPU, volumes={"/w": vol}, timeout=1200)
def check_remote():
    import inspect, importlib.metadata as md
    from voxcpm import VoxCPM
    return {"voxcpm": md.version("voxcpm"), "torch": md.version("torch"),
            "generate": str(inspect.signature(VoxCPM.generate))}


@app.local_entrypoint()
def check():
    print(json.dumps(check_remote.remote(), indent=1))


@app.local_entrypoint()
def main(seeds: int = 6, keep: int = 6):
    cfg = json.loads((HERE / "lines.json").read_text())
    outdir = HERE / "out"; (outdir / "design").mkdir(parents=True, exist_ok=True); (outdir / "moods").mkdir(exist_ok=True)
    base = cfg["voices"]["base"]
    jobs = [(vid, f"{base} {d}", 1000 + s, cfg["design"]) for vid, d in cfg["voices"].items() if vid != "base"
            for s in range(seeds)]
    v = Voice()
    rows = []
    for res in v.design.starmap(jobs):
        for r in res:
            name = f"{r['voice']}-s{r['seed']}"
            (outdir / "design" / f"{name}-{r['line']}.wav").write_bytes(r.pop("wav"))
            rows.append({"name": name, **r})
    # rank: mean CER over both lines, then distance from the target pitch
    by = {}
    for r in rows:
        by.setdefault(r["name"], []).append(r)
    cands = []
    for name, rs in by.items():
        cer = sum(x["cer"] for x in rs) / len(rs)
        hz = next(x["hz"] for x in rs if x["line"] == "neutral")
        cands.append({"name": name, "voice": rs[0]["voice"], "seed": rs[0]["seed"], "cer": round(cer, 3), "hz": hz,
                      "score": round(cer + abs(hz - TARGET_HZ) / 400, 3)})
    cands.sort(key=lambda c: c["score"])
    top = cands[:keep]
    neutral = next(x["text"] for x in cfg["design"] if x["id"] == "neutral")
    mjobs = [(c, (outdir / "design" / f"{c['name']}-neutral.wav").read_bytes(), neutral, cfg["moods"]) for c in top]
    mrows = []
    for res in v.moods.starmap(mjobs):
        for r in res:
            (outdir / "moods" / f"{r['cand']}-{r['line']}.wav").write_bytes(r.pop("wav"))
            mrows.append(r)
    (outdir / "results.json").write_text(json.dumps(
        {"model": "openbmb/VoxCPM2", "package": VOXCPM, "cfg_value": 2.0, "inference_timesteps": 10,
         "descriptions": cfg["voices"], "candidates": cands, "design_rows": rows, "mood_rows": mrows},
        ensure_ascii=False, indent=1))
    print(f"{len(cands)} candidates, top {keep}:")
    for c in top:
        print(f"  {c['name']}: CER {c['cer']}, {c['hz']} Hz")


@app.local_entrypoint()
def moods_only():
    """Re-render stage 2 for the top candidates already in out/results.json."""
    cfg = json.loads((HERE / "lines.json").read_text())
    outdir = HERE / "out"; res = json.loads((outdir / "results.json").read_text())
    top = [c for c in res["candidates"] if 140 <= c["hz"] <= 190][:6]
    neutral = next(x["text"] for x in cfg["design"] if x["id"] == "neutral")
    mjobs = [(c, (outdir / "design" / f"{c['name']}-neutral.wav").read_bytes(), neutral, cfg["moods"]) for c in top]
    mrows = []
    for r in [r for res_ in Voice().moods.starmap(mjobs) for r in res_]:
        (outdir / "moods" / f"{r['cand']}-{r['line']}.wav").write_bytes(r.pop("wav"))
        mrows.append(r)
    res["mood_rows"] = mrows; res["mood_mode"] = "reference_wav_path + style prefix"
    (outdir / "results.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    for r in mrows:
        print(r["cand"], r["line"], r["cer"], r["hz"], r["secs"])
