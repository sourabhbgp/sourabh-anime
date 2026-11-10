import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { updateToon } from './toon.js';
import { COLORS, ANCHORS } from './spec.js';
import { buildHead } from './parts/head.js';
import { buildHair } from './parts/hair.js';
import { buildBody } from './parts/body.js';
import { matchFrame, matchBodyFrame } from './refAlign.js';
import { setupAnim } from './anim/player.js';
import { ANIM_CLIP } from './anim/clip.js';
import { HANDS_CLIP } from './anim/handsClip.js';
import { makeMocapClip } from './mocap/mocapClip.js';
import { makeWalkClip } from './walk/walkClip.js';
import { setupAnimeWalk } from './shot/animeWalk.js';

const q = new URLSearchParams(location.search);
if ((q.get('shot') || '').startsWith('anime-walk')) q.set('view', 'animewalk'); // the anime-walk shot: src/shot/ (the compare page is compare.html)
const isShotView = q.get('view') === 'animewalk';
if (isShotView) document.body.classList.add('shot'); // landscape 16:9
if (q.has('embed')) document.body.classList.add('embed');
const isBodyMatch = q.get('view') === 'matchbody'; // full body framed like the full-body reference
const isMatch = q.get('view') === 'match' || isBodyMatch; // round 3: front ortho view framed exactly like the master image
const wide = q.get('wide') === '1' && !q.has('snap') && !isMatch; // inspection mode: canvas fills the window
const W = isShotView ? 1920 : 1080, Hpx = isShotView ? 1080 : isBodyMatch ? 1914 : isMatch ? 1080 : 1920; // 9:16 reel frame (square for match, 16:9 for the film shot)
const canvas = document.getElementById('c');
if (wide) document.body.classList.add('wide');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(wide ? Math.min(devicePixelRatio, 2) : 1);
renderer.setSize(W, Hpx, false);
renderer.outputColorSpace = THREE.SRGBColorSpace;

const scene = new THREE.Scene();
scene.background = new THREE.Color(COLORS.bg);
const frameOf = () => { if (isBodyMatch) return matchBodyFrame(); const f = matchFrame(); return { ...f, halfX: f.half, halfY: f.half }; };
const refImg = isBodyMatch ? '/ref/body-front.png' : '/ref/master.png';
let camera = new THREE.PerspectiveCamera(24, W / Hpx, 0.05, 50);
if (isMatch) {
  const f = frameOf();
  camera = new THREE.OrthographicCamera(f.cx - f.halfX, f.cx + f.halfX, f.cy + f.halfY, f.cy - f.halfY, 0.05, 50);
  camera.position.set(0, 0, 5);
  document.body.classList.add('match'); if (isBodyMatch) document.body.style.setProperty('--ar', '660 / 1170');
}

// Ground: soft contact shadow only.
const shadow = new THREE.Mesh(
  new THREE.CircleGeometry(0.32, 48),
  new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.12 }),
);
shadow.rotation.x = -Math.PI / 2;
shadow.scale.set(1, 0.6, 1);
scene.add(shadow);

const hero = new THREE.Group();
hero.name = 'hero';
for (const build of [buildBody, buildHead, buildHair]) {
  try { hero.add(build()); } catch (e) { console.error('part failed', build.name, e); }
}
scene.add(hero);

