<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>Clip 2: parts puppet</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
@font-face { font-family: 'Baloo 2'; src: url('assets/baloo2-latin-800.woff2') format('woff2'); font-weight: 800; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #2A1810; }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; }
#room { position: absolute; left: -60px; top: -60px; width: 1200px; height: 2040px; __ROOM__ }
#cam { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
/* the puppet lives in parts-sheet pixels; #rig scales it onto the stage */
#rig { position: absolute; left: 0; top: 0; width: 941px; height: 1672px; transform-origin: 0 0; }
.p { position: absolute; left: 0; top: 0; width: 941px; height: 1672px; }
.p img { position: absolute; display: block; }
svg.p { overflow: visible; }
.tag { position: absolute; left: 70px; top: 1560px; font: 800 38px/1 'Baloo 2', sans-serif; color: #2A1810;
  background: #FFC83D; padding: 14px 24px 8px; border: 5px solid #2A1810; border-radius: 22px; }
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
  <div id="room"></div>
  <div id="cam">
    <div id="rig">
      <div id="legs" class="p"><img src="assets/part-06.png" style="left:201px; top:782px" alt="" /></div>
      <div id="armR" class="p"><img src="assets/part-02.png" style="left:146px; top:432px" alt="" /></div>
      <div id="armPhone" class="p"><img src="assets/part-04.png" style="left:540px; top:425px" alt="" /></div>
      <div id="body" class="p">
        <div id="head" class="p" style="top:12px">
          <img src="assets/part-01.png" style="left:243px; top:20px" alt="" />
          <svg class="p" viewBox="0 0 941 1672">
            <defs>
              <filter id="soft" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="3" /></filter>
              <filter id="lid" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.5" /></filter>
              <linearGradient id="skin" x1="0" x2="1" y1="0" y2="0">
                <stop offset="0" stop-color="#fba858" /><stop offset=".5" stop-color="#f5a055" /><stop offset="1" stop-color="#e99550" />
              </linearGradient>
              <linearGradient id="lidg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ee9450" /><stop offset="1" stop-color="#fb9c52" /></linearGradient>
              <clipPath id="h0"><rect x="330" y="176" width="62" height="29" /></clipPath>
              <clipPath id="h1"><rect x="412" y="174" width="62" height="29" /></clipPath>
            </defs>
            <path d="M336 364 L464 364 L470 402 L330 402 Z" fill="#f7a45a" filter="url(#soft)" />
            <g id="b-half">
              <g clip-path="url(#h0)"><ellipse cx="361" cy="205" rx="26" ry="23" fill="url(#lidg)" filter="url(#lid)" /></g>
              <g clip-path="url(#h1)"><ellipse cx="443" cy="203" rx="26" ry="23" fill="url(#lidg)" filter="url(#lid)" /></g>
              <path d="M336 203 Q361 212 386 202" stroke="#1e0e06" stroke-width="4.5" fill="none" stroke-linecap="round" />
              <path d="M418 201 Q443 210 468 200" stroke="#1e0e06" stroke-width="4.5" fill="none" stroke-linecap="round" />
            </g>
            <g id="b-closed">
              <ellipse cx="361" cy="205" rx="26" ry="23" fill="url(#lidg)" filter="url(#lid)" />
              <ellipse cx="443" cy="203" rx="26" ry="23" fill="url(#lidg)" filter="url(#lid)" />
              <path d="M336 207 Q361 222 386 206" stroke="#1e0e06" stroke-width="4.5" fill="none" stroke-linecap="round" />
              <path d="M418 205 Q443 220 468 204" stroke="#1e0e06" stroke-width="4.5" fill="none" stroke-linecap="round" />
            </g>
            <g id="mouth" transform="translate(405 262)">
              <g id="patch"><ellipse cx="0" cy="2" rx="46" ry="16" fill="url(#skin)" filter="url(#soft)" /></g>
              __MOUTHS__
            </g>
          </svg>
        </div>
        <div id="torso" class="p"><img src="assets/part-03.png" style="left:185px; top:369px" alt="" /></div>
      </div>
      <div id="armStop" class="p"><img src="assets/part-05.png" style="left:545px; top:430px" alt="" /></div>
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
const S = 1.55, OX = 440 - 400 * S, OY = 250 - 20 * S;   // sheet (400, 20) lands at stage (470, 250)

// rest pose (zero-time tl.set is reverted on seek to 0, so gsap.set it too)
gsap.set("#rig", { x: OX, y: OY, scale: S });
SHAPES.forEach(s => gsap.set("#mo-" + s, { opacity: s === "X" ? 1 : 0 }));
gsap.set("#patch", { opacity: 1 });
gsap.set(["#b-half", "#b-closed"], { opacity: 0 });
gsap.set("#head", { transformOrigin: "400px 372px", rotation: 0, y: 0 });
gsap.set("#body", { transformOrigin: "420px 800px", rotation: 0, scaleY: 1 });
gsap.set("#armR", { transformOrigin: "242px 455px", rotation: 0 });
gsap.set("#armPhone", { transformOrigin: "606px 468px", rotation: 0, opacity: 1 });
gsap.set("#armStop", { transformOrigin: "590px 470px", rotation: -30, scale: 0.5, opacity: 0 });
gsap.set("#cam", { transformOrigin: "470px 700px", scale: 1 });

// lip sync (mouth leads the sound by one frame)
CUES.forEach(c => {
  const t = Math.max(0, LEAD + c.t - 0.033);
  SHAPES.forEach(s => tl.set("#mo-" + s, { opacity: s === c.s ? 1 : 0 }, t));
});

// blinks: half, closed, closed, half
function blink(t) {
  const f = 1 / 30;
  tl.set("#b-half", { opacity: 1 }, t).set("#b-half", { opacity: 0 }, t + f)
    .set("#b-closed", { opacity: 1 }, t + f).set("#b-closed", { opacity: 0 }, t + 3 * f)
    .set("#b-half", { opacity: 1 }, t + 3 * f).set("#b-half", { opacity: 0 }, t + 4 * f);
}
[1.3, 3.55, 5.5].forEach(blink);

// breathing and idle sway
tl.to("#body", { scaleY: 1.008, duration: 1.1, ease: "sine.inOut", repeat: Math.ceil(DUR / 1.1), yoyo: true }, 0);
tl.to("#armR", { rotation: 2.5, duration: 1.4, ease: "sine.inOut", repeat: Math.ceil(DUR / 1.4), yoyo: true }, 0);

// "Mummy ruko ruko!": phone arm drops, stop hand pops up, body leans in
const G = LEAD + 0.15;
tl.to("#armPhone", { rotation: 25, opacity: 0, duration: 0.18, ease: "power2.in" }, G)
  .to("#armStop", { rotation: 0, scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.2)" }, G + 0.08)
  .to("#body", { rotation: 2, duration: 0.3, ease: "power2.out" }, G)
  .to("#armStop", { rotation: -6, duration: 0.12, ease: "sine.inOut", repeat: 3, yoyo: true }, LEAD + 0.75)
  .to("#body", { rotation: 0, duration: 0.5, ease: "power2.inOut" }, LEAD + 2.1);
// "Pehle ChatGPT se pooch lete hain": stop hand goes down, phone comes back up
const P = LEAD + 2.45;
tl.to("#armStop", { rotation: -25, scale: 0.6, opacity: 0, duration: 0.2, ease: "power2.in" }, P)
  .fromTo("#armPhone", { rotation: 30, opacity: 0 }, { rotation: 0, opacity: 1, duration: 0.35, ease: "back.out(1.8)", immediateRender: false }, P + 0.1)
  .to("#armPhone", { y: -8, duration: 0.2, ease: "sine.inOut", repeat: 1, yoyo: true }, LEAD + 3.0);

// head: nod on stressed words, tilt while asking
[0.35, 1.0, 1.85, 2.85, 4.25, 5.05].forEach(t => {
  tl.to("#head", { y: 6, duration: 0.13, ease: "power2.out" }, LEAD + t)
    .to("#head", { y: 0, duration: 0.3, ease: "power2.inOut" }, LEAD + t + 0.13);
});
tl.to("#head", { rotation: -4, duration: 0.5, ease: "sine.inOut" }, LEAD + 0.2)
  .to("#head", { rotation: 3, duration: 0.6, ease: "sine.inOut" }, LEAD + 2.5)
  .to("#head", { rotation: 6, duration: 0.5, ease: "sine.inOut" }, LEAD + 4.3);

// camera: slow push in
tl.fromTo("#cam", { scale: 1 }, { scale: 1.05, duration: DUR, ease: "none" }, 0);

window.__timelines["main"] = tl;
</script>
</body>
</html>
