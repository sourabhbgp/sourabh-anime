#!/bin/zsh
# Refresh the render host video-p2/s3/render/ from the P2 video project (composition, p2 art, fonts) and the mix.
# Then: cd video-p2/s3/render && npx --yes hyperframes@0.8.78 render --quality high --output s3-v7.mp4
set -e
cd ${0:A:h}/../..
# v7: the room-search art (media/art/p2s3-search-*-hd.png) copied in when it exists; a missing one renders as a labelled card
for n in bed mattress desk lost; do [[ -f media/art/p2s3-search-$n-hd.png ]] && cp media/art/p2s3-search-$n-hd.png video/assets/img/p2/p2s3-search-$n.png || echo "PLACEHOLDER p2s3-search-$n"; done
python3 video-p2/s3/make_s3.py; DUR=$(python3 video-p2/s3/make_s3.py --dur)
R=video-p2/s3/render
mkdir -p $R/compositions $R/assets/img $R/assets/audio
cp video/compositions/s3.html $R/compositions/
rm -rf $R/assets/img $R/assets/fonts && mkdir -p $R/assets/img && cp -R video/assets/img/p2 video/assets/img/mouths $R/assets/img/ && cp -R video/assets/fonts $R/assets/
cp video-p2/s3/mix.wav $R/assets/audio/mix.wav
cat > $R/index.html <<HTML
<!doctype html><html><head><meta charset="UTF-8"><script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#05060C}#root{position:relative;width:1080px;height:1920px;overflow:hidden}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="$DUR" data-width="1080" data-height="1920">
<div id="sc-s3" data-composition-id="s3" data-composition-src="compositions/s3.html" data-start="0" data-duration="$DUR" data-track-index="1" data-width="1080" data-height="1920"></div>
<audio id="mix" src="assets/audio/mix.wav" data-start="0" data-duration="$DUR" data-track-index="20" data-volume="1"></audio>
</div><script>window.__timelines=window.__timelines||{};window.__timelines["main"]=gsap.timeline({paused:true});</script></body></html>
HTML
echo '{"name":"p2-s3-render"}' > $R/hyperframes.json
echo "render host ready: $R"