// Named views. ?view=front|q34|side|back|face|faceq34|full
const VIEWS = {
  match: { pos: [0, 0, 5], target: [0, 0, 0] },
  matchbody: { pos: [0, 0, 5], target: [0, 0, 0] },
  full: { pos: [0, 1.05, 5.2], target: [0, 0.88, 0] },
  front: { pos: [0, 1.05, 5.2], target: [0, 0.88, 0] },
  q34: { pos: [3.4, 1.15, 3.9], target: [0, 0.88, 0] },
  side: { pos: [5.2, 1.05, 0], target: [0, 0.88, 0] },
  back: { pos: [0, 1.15, -5.2], target: [0, 0.88, 0] },
  face: { pos: [0, 1.56, 1.6], target: [0, 1.54, 0] },
  faceq34: { pos: [1.05, 1.58, 1.22], target: [0, 1.54, 0] },
  faceside: { pos: [1.6, 1.56, 0], target: [0, 1.54, 0] },
  bust: { pos: [0, 1.45, 2.0], target: [0, 1.35, 0] },
  waist: { pos: [0, 1.3, 2.7], target: [0, 1.28, 0] },
  waistq34: { pos: [1.75, 1.35, 2.05], target: [0, 1.28, 0] },
  waistside: { pos: [2.7, 1.3, 0], target: [0, 1.28, 0] },
  waistback: { pos: [0, 1.32, -2.7], target: [0, 1.28, 0] },
  legs: { pos: [0, 0.62, 3.0], target: [0, 0.55, 0] },
  legsq34: { pos: [1.95, 0.68, 2.3], target: [0, 0.55, 0] },
  legsside: { pos: [3.0, 0.62, 0], target: [0, 0.55, 0] },
  legsback: { pos: [0, 0.62, -3.0], target: [0, 0.55, 0] },
  feet: { pos: [0.55, 0.4, 1.25], target: [0, 0.07, 0.03] },
  feettop: { pos: [0, 2.3, 0.06], target: [0, 0.03, 0.05] }, // feet agent: top, front, side, back close-ups
  feetfront: { pos: [0, 0.14, 2.0], target: [0, 0.09, 0] },
  feetside: { pos: [1.5, 0.12, 0.05], target: [0, 0.09, 0.05] },
  feetback: { pos: [0, 0.16, -2.0], target: [0, 0.09, 0] },
  handL: { pos: [0.235, 0.77, 0.75], target: [0.235, 0.77, 0] }, // hand close-ups; ?handview=palm|back|pinky turns the hand
  handR: { pos: [-0.235, 0.77, 0.75], target: [-0.235, 0.77, 0] },
  anim: { pos: [0, 1.5, 2.0], target: [0, 1.46, 0] }, // head and shoulders: the Phase 2 test clip (src/anim/)
  hands: { pos: [0, 1.33, 3.4], target: [0, 1.27, 0] }, // waist up, wide enough that no hand leaves the frame
  mocap: { pos: [0, 1.33, 3.4], target: [0, 1.27, 0] }, // the same frame, ready-made motion capture (src/mocap/)
  walk: { pos: [3.7, 1.15, 4.3], target: [0, 0.9, 0] }, // src/walk/, ?angle=side|q34|front
  animewalk: { pos: [3.7, 1.15, 4.3], target: [0, 0.9, 0] }, // src/shot/: the finished anime walk, also ?shot=anime-walk
};
const view = VIEWS[q.get('view')] || VIEWS.full;
if (!isMatch) camera.position.set(...view.pos);
const controls = new OrbitControls(camera, canvas);
controls.target.set(...(isMatch ? [camera.position.x, camera.position.y, 0] : view.target));
const isShot = q.get('view') === 'animewalk';
const isAnim = ['anim', 'hands', 'mocap', 'walk', 'animewalk'].includes(q.get('view'));
if (isMatch || isAnim) controls.enabled = false; // the clip's camera never moves
controls.enableDamping = true;
// Keep the camera across Vite's auto-reloads (each saved file reloads the page). Per tab, per view; never in snaps.
const camKey = 'hero3d-cam:' + location.search;
if (!q.has('snap') && !isMatch && !isAnim) {
  try {
    const c = JSON.parse(sessionStorage.getItem(camKey) || 'null');
    if (c) { camera.position.fromArray(c.p); controls.target.fromArray(c.t); }
  } catch {}
  const save = () => { try { sessionStorage.setItem(camKey, JSON.stringify({ p: camera.position.toArray(), t: controls.target.toArray() })); } catch {} };
  controls.addEventListener('end', save);
  addEventListener('beforeunload', save);
}
controls.update();

