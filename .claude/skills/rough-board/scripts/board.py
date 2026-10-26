#!/usr/bin/env python3
"""Draw rough greyscale board frames for every cut in cuts.json with the local model (mflux).
Default model FLUX.2 klein 4B. A character with a "lora" ({"path", "scale", "trigger"}) is drawn with that LoRA and
its trigger word whenever the cut's picture names them. "model": "z-image" in cuts.json keeps the old Z-Image Turbo.
A cut with "anchor" (an image path, relative to the board folder) is drawn as a klein EDIT of that image: same place,
light and style, new camera and pose from "picture". "anchor" may be a list (e.g. the room plus a character
reference); "edit" (per cut or board) replaces the default edit prefix. Anchors are references (ChatGPT or a good local frame); the
frame itself is always the local model's.

Usage:
  python3 board.py BOARD_DIR                 # draw every cut that has no frame yet
  python3 board.py BOARD_DIR --only C004 C007 # redraw these cuts (keeps the old frame as frames/old/)
  python3 board.py BOARD_DIR --only C004 --seed 42
  python3 board.py BOARD_DIR --print C004     # show the prompt only
Frames land in BOARD_DIR/frames/<id>.png; the seed used is written back into cuts.json.
"""
import argparse, json, random, re, shutil, subprocess, sys
from pathlib import Path

STYLE = ("Greyscale pencil storyboard frame, anime style, cinematic, loose grey pencil lines with flat grey shading. ")
TAIL = (" One single picture, not a comic page. Greyscale only, no color, no text, no letters, no speech bubbles, "
        "no panel border. Eyes completely dry, no tears.")
SIZES = {"16:9": (1024, 576), "9:16": (576, 1024)}
MODELS = {
    "klein": ["mflux-generate-flux2", "--model", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model",
              "flux2-klein-4b", "--low-ram", "--steps", "4"],
    "z-image": ["mflux-generate-z-image-turbo", "--model", "OsaurusAI/Z-Image-Turbo-mflux-8bit", "--base-model",
                "z-image-turbo", "--steps", "8"],
}


def look(entry):
    return entry if isinstance(entry, str) else entry["look"]


def loras_for(board, cut):
    """LoRAs of the characters named in this cut's picture: [(path, scale), ...]."""
    out = []
    for name, entry in board.get("characters", {}).items():
        if isinstance(entry, dict) and entry.get("lora") and re.search(rf"\b{re.escape(name)}\b", cut["picture"]):
            out.append((entry["lora"]["path"], entry["lora"].get("scale", 1.0)))
    return out


EDIT = "Same young man, same room, same pencil style and light as the image. New shot: "


def prompt_for(board, cut):
    chars = board.get("characters", {})
    picture = cut["picture"].rstrip(". ")
    for name, entry in chars.items():
        desc = look(entry)
        if isinstance(entry, dict) and entry.get("lora", {}).get("trigger"):
            desc = f"{entry['lora']['trigger']}, {desc}"
        # never send the name itself: the model reads "Mummy" as an Egyptian mummy. The first mention gets the full
        # look, later mentions the look's first phrase ("the Indian mother").
        call = "the " + look(entry).split(",")[0].strip()
        picture = re.sub(rf"\b{re.escape(name)}\b", f"{call} ({desc})", picture, count=1)
        picture = re.sub(rf"\b{re.escape(name)}\b", call, picture)
    place = board.get("places", {}).get(cut.get("place", ""), cut.get("place", ""))
    shot = cut.get("shot", "")
    if cut.get("anchor"):
        return f"{cut.get('edit', board.get('edit', EDIT))}{picture}.{TAIL}"
    return f"{board.get('style', STYLE)}{shot.capitalize()} shot. {picture}. Setting: {place}.{TAIL}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("board_dir")
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--print", dest="show", nargs="*")
    a = ap.parse_args()
    d = Path(a.board_dir)
    board = json.loads((d / "cuts.json").read_text())
    if a.show is not None:
        for c in board["cuts"]:
            if not a.show or c["id"] in a.show:
                print(c["id"], prompt_for(board, c), "\n")
        return
    (d / "frames").mkdir(exist_ok=True)
    todo = [c for c in board["cuts"] if (a.only and c["id"] in a.only) or
            (not a.only and not (d / "frames" / f"{c['id']}.png").exists())]
    for i, c in enumerate(todo, 1):
        out = d / "frames" / f"{c['id']}.png"
        if out.exists():
            (d / "frames" / "old").mkdir(exist_ok=True)
            shutil.move(out, d / "frames" / "old" / out.name)
        seed = a.seed if a.seed is not None else (c.get("seed") if not a.only else None)
        seed = seed if seed is not None else random.randint(1, 99999)
        print(f"[{i}/{len(todo)}] {c['id']} seed {seed}", flush=True)
        w, h = SIZES[c.get("aspect", board.get("aspect", "16:9"))]
        base = MODELS[board.get("model", "klein")]
        if c.get("anchor"):
            anchors = c["anchor"] if isinstance(c["anchor"], list) else [c["anchor"]]
            base = ["mflux-generate-flux2-edit", *base[1:], "--image-paths", *[str((d / x).resolve()) for x in anchors]]
        cmd = [*base, "--prompt", prompt_for(board, c),
               "--width", str(w), "--height", str(h), "--seed", str(seed), "--output", str(out)]
        loras = loras_for(board, c)
        if loras:
            cmd += ["--lora-paths", *[p for p, _ in loras], "--lora-scales", *[str(x) for _, x in loras]]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode or not out.exists():
            sys.exit(f"{c['id']} failed:\n{r.stderr[-800:]}")
        c["seed"] = seed
        (d / "cuts.json").write_text(json.dumps(board, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
