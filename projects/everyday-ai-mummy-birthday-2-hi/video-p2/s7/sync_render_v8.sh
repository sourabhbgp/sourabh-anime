#!/bin/zsh
# S7 v8. Refresh the render host video-p2/s7/render-v8/ from the P2 video project (composition, p2 art, fonts) and the mix.
# Then: cd video-p2/s7/render-v8 && npx --yes hyperframes@0.8.78 render --quality high --output ../render/s7-v8.mp4
set -e
cd ${0:A:h}/../..
python3 video-p2/s7/make_s7v8.py; DUR=$(python3 video-p2/s7/make_s7v8.py --dur)
R=video-p2/s7/render-v8
mkdir -p $R/compositions $R/assets/img $R/assets/audio
cp video/compositions/s7v8.html $R/compositions/
rm -rf $R/assets/img $R/assets/fonts && mkdir -p $R/assets/img && cp -R video/assets/img/p1 video/assets/img/p2 video/assets/img/mouths $R/assets/img/ && cp -R video/assets/fonts $R/assets/
cp video-p2/s7/mix-v8.wav $R/assets/audio/mix.wav
cat > $R/index.html <<HTML
<!doctype html><html><head><meta charset="UTF-8"><script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#05060C}#root{position:relative;width:1080px;height:1920px;overflow:hidden}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="$DUR" data-width="1080" data-height="1920">
<div id="sc-s7v8" data-composition-id="s7v8" data-composition-src="compositions/s7v8.html" data-start="0" data-duration="$DUR" data-track-index="1" data-width="1080" data-height="1920"></div>
<audio id="mix" src="assets/audio/mix.wav" data-start="0" data-duration="$DUR" data-track-index="20" data-volume="1"></audio>
</div><script>window.__timelines=window.__timelines||{};window.__timelines["main"]=gsap.timeline({paused:true});</script></body></html>
HTML
echo '{"name":"p2-s7v8-render"}' > $R/hyperframes.json
echo "render host ready: $R"