function fit() {
  if (!wide) return;
  const r = canvas.getBoundingClientRect();
  renderer.setSize(r.width, r.height, false);
  camera.aspect = r.width / r.height;
  camera.updateProjectionMatrix();
}
if (wide) { addEventListener('resize', fit); fit(); }

// Master overlay (match view): a plane in front of everything; ?ref=0..1 sets its opacity.
let overlay = null;
if (isMatch) {
  const f = frameOf();
  const tex = new THREE.TextureLoader().load(refImg);
  tex.colorSpace = THREE.SRGBColorSpace;
  overlay = new THREE.Mesh(new THREE.PlaneGeometry(f.halfX * 2, f.halfY * 2),
    new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: parseFloat(q.get('ref') || '0'), depthTest: false }));
  overlay.position.set(f.cx, f.cy, 1);
  overlay.renderOrder = 999;
  scene.add(overlay);
  if (!q.has('snap')) {
    const box = document.createElement('div');
    box.id = 'matchui';
    box.innerHTML = `<label>master overlay <input id="op" type="range" min="0" max="1" step="0.05" value="${overlay.material.opacity}"></label>`;
    document.getElementById('views').after(box);
    box.querySelector('#op').oninput = (e) => { overlay.material.opacity = +e.target.value; };
    const img = document.createElement('img');
    img.src = refImg; img.id = 'masterimg';
    canvas.after(img);
  }
}

const spin = q.get('spin') === '1';
const clock = new THREE.Clock();
const anim = isShot ? setupAnimeWalk({ hero, scene, camera, renderer, query: q }) : isAnim ? setupAnim({ clip: q.get('view') === 'walk' ? makeWalkClip(q, { scene, camera, renderer, shadow }) : q.get('view') === 'mocap' ? makeMocapClip(q) : q.get('view') === 'hands' ? HANDS_CLIP : ANIM_CLIP, hero, scene, camera, renderer, query: q }) : null;
function frame() {
  if (anim) { anim.tick(); requestAnimationFrame(frame); return; }
  const t = clock.getElapsedTime();
  if (spin) hero.rotation.y = t * 0.6;
  controls.update();
  updateToon(camera);
  renderer.render(scene, camera);
  requestAnimationFrame(frame);
}
frame();
if (overlay) { const t = overlay.material.map; const done = () => { window.__ready = true; }; t.image && t.image.complete ? done() : (t.onUpdate = done, setTimeout(done, 1500)); } else if (!isShot) window.__ready = true;

// Live STATUS line (public/status.txt), refreshed every 2 s.
const st = document.getElementById('status');
async function poll() {
  try { st.textContent = (await (await fetch('/status.txt?' + Date.now())).text()).trim(); } catch {}
  setTimeout(poll, 2000);
}
if (!q.has('snap') && !q.has('embed')) poll(); else st.remove();

// View buttons
const nav = document.getElementById('views');
if (q.has('snap') || q.has('embed')) nav.remove();
else for (const k of Object.keys(VIEWS)) {
  const a = document.createElement('a');
  a.href = '?view=' + k + (spin ? '&spin=1' : '') + (wide ? '&wide=1' : '');
  a.textContent = k;
  if (q.get('view') === k) a.className = 'on';
  nav.append(a);
}
const sp = document.createElement('a');
sp.href = '?view=' + (q.get('view') || 'full') + (spin ? '' : '&spin=1') + (wide ? '&wide=1' : '');
sp.textContent = spin ? 'stop spin' : 'spin';
nav?.append(sp);
const wd = document.createElement('a');
wd.href = '?view=' + (q.get('view') || 'full') + (spin ? '&spin=1' : '') + (wide ? '' : '&wide=1');
wd.textContent = wide ? 'reel frame 9:16' : 'big view';
nav?.append(wd);
