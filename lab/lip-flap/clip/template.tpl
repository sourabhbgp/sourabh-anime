<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>Lip flap test: Beta, p21</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #2A1810; }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; }
#cam { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
/* the panel at its native 1440 px, scaled to the 1080 frame; mouths sit in panel pixels */
#panel { position: absolute; left: 0; top: -17px; width: 1440px; height: 2606px; transform-origin: 0 0; transform: scale(0.75); }
#panel img { position: absolute; }
#art { left: 0; top: 0; width: 1440px; }
.mouth { left: __MX__px; top: __MY__px; width: __MW__px; height: __MW__px; opacity: 0; }
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
  <div id="cam">
    <div id="panel">
      <img id="art" src="assets/p21.png" alt="" />
      <img class="mouth" id="mo0" src="assets/mouth0.png" alt="" />
      <img class="mouth" id="mo1" src="assets/mouth1.png" alt="" />
      <img class="mouth" id="mo2" src="assets/mouth2.png" alt="" />
      <img class="mouth" id="mo3" src="assets/mouth3.png" alt="" />
    </div>
  </div>
  <audio id="vo" src="assets/line.wav" data-start="0" data-duration="__VODUR__" data-track-index="5" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {};
const DUR = __DUR__, FPS = __FPS__;
const STATES = __STATES__;
const tl = gsap.timeline({ paused: true });
const M = [0, 1, 2, 3].map(i => "#mo" + i);

// rest mouth (closed smile) at time zero, set outside the timeline so a seek to 0 keeps it
M.forEach((m, i) => gsap.set(m, { opacity: i === 0 ? 1 : 0 }));

// anime flap: swap the whole mouth drawing on each change of state
let prev = 0;
STATES.forEach((s, f) => {
  if (s === prev) return;
  M.forEach((m, i) => tl.set(m, { opacity: i === s ? 1 : 0 }, f / FPS));
  prev = s;
});

// camera: slow push toward his face with a gentle drift, so the frame is never still
gsap.set("#cam", { transformOrigin: "562px 790px", scale: 1.02 });
tl.to("#cam", { scale: 1.12, x: -6, y: 10, duration: DUR, ease: "sine.inOut" }, 0);

window.__timelines["main"] = tl;
</script>
</body>
</html>
