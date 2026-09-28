#!/bin/zsh
# Mount one scene in a throwaway host and snapshot frames from it.
# Usage: tools/scene_snap.sh <scene-id> <t1,t2,...>   (times relative to the scene)
# Canvas 1080x1920. Hatched bands mark the caption zone and Instagram's own UI
# (placeholder zones: check them against the current Reels spec).
# Writes PNGs to /tmp/scene-snap/<scene-id>/ and prints their paths.
set -e
here=${0:A:h:h}
id=$1; times=$2
spec=$here/specs/$id.json
dur=$(python3 -c "import json;print(json.load(open('$spec'))['duration'])")
work=/tmp/scene-snap/$id; rm -rf $work; mkdir -p $work/compositions
cp $here/compositions/$id.html $work/compositions/
[ -d $here/assets ] && cp -R $here/assets $work/ 2>/dev/null || true
cat > $work/index.html <<HTML
<!doctype html><html><head><meta charset="UTF-8"><script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#0A1020}
#root{position:relative;width:1080px;height:1920px}#bg{position:absolute;inset:0;background:radial-gradient(1100px 1300px at 50% -10%,#16203C 0%,#0A1020 62%)}
#capzone,.ui{position:absolute;background:repeating-linear-gradient(45deg,rgba(255,255,255,.04) 0 12px,transparent 12px 24px)}#capzone{left:0;right:0;top:1290px;height:190px}.ui.top{left:0;right:0;top:0;height:220px}.ui.bot{left:0;right:0;bottom:0;height:420px}.ui.side{right:0;top:900px;width:140px;height:600px}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="$dur" data-width="1080" data-height="1920">
<div id="bg" class="clip" data-start="0" data-duration="$dur" data-track-index="0"></div>
<div id="capzone" class="clip" data-start="0" data-duration="$dur" data-track-index="3"></div>
<div class="clip ui top" id="uit" data-start="0" data-duration="$dur" data-track-index="4"></div><div class="clip ui bot" id="uib" data-start="0" data-duration="$dur" data-track-index="5"></div><div class="clip ui side" id="uis" data-start="0" data-duration="$dur" data-track-index="6"></div>
<div id="$id" data-composition-id="$id" data-composition-src="compositions/$id.html" data-start="0" data-duration="$dur" data-track-index="1" data-width="1080" data-height="1920"></div>
</div><script>window.__timelines=window.__timelines||{};window.__timelines["main"]=gsap.timeline({paused:true});</script></body></html>
HTML
echo '{"name":"scene-snap"}' > $work/hyperframes.json
cd $work
npx --yes hyperframes@0.8.78 lint 2>&1 | tail -15
npx --yes hyperframes@0.8.78 snapshot --at $times 2>&1 | tail -5
find $work -name "*.png" -newer $work/index.html | sort
