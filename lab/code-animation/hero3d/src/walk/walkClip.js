// The walk view: one baked gait cycle (tools/mocap/walk-bake.mjs) repeated, on a treadmill. He stays over the origin, the ground runs under
// him, so the camera follows by standing still and the loop closes when the marks have moved a whole number of tiles.
// ?angle=side|q34|front. Pure function of time; the ground moves in onSeek, after the player's twos snap, so on twos the whole picture holds.
import * as THREE from 'three';
import data from './walk.json';
import { COLORS } from '../spec.js';

const FPS = data.fps, N = data.N, CYCLES = 8, FRAMES = N * CYCLES, DUR = FRAMES / FPS;
const RELAXED = { relaxed: 1 };
const ANGLES = {
  side: { pos: [5.6, 1.0, 0], target: [0, 0.9, 0] },
  q34: { pos: [3.7, 1.15, 4.3], target: [0, 0.9, 0] },
  front: { pos: [0, 1.05, 5.6], target: [0, 0.9, 0] },
};

const arm = (r) => ({ Fu: new THREE.Quaternion(r[0], r[1], r[2], r[3]), theta: r[4], twist: r[5], wrist: new THREE.Quaternion(r[6], r[7], r[8], r[9]), hand: RELAXED, swing: null });
const lerpRow = (a, b, u) => a.map((x, i) => x + (b[i] - x) * u);

function pose(i, u) { // frame in the cycle, fraction to the next: the hair bake samples between frames
  const j = (i + 1) % N;
  const b = lerpRow(data.body[i], data.body[j], u), p = lerpRow(data.pelvis[i], data.pelvis[j], u);
  const mk = (k) => {
    const r = data.legs[k][i];
    return { ankle: new THREE.Vector3(r[0], r[1], r[2]), roll: r[3], toe: r[4], lag: r[5], stance: r[6] };
  };
  return {
    root: { pos: new THREE.Vector3(p[0], p[1], p[2]), quat: new THREE.Quaternion(p[3], p[4], p[5], p[6]).normalize() },
    legs: { L: mk('L'), R: mk('R') }, arms: { L: arm(data.arms.L[i]), R: arm(data.arms.R[i]) },
    spineYaw: b[0], spinePitch: b[1], spineRoll: b[2], yaw: b[3], pitch: b[4], roll: b[5], breath: 0.4, gazeX: 0, gazeY: 0.05, open: 1, arc: 0, cell: 'relaxed', brow: 0, browBend: 0, ha: 0, shrug: 0,
  };
}

const BLINKS = [31, 95, 131, 190];
const BLINK_SHAPE = [0.62, 0.22, 0, 0, 0.34, 0.72, 0.93];
function poseAt(t) {
  t = ((t % DUR) + DUR) % DUR;
  const x = t * FPS, f = Math.floor(x + 1e-6), p = pose(f % N, x - f);
  for (const b of BLINKS) { const k = f - b; if (k >= 0 && k < BLINK_SHAPE.length) p.open = BLINK_SHAPE[k]; }
  return p;
}

/** One cycle, for clothBake: every pose appears once there. */
export const WALK_CYCLE = { FPS, FRAMES: N, DUR: N / FPS, poseAt };

function drawTile(px) {
  const c = document.createElement('canvas');
  c.width = c.height = px;
  const g = c.getContext('2d');
  g.fillStyle = '#d9c9a8'; g.fillRect(0, 0, px, px);
  g.strokeStyle = '#b9a785'; g.lineWidth = px / 170; g.strokeRect(0, 0, px, px); // the tile's joint
  g.lineWidth = px / 256; g.lineCap = 'round';
  let s = 7;
  const rnd = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  for (let i = 0; i < 22; i++) { // scuffs: small marks are what show the ground passing
    const x = rnd() * px, y = rnd() * px, a = rnd() * 6.28, l = px * (0.015 + rnd() * 0.05);
    g.strokeStyle = rnd() > 0.5 ? '#c6b593' : '#e6d8bb';
    g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke();
  }
  return c;
}

export function makeWalkClip(query, { scene, camera, renderer, shadow }) {
  const angle = ANGLES[query.get('angle')] ? query.get('angle') : 'q34';
  const A = ANGLES[angle];
  camera.position.set(...A.pos);
  camera.lookAt(...A.target);
  scene.background = new THREE.Color(COLORS.bg);

  const tile = data.stride; // one tile per cycle: the marks are back in place every cycle, and the loop has no seam
  const tex = new THREE.CanvasTexture(drawTile(1024));
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = renderer.capabilities.getMaxAnisotropy();
  const SIZE = tile * 40;
  tex.repeat.set(40, 40);
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(SIZE, SIZE), new THREE.MeshBasicMaterial({ map: tex }));
  ground.rotation.x = -Math.PI / 2;
  ground.position.y = -0.002;
  ground.name = 'walkGround';
  scene.add(ground);
  if (shadow) { shadow.scale.set(1.3, 0.9, 1); shadow.position.y = 0.001; }

  let groundZ = 0;
  function onSeek(t) {
    groundZ = -(data.v * t) % tile;
    ground.position.z = groundZ;
  }
  window.__walk = {
    v: data.v, N, FPS, stride: data.stride,
    table: data.legs,
    sole(k) { // world position of the heel and ball on the sole of foot k, for the slide check
      const roll = scene.getObjectByName('footRoll' + k);
      roll.updateWorldMatrix(true, false);
      return { heel: new THREE.Vector3(0, -0.08, -0.08).applyMatrix4(roll.matrixWorld).toArray(), ball: new THREE.Vector3(0, -0.08, 0.122).applyMatrix4(roll.matrixWorld).toArray() };
    },
  };

  function onUi(ui) {
    for (const a of ['side', 'q34', 'front']) {
      const q = new URLSearchParams(query); q.set('angle', a);
      const l = document.createElement('a');
      l.href = '?' + q; l.textContent = a === 'q34' ? 'three-quarter' : a;
      if (a === angle) l.style.fontWeight = 'bold';
      ui.append(l);
    }
  }
  return { FPS, DUR, FRAMES, poseAt, buttons: [], onSeek, onUi };
}
