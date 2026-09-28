<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>Clip 1: talking scene</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
@font-face { font-family: 'Baloo 2'; src: url('assets/baloo2-latin-800.woff2') format('woff2'); font-weight: 800; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #2A1810; }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; }
.layer { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
#bg img { position: absolute; left: 0; top: 0; width: 1080px; }
#head img { position: absolute; left: 0; top: 300px; width: 520px; }
svg.layer { overflow: visible; }
.tag { position: absolute; left: 70px; top: 1400px; font: 800 38px/1 'Baloo 2', sans-serif; color: #2A1810;
  background: #FFC83D; padding: 14px 24px 8px; border: 5px solid #2A1810; border-radius: 22px; }
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
  <div id="cam" class="layer">
    <div id="bg" class="layer"><img src="assets/bg.png" alt="" /></div>
    <svg id="mummy" class="layer" viewBox="0 0 1080 1920">
      <defs><filter id="lid" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.5"/></filter><linearGradient id="m-g" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ef9455"/><stop offset="1" stop-color="#f99a58"/></linearGradient><clipPath id="m-h0"><rect x="542" y="263" width="88" height="37"/></clipPath><clipPath id="m-h1"><rect x="652" y="225" width="72" height="41"/></clipPath></defs><g id="m-half"><g clip-path="url(#m-h0)"><ellipse cx="586" cy="300" rx="37" ry="30" fill="url(#m-g)" filter="url(#lid)"/></g><path d="M551 298 Q586 306 621 296" stroke="#1e0e06" stroke-width="7" fill="none" stroke-linecap="round"/><g clip-path="url(#m-h1)"><ellipse cx="688" cy="266" rx="29" ry="34" fill="url(#m-g)" filter="url(#lid)"/></g><path d="M661 263 Q688 273 715 262" stroke="#1e0e06" stroke-width="7" fill="none" stroke-linecap="round"/></g><g id="m-closed"><ellipse cx="586" cy="300" rx="37" ry="30" fill="url(#m-g)" filter="url(#lid)"/><path d="M551 301 Q586 320 621 299" stroke="#1e0e06" stroke-width="7" fill="none" stroke-linecap="round"/><ellipse cx="688" cy="266" rx="29" ry="34" fill="url(#m-g)" filter="url(#lid)"/><path d="M661 267 Q688 289 715 265" stroke="#1e0e06" stroke-width="7" fill="none" stroke-linecap="round"/></g>
    </svg>
    <div id="head" class="layer">
      <img src="assets/head.png" alt="" />
      <svg class="layer" viewBox="0 0 1080 1920">
        <defs>
          <filter id="soft" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="5" /></filter>
          <linearGradient id="skin" x1="0" x2="1" y1="0" y2="0">
            <stop offset="0" stop-color="#ffa259" /><stop offset=".55" stop-color="#f99a54" /><stop offset="1" stop-color="#e98d4e" />
          </linearGradient>
        </defs>
        <defs><linearGradient id="b-g" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#e8834a"/><stop offset="1" stop-color="#f98c4a"/></linearGradient><clipPath id="b-h0"><rect x="168" y="567" width="104" height="45"/></clipPath><clipPath id="b-h1"><rect x="290" y="528" width="80" height="43"/></clipPath></defs><g id="b-half"><g clip-path="url(#b-h0)"><ellipse cx="220" cy="612" rx="45" ry="38" fill="url(#b-g)" filter="url(#lid)"/></g><path d="M177 609 Q220 620 263 607" stroke="#1e0e06" stroke-width="7" fill="none" stroke-linecap="round"/><g clip-path="url(#b-h1)"><ellipse cx="330" cy="571" rx="33" ry="36" fill="url(#b-g)" filter="url(#lid)"/></g><path d="M299 568 Q330 579 361 566" stroke="#1e0e06" stroke-width="7" fill="none" stroke-linecap="round"/></g><g id="b-closed"><ellipse cx="220" cy="612" rx="45" ry="38" fill="url(#b-g)" filter="url(#lid)"/><path d="M177 614 Q220 638 263 610" stroke="#1e0e06" stroke-width="7" fill="none" stroke-linecap="round"/><ellipse cx="330" cy="571" rx="33" ry="36" fill="url(#b-g)" filter="url(#lid)"/><path d="M299 573 Q330 596 361 569" stroke="#1e0e06" stroke-width="7" fill="none" stroke-linecap="round"/></g>
        <g id="mouth" transform="translate(302 684) rotate(-15)">
          <g id="patch"><ellipse cx="0" cy="3" rx="80" ry="27" fill="url(#skin)" filter="url(#soft)" /></g>
          __MOUTHS__
        </g>
      </svg>
    </div>
  </div>
  <div class="tag">__LABEL__</div>
  <audio id="vo" src="assets/line.mp3" data-start="__LEAD__" data-duration="__VODUR__" data-track-index="5" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {};
const LEAD = __LEAD__, DUR = __DUR__;
const CUES = __CUES__;
const SHAPES = __SHAPES__, HYB = __HYB__;
const tl = gsap.timeline({ paused: true });

// initial state (zero-time tl.set is reverted on seek to 0, so set it here too)
const hideAll = () => SHAPES.forEach(s => gsap.set("#mo-" + s, { opacity: 0 }));
hideAll();
gsap.set("#patch", { opacity: HYB ? 1 : 0 });
if (HYB) gsap.set("#mo-X", { opacity: 1 });
gsap.set(["#b-half","#b-closed","#m-half","#m-closed"], { opacity: 0 });
gsap.set("#head", { transformOrigin: "280px 820px", rotation: 0, y: 0 });
gsap.set("#cam", { transformOrigin: "320px 700px", scale: 1 });

// lip sync: one visible shape at a time; X shows the painted mouth
CUES.forEach(c => {
  const t = Math.max(0, LEAD + c.t - 0.033);  // mouth leads the sound by one frame, as animators do
  SHAPES.forEach(s => tl.set("#mo-" + s, { opacity: s === c.s ? 1 : 0 }, t));
  if (!HYB) tl.set("#patch", { opacity: c.s === "X" ? 0 : 1 }, t);
});

// blinks: half, closed, closed, half
function blink(p, t) {
  const f = 1 / 30;
  tl.set(p + "-half", { opacity: 1 }, t).set(p + "-half", { opacity: 0 }, t + f)
    .set(p + "-closed", { opacity: 1 }, t + f).set(p + "-closed", { opacity: 0 }, t + 3 * f)
    .set(p + "-half", { opacity: 1 }, t + 3 * f).set(p + "-half", { opacity: 0 }, t + 4 * f);
}
[1.55, 3.95, 5.55].forEach(t => blink("#b", t));
[0.8, 2.7, 4.6].forEach(t => blink("#m", t));

// head: slow sway plus a nod on each stressed word
tl.to("#head", { rotation: 0.9, duration: DUR / 2, ease: "sine.inOut" }, 0)
  .to("#head", { rotation: -0.6, duration: DUR / 2, ease: "sine.inOut" }, DUR / 2);
[0.35, 1.0, 1.85, 2.85, 4.25, 5.05].forEach(t => {
  tl.to("#head", { y: 7, duration: 0.14, ease: "power2.out" }, LEAD + t)
    .to("#head", { y: 0, duration: 0.32, ease: "power2.inOut" }, LEAD + t + 0.14);
});

// camera: slow push in
tl.fromTo("#cam", { scale: 1 }, { scale: 1.06, duration: DUR, ease: "none" }, 0);

window.__timelines["main"] = tl;
</script>
</body>
</html>
