# leadboy LoRA klein-v2 (face only) training on a Modal GPU (ostris ai-toolkit, FLUX.2 klein base 4B, Apache 2.0).
# The image caches ai-toolkit (pinned commit), its packages and the model weights, so runs start fast.
# The dataset (png + txt pairs) is uploaded to the Volume at run time, so --data can point anywhere.
# Usage (from the repo root):
#   <modal> run brand/characters/lead/lora/klein-v2/modal_train.py --tag klein-v2 [--data DIR] [--steps N]
# Checkpoints: Volume leadboy-lora-out:/<tag>/ -> lab/open-image/train/lead/klein-v2-out/<tag>/
import modal, os, re, subprocess, sys, time, pathlib, json

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[4] if len(HERE.parents) > 4 else HERE  # inside the container the file sits in /root
AITK_COMMIT = "12395a103fd0ca499c631dc6f460a8778e11490d"  # ai-toolkit main on 2026-10-15, the code v1 trained with
VOL_NAME = "leadboy-lora-out"
GPU = "L40S"  # 48 GB

image = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("git", "libgl1", "libglib2.0-0")
    .env({"HF_HOME": "/hf", "PYTHONUNBUFFERED": "1", "PYTORCH_CUDA_ALLOC_CONF": "expandable_segments:True"})
    .pip_install("torch==2.11.0", "torchvision==0.26.0", "torchaudio==2.11.0",
                 index_url="https://download.pytorch.org/whl/cu128")  # same torch as the v1 Kaggle run
    .run_commands(
        f"git init -q /aitk && cd /aitk && git remote add origin https://github.com/ostris/ai-toolkit"
        f" && git fetch -q --depth 1 origin {AITK_COMMIT} && git checkout -q FETCH_HEAD",
        "printf 'torch==2.11.0\\ntorchvision==0.26.0\\ntorchaudio==2.11.0\\n' > /constraints.txt",
        "cd /aitk && pip install -q -r requirements.txt -c /constraints.txt",
        "python -c \"import torch; assert torch.__version__.startswith('2.11.0'), torch.__version__; print(torch.__version__)\"",
        # GPU-free import check (the extensions package touches CUDA on import, so it is not imported here)
        "python -c 'import diffusers, transformers, optimum.quanto, torchao, peft, bitsandbytes, lycoris, oyaml, kornia, timm'",
    )
    .run_commands(
        "python -c \"from huggingface_hub import snapshot_download as d, hf_hub_download as h;"
        " h('black-forest-labs/FLUX.2-klein-base-4B', 'flux-2-klein-base-4b.safetensors');"
        " d('Qwen/Qwen3-4B'); h('ai-toolkit/flux2_vae', 'ae.safetensors')\"",
    )
    .add_local_file(HERE / "training-config.yaml", "/cfg/training-config.yaml")
)
app = modal.App("leadboy-lora-klein-v2", image=image)
vol = modal.Volume.from_name(VOL_NAME, create_if_missing=True)


