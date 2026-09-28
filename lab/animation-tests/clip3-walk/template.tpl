<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>Clip 3: walk</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
@font-face { font-family: 'Baloo 2'; src: url('assets/baloo2-latin-800.woff2') format('woff2'); font-weight: 800; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #2A1810; }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; }
#room { position: absolute; left: 0; top: 0; width: 3411px; height: 1920px; }
#room img { display: block; width: 3411px; height: 1920px; }
#shadow { position: absolute; left: 0; top: 0; width: 300px; height: 40px; border-radius: 50%;
  background: radial-gradient(closest-side, rgba(40,20,5,.45), rgba(40,20,5,0)); }
/* the walker lives in walk-sheet pixels; #rig scales it onto the stage */
#rig { position: absolute; left: 0; top: 0; width: 941px; height: 1672px; transform-origin: 0 0; }
.p { position: absolute; left: 0; top: 0; width: 941px; height: 1672px; }
.p img { position: absolute; display: block; }
svg.p { overflow: visible; }
.tag { position: absolute; left: 70px; top: 250px; font: 800 38px/1 'Baloo 2', sans-serif; color: #2A1810;
  background: #FFC83D; padding: 14px 24px 8px; border: 5px solid #2A1810; border-radius: 22px; }
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
  <div id="room"><img src="assets/room-wide.png" alt="" /></div>
  <div id="shadow"></div>
  <div id="rig">
    <div id="armF" class="p"><img src="assets/part-04.png" style="left:375px; top:384px" alt="" /></div>
    <div id="thighF" class="p">
      <div id="shinF" class="p"><img src="assets/part-08.png" style="left:397px; top:1024px" alt="" /></div><img src="assets/part-06.png" style="left:373px; top:732px" alt="" /></div>
    <div id="bodyUp" class="p">
      <div id="head" class="p"><img src="assets/part-01.png" style="left:272px; top:71px" alt="" />
        <svg class="p" viewBox="0 0 941 1672">
          <defs><filter id="lid" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="1.2" /></filter></defs>
          <g id="b-half"><path d="M473 226 Q489 218 505 227 L505 239 L473 239 Z" fill="#f6934d" filter="url(#lid)" />
            <path d="M472 238 Q489 244 506 237" stroke="#1e0e06" stroke-width="4" fill="none" stroke-linecap="round" /></g>
          <g id="b-closed"><ellipse cx="489" cy="239" rx="18" ry="19" fill="#f6934d" filter="url(#lid)" />
            <path d="M472 241 Q489 252 506 240" stroke="#1e0e06" stroke-width="4" fill="none" stroke-linecap="round" /></g>
          __PROFILE_MOUTHS__
        </svg>
      </div>
      <div id="torso" class="p"><img src="assets/part-02.png" style="left:353px; top:355px" alt="" /></div>
    </div>
    <div id="thighN" class="p">
      <div id="shinN" class="p"><img src="assets/part-07.png" style="left:374px; top:1024px" alt="" /></div><img src="assets/part-05.png" style="left:373px; top:732px" alt="" /></div>
    <div id="armN" class="p"><img src="assets/part-03.png" style="left:372px; top:389px" alt="" /></div>
  </div>
  <div class="tag">__LABEL__</div>
  <audio id="vo" src="assets/line.mp3" data-start="__LEAD__" data-duration="__VODUR__" data-track-index="5" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {};
const LEAD = __LEAD__, DUR = __DUR__;
const CUES = __CUES__;
const SHAPES = __SHAPES__;
const tl = gsap.timeline({ paused: true });

// rig geometry in walk-sheet pixels
const S = 0.85, GROUND = 1700;             // scale onto the stage, feet line on the stage
const HIP = [456, 748], LT = 297, LS = 371, SOLE = 1411;
const T = 1.35, A = 11, K = 38, B = 14;     // cycle seconds, thigh swing, knee bend, arm swing
const rad = d => d * Math.PI / 180;

gsap.set("#thighN", { transformOrigin: "458px 748px" }); gsap.set("#shinN", { transformOrigin: "460px 1040px" });
gsap.set("#thighF", { transformOrigin: "452px 748px" }); gsap.set("#shinF", { transformOrigin: "465px 1040px" });
gsap.set("#armN", { transformOrigin: "448px 405px" }); gsap.set("#armF", { transformOrigin: "440px 400px" });
gsap.set("#head", { transformOrigin: "440px 380px" }); gsap.set("#bodyUp", { transformOrigin: "456px 748px" });
SHAPES.forEach(s => gsap.set("#mo-" + s, { opacity: s === "X" ? 1 : 0 }));
gsap.set(["#b-half", "#b-closed"], { opacity: 0 });

// one leg: thigh angle, knee bend (degrees, clockwise = backward when facing right)
function leg(ph) {
  const th = -A * Math.sin(ph);
  const kn = 4 + K * Math.pow(Math.max(0, Math.cos(ph + 0.45)), 1.4);
  return { th, kn };
}
function foot(l) {   // foot position relative to the hip
  return { x: -(LT * Math.sin(rad(l.th)) + LS * Math.sin(rad(l.th + l.kn))),
           y: LT * Math.cos(rad(l.th)) + LS * Math.cos(rad(l.th + l.kn)) };
}
function stanceNear(ph) { const m = ((ph % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI); return m >= Math.PI / 2 && m < 1.5 * Math.PI; }
function legs(t) { const ph = 2 * Math.PI * t / T; return { ph, n: leg(ph), f: leg(ph + Math.PI) }; }

// distance walked: the stance foot stays planted, so sum its backward travel step by step
function walked(t) {
  let x = 0, a = 0;
  const bounds = [];
  for (let k = 0; k < 40; k++) { const b = T / 4 + k * T / 2; if (b > 0 && b < t) bounds.push(b); }
  bounds.push(t);
  for (const b of bounds) {
    const mid = (a + b) / 2, near = stanceNear(2 * Math.PI * mid / T);
    const fa = foot(near ? legs(a).n : legs(a).f), fb = foot(near ? legs(b).n : legs(b).f);
    x += fa.x - fb.x;
    a = b;
  }
  return x;
}

// the room scrolls as far as the picture allows; the walker drifts right for the rest
const WTOT = walked(DUR) * S, ROOM_MAX = 3411 - 1080 - 10;
const WALKER0 = 400, WALKER_SHARE = Math.max(0.08, 1 - ROOM_MAX / WTOT);
function pose(t) {
  const { ph, n, f } = legs(t);
  const reach = Math.max(foot(n).y, foot(f).y);
  const hipY = GROUND - (HIP[1] + reach - HIP[1]) * S;   // lowest foot on the floor
  const w = walked(t) * S;
  const hipX = WALKER0 + WALKER_SHARE * w;
  gsap.set("#rig", { x: hipX - HIP[0] * S, y: hipY - HIP[1] * S, scale: S });
  gsap.set("#room", { x: -(w - WALKER_SHARE * w) });
  gsap.set("#shadow", { x: hipX - 150, y: GROUND - 20 });
  gsap.set("#thighN", { rotation: n.th }); gsap.set("#shinN", { rotation: n.kn });
  gsap.set("#thighF", { rotation: f.th }); gsap.set("#shinF", { rotation: f.kn });
  gsap.set("#armN", { rotation: B * Math.sin(ph) }); gsap.set("#armF", { rotation: -B * Math.sin(ph) });
  gsap.set("#bodyUp", { rotation: 3 + 1.2 * Math.cos(2 * ph) });
  gsap.set("#head", { rotation: -1.5 * Math.cos(2 * ph) });
}
pose(0);
const clock = { t: 0 };
tl.to(clock, { t: DUR, duration: DUR, ease: "none", onUpdate: () => pose(clock.t) }, 0);

// lip sync in profile (mouth leads the sound by one frame)
CUES.forEach(c => {
  const t = Math.max(0, LEAD + c.t - 0.033);
  SHAPES.forEach(s => tl.set("#mo-" + s, { opacity: s === c.s ? 1 : 0 }, t));
});

// blinks
function blink(t) {
  const f = 1 / 30;
  tl.set("#b-half", { opacity: 1 }, t).set("#b-half", { opacity: 0 }, t + f)
    .set("#b-closed", { opacity: 1 }, t + f).set("#b-closed", { opacity: 0 }, t + 3 * f)
    .set("#b-half", { opacity: 1 }, t + 3 * f).set("#b-half", { opacity: 0 }, t + 4 * f);
}
[1.4, 3.7].forEach(blink);

window.__timelines["main"] = tl;
</script>
</body>
</html>
