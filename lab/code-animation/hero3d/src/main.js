import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { updateToon } from './toon.js';
import { COLORS, ANCHORS } from './spec.js';
import { buildHead } from './parts/head.js';
import { buildHair } from './parts/hair.js';
import { buildBody } from './parts/body.js';

const q = new URLSearchParams(location.search);
const wide = q.get('wide') === '1' && !q.has('snap'); // inspection mode: canvas fills the window
const W = 1080, Hpx = 1920; // 9:16 reel frame
const canvas = document.getElementById('c');
if (wide) document.body.classList.add('wide');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(wide ? Math.min(devicePixelRatio, 2) : 1);
renderer.setSize(W, Hpx, false);
renderer.outputColorSpace = THREE.SRGBColorSpace;

const scene = new THREE.Scene();
scene.background = new THREE.Color(COLORS.bg);
const camera = new THREE.PerspectiveCamera(24, W / Hpx, 0.05, 50);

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
  full: { pos: [0, 1.05, 5.2], target: [0, 0.88, 0] },
  front: { pos: [0, 1.05, 5.2], target: [0, 0.88, 0] },
  q34: { pos: [3.4, 1.15, 3.9], target: [0, 0.88, 0] },
  side: { pos: [5.2, 1.05, 0], target: [0, 0.88, 0] },
  back: { pos: [0, 1.15, -5.2], target: [0, 0.88, 0] },
  face: { pos: [0, 1.56, 1.6], target: [0, 1.54, 0] },
  faceq34: { pos: [1.05, 1.58, 1.22], target: [0, 1.54, 0] },
  faceside: { pos: [1.6, 1.56, 0], target: [0, 1.54, 0] },
  bust: { pos: [0, 1.45, 2.0], target: [0, 1.35, 0] },
};
const view = VIEWS[q.get('view')] || VIEWS.full;
camera.position.set(...view.pos);
const controls = new OrbitControls(camera, canvas);
controls.target.set(...view.target);
controls.enableDamping = true;
// Keep the camera across Vite's auto-reloads (each saved file reloads the page). Per tab, per view; never in snaps.
const camKey = 'hero3d-cam:' + location.search;
if (!q.has('snap')) {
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

const spin = q.get('spin') === '1';
const clock = new THREE.Clock();
function frame() {
  const t = clock.getElapsedTime();
  if (spin) hero.rotation.y = t * 0.6;
  controls.update();
  updateToon(camera);
  renderer.render(scene, camera);
  requestAnimationFrame(frame);
}
frame();
window.__ready = true;

// Live STATUS line (public/status.txt), refreshed every 2 s.
const st = document.getElementById('status');
async function poll() {
  try { st.textContent = (await (await fetch('/status.txt?' + Date.now())).text()).trim(); } catch {}
  setTimeout(poll, 2000);
}
if (!q.has('snap')) poll(); else st.remove();

// View buttons
const nav = document.getElementById('views');
if (q.has('snap')) nav.remove();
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
