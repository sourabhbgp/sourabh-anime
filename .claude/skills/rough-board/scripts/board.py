#!/usr/bin/env python3
"""Draw rough greyscale board frames for every cut in cuts.json with the local model (mflux, Z-Image Turbo).

Usage:
  python3 board.py BOARD_DIR                 # draw every cut that has no frame yet
  python3 board.py BOARD_DIR --only C004 C007 # redraw these cuts (keeps the old frame as frames/old/)
  python3 board.py BOARD_DIR --only C004 --seed 42
  python3 board.py BOARD_DIR --print C004     # show the prompt only
Frames land in BOARD_DIR/frames/<id>.png; the seed used is written back into cuts.json.
"""
import argparse, json, random, re, shutil, subprocess, sys
from pathlib import Path

STYLE = ("rough storyboard sketch, loose grey pencil lines with flat grey value shading, unfinished animation "
         "storyboard panel, simple cartoon characters with simple faces, clear staging and readable poses. ")
TAIL = " Greyscale only, no color, no text, no letters, no speech bubbles, no panel border."
SIZES = {"16:9": (1024, 576), "9:16": (576, 1024)}
MODEL = ["--model", "OsaurusAI/Z-Image-Turbo-mflux-8bit", "--base-model", "z-image-turbo", "--steps", "8"]


def prompt_for(board, cut):
    chars = board.get("characters", {})
    picture = cut["picture"].rstrip(". ")
    for name, desc in chars.items():
        # never send the name itself: the model reads "Mummy" as an Egyptian mummy. The first mention gets the full
        # look, later mentions the look's first phrase ("the Indian mother").
        call = "the " + desc.split(",")[0].strip()
        picture = re.sub(rf"\b{re.escape(name)}\b", f"{call} ({desc})", picture, count=1)
        picture = re.sub(rf"\b{re.escape(name)}\b", call, picture)
    place = board.get("places", {}).get(cut.get("place", ""), cut.get("place", ""))
    shot = cut.get("shot", "")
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
    w, h = SIZES[board.get("aspect", "16:9")]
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
        r = subprocess.run(["mflux-generate-z-image-turbo", *MODEL, "--prompt", prompt_for(board, c),
                            "--width", str(w), "--height", str(h), "--seed", str(seed), "--output", str(out)],
                           capture_output=True, text=True)
        if r.returncode or not out.exists():
            sys.exit(f"{c['id']} failed:\n{r.stderr[-800:]}")
        c["seed"] = seed
        (d / "cuts.json").write_text(json.dumps(board, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
