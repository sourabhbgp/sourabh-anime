# See-through (SIGGRAPH 2026, code Apache-2.0; LayerDiff weights OpenRAIL++) on a Modal GPU:
# one character image -> inpainted body-part layers (PSD + PNGs + depth).
# Usage (from final/): uvx modal run tools/seethrough_modal.py --src art/wip/cutout/S1-02i-hero-white.png --out art/wip/cutout/st
import modal, pathlib, io, zipfile

image = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("git", "libgl1", "libglib2.0-0")
    .env({"HF_HOME": "/hf", "PYTHONUNBUFFERED": "1"})
    .pip_install("torch==2.8.0", "torchvision==0.23.0", index_url="https://download.pytorch.org/whl/cu128")
    .run_commands(
        "git clone --depth 1 https://github.com/shitagaki-lab/see-through /st",
        "cd /st && grep -v -E 'PyQt6|qtpy|ipykernel|pytest|deepspeed' requirements.txt > /tmp/req.txt && pip install -r /tmp/req.txt",
        "cd /st && ln -sf common/assets assets",
    )
)
app = modal.App("see-through", image=image)
hf = modal.Volume.from_name("seethrough-hf", create_if_missing=True)


@app.function(gpu="L40S", timeout=1800, volumes={"/hf": hf})
def run(img: bytes, name: str, resolution: int, tblr: bool) -> bytes:
    import subprocess, os
    src = f"/tmp/{name}.png"
    open(src, "wb").write(img)
    cmd = ["python", "inference/scripts/inference_psd.py", "--srcp", src, "--save_to_psd",
           "--save_dir", "/tmp/out", "--resolution", str(resolution)]
    if tblr:
        cmd.append("--tblr_split")
    subprocess.run(cmd, cwd="/st", check=True, env={**os.environ, "PYTHONPATH": "/st:/st/common"})
    hf.commit()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for p in pathlib.Path("/tmp/out").rglob("*"):
            if p.is_file():
                z.write(p, p.relative_to("/tmp/out"))
    return buf.getvalue()


@app.local_entrypoint()
def main(src: str, out: str, resolution: int = 1280, tblr: bool = True):
    p = pathlib.Path(src)
    data = run.remote(p.read_bytes(), p.stem, resolution, tblr)
    o = pathlib.Path(out); o.mkdir(parents=True, exist_ok=True)
    zipfile.ZipFile(io.BytesIO(data)).extractall(o)
    print("saved to", o, sorted(x.name for x in o.rglob("*"))[:60])