@app.function(gpu=GPU, timeout=6 * 3600, memory=32768, volumes={"/out": vol})
def train(tag: str, steps: int = 0) -> dict:
    import shutil, torch, yaml
    t0 = time.time()
    # copy data off the Volume: ai-toolkit writes its latent cache beside the images
    shutil.rmtree("/tmp/ds", ignore_errors=True)
    shutil.copytree(f"/out/_data/{tag}", "/tmp/ds")
    n_img = len([f for f in os.listdir("/tmp/ds") if f.endswith(".png")])

    cfg = yaml.safe_load(open("/cfg/training-config.yaml"))
    cfg["config"]["name"] = f"leadboy_{tag}"
    p = cfg["config"]["process"][0]
    p["training_folder"] = f"/out/{tag}"
    p["datasets"][0]["folder_path"] = "/tmp/ds"
    if steps:
        p["train"]["steps"] = steps
        p["save"]["save_every"] = min(p["save"]["save_every"], steps)
    vram = torch.cuda.get_device_properties(0).total_memory / 2**30
    gpu_name = torch.cuda.get_device_name(0)
    if vram < 40:  # small card: fall back to v1's memory savers
        p["model"].update(quantize=True, quantize_te=True, low_vram=True)
    os.makedirs(f"/out/{tag}", exist_ok=True)
    yaml.safe_dump(cfg, open(f"/out/{tag}/config-used.yaml", "w"), sort_keys=False)
    print(f"GPU {gpu_name} {vram:.0f} GB | images {n_img} | steps {p['train']['steps']} | "
          f"quantize {p['model']['quantize']} | res {p['datasets'][0]['resolution']}", flush=True)

    # run ai-toolkit, track tqdm "N/TOTAL" to time the training steps apart from model loading
    first = last = None
    proc = subprocess.Popen(f"cd /aitk && python run.py /out/{tag}/config-used.yaml", shell=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
    log = open(f"/tmp/train.log", "w")
    peak_used = 0
    try:
        buf = ""
        while True:
            ch = proc.stdout.read(1)
            if not ch:
                break
            if ch not in "\r\n":
                buf += ch
                continue
            line, buf = buf.strip(), ""
            if not line:
                continue
            log.write(line + "\n")
            m = re.search(rf"leadboy_{re.escape(tag)}:\s+\d+%.*?\|\s*(\d+)/(\d+) \[", line)
            if m:
                n = int(m.group(1))
                if first is None and n >= 1:
                    first = (n, time.time())
                if first and n > first[0]:
                    last = (n, time.time())
                if n % 50 == 0 or n == int(m.group(2)):
                    print(line, flush=True)
                    q = subprocess.run("nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits",
                                       shell=True, capture_output=True, text=True).stdout.strip()
                    peak_used = max(peak_used, int(q or 0))
            else:
                print(line, flush=True)
        rc = proc.wait()
    finally:
        log.close()
        shutil.copy("/tmp/train.log", f"/out/{tag}/train.log")
        smi = subprocess.run("nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader",
                             shell=True, capture_output=True, text=True).stdout.strip()
        stats = {"gpu": gpu_name, "vram_gb": round(vram, 1), "images": n_img, "steps": p["train"]["steps"],
                 "total_s": round(time.time() - t0),
                 "s_per_step": round((last[1] - first[1]) / (last[0] - first[0]), 3) if first and last else None,
                 "load_s": round(first[1] - t0) if first else None,
                 "peak_vram_mib_seen": peak_used, "nvidia_smi_end": smi}
        json.dump(stats, open(f"/out/{tag}/stats.json", "w"), indent=1)
        print("STATS", json.dumps(stats), flush=True)
        vol.commit()
    if rc != 0:
        raise RuntimeError(f"ai-toolkit exited {rc}; see /out/{tag}/train.log")
    return stats


@app.local_entrypoint()
def main(tag: str = "klein-v2", data: str = "lab/open-image/train/lead/data", steps: int = 0):
    ddir = pathlib.Path(data) if pathlib.Path(data).is_absolute() else REPO / data
    pngs = sorted(f for f in ddir.iterdir() if f.is_file() and f.suffix == ".png")
    files = sorted(pngs + [f.with_suffix(".txt") for f in pngs if f.with_suffix(".txt").exists()])  # no stray txt
    missing = [f.name for f in pngs if not f.with_suffix(".txt").exists()]
    if not pngs or missing:
        sys.exit(f"bad dataset {ddir}: {len(pngs)} png, captions missing for {missing}")
    print(f"uploading {len(pngs)} images + captions from {ddir} to {VOL_NAME}:/_data/{tag}/")
    try:
        vol.remove_file(f"/_data/{tag}", recursive=True)  # no leftovers from an earlier upload under this tag
    except Exception:
        pass
    with vol.batch_upload(force=True) as up:
        for f in files:
            up.put_file(str(f), f"/_data/{tag}/{f.name}")
    t = time.time()
    stats = train.remote(tag, steps)
    print(f"remote finished in {time.time() - t:.0f} s: {stats}")
    out = REPO / "lab/open-image/train/lead/klein-v2-out"
    out.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, "-m", "modal", "volume", "get", "--force", VOL_NAME, tag, str(out)], check=True)
    print("downloaded to", out / tag)
