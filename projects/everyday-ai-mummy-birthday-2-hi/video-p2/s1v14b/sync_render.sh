#!/bin/zsh
# S1 v14 render host (derived from s1v13/sync_render.sh; SUFFIX=-bright RHOST=render-bright for the bright variant):
# Was: S1 v13 render host: art sync (media/art -> video/assets/img, placeholders only for missing files), composition, mix,
# then a host in video-p2/s1v13/render/ with only the files this scene uses. Then lint, the framing gate and the render:
#   zsh video-p2/s1v13/sync_render.sh [--placeholders]           (from anywhere; --placeholders = test placeholders)
#   cd video-p2/s1v13/render && npx --yes hyperframes@0.8.78 render --quality standard --output s1v13-draft.mp4
set -e
cd ${0:A:h}/../..
W=video-p2/s1v14b; R=$W/${RHOST:-render}; V=/Users/sourabh/Desktop/sourabh-anime
# (v14: no art sync run: the v13 panels are already in video/assets/img; run video-p2/s1v13/sync_art.py if they change)
python3 $W/make_s1v14b.py; BRIGHT=1 python3 $W/make_s1v14b.py
zsh $W/mix.sh
rm -rf $R/assets/img $R/assets/fonts $R/compositions && mkdir -p $R/compositions $R/assets/img/p1 $R/assets/img/p2 $R/assets/img/mouths $R/assets/audio
cp video/compositions/s1v14b${SUFFIX:-}.html $R/compositions/s1v14.html   # SUFFIX=-bright RHOST=render-bright: the bright variant
cp video/assets/img/p2/p2s1v13-*.png $R/assets/img/p2/
cp -R video/assets/img/mouths/p2s1v13-sit-talk $R/assets/img/mouths/
cp -R video/assets/fonts $R/assets/
cp $W/mix.wav $R/assets/audio/mix.wav
D=$(python3 -c "import json;print(json.load(open('$W/times.json'))['DUR'])")
cat > $R/index.html <<HTML
<!doctype html><html><head><meta charset="UTF-8"><script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#05060C}#root{position:relative;width:1080px;height:1920px;overflow:hidden}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="$D" data-width="1080" data-height="1920">
<div id="sc-s1v14" data-composition-id="s1v14" data-composition-src="compositions/s1v14.html" data-start="0" data-duration="$D" data-track-index="1" data-width="1080" data-height="1920"></div>
<audio id="mix" src="assets/audio/mix.wav" data-start="0" data-duration="$D" data-track-index="20" data-volume="1"></audio>
</div><script>window.__timelines=window.__timelines||{};window.__timelines["main"]=gsap.timeline({paused:true});</script></body></html>
HTML
echo '{"name":"p2-s1v14b-render"}' > $R/hyperframes.json
echo "render host ready: $R (DUR $D)"
