#!/bin/zsh
# Runs ON the M2 Pro: S1-02j and S1-03, same model, settings and prompts as this laptop's film_frames.py.
. ~/Desktop/sourabh-anime-worker/env.sh
cd $W/jobs/film
export HF_HUB_OFFLINE=1
KEEP="Redraw image 1 as a clean, detailed, high quality anime film frame. Keep image 1 exactly: same camera angle, same framing, same composition, same light and colours. "
FROZEN="Time is frozen: everything except the young man is desaturated, greyish and slightly cool; he alone is in full natural colour, lit like everyone else, with at most a very thin subtle edge light on one side; NO glow, NO halo, NO light around his body. "
STYLE=" Crisp clean line art, cel shading, warm evening light, no text, no tears."
run() {  # name ref prompt
  rm -f $1-raw.png
  mflux-generate-flux2-edit --model mflux-community/flux2-klein-4b-mflux-q8 --base-model flux2-klein-4b --low-ram --steps 4 \
    --vae-tiling --vae-tile-size 1024 --image-paths $2 r-lead-head.jpg 39.png S1-01-hd.png \
    --prompt "$KEEP$FROZEN$3$STYLE" --width 1920 --height 1088 --seed 5 --output $1-raw.png 2>&1 | grep -E "Peak|Error"
  echo "done $1"
}
run S1-02j v2-room.png "The curly-haired boy of image 4 (short messy curly black hair, NO ponytail, NO top knot, dark brown eyes, black headphones) frozen mid-shout big in the foreground; the young man of image 2 small in the doorway, hands in his pockets, in full colour."
run S1-03 v2-s103.png "The curly-haired boy of image 4 frozen mid-shout at the desk; the young man of image 2 in full colour in the middle of the room, rubbing the back of his head, embarrassed smile, black shorts, white flip-flops."
echo "ALL DONE"
