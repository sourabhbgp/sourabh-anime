// The anime-walk shot (?shot=anime-walk): the hero walks down a lane in 3/4 view, finished as TV anime, then a cut to a drawn close-up.
// - Character on twos (12 drawings a second): pose AND his place in the world come from the snapped time, so a held drawing stays
//   locked to the ground. Camera (pan, push) on ones. The camera never translates, so the painted plate, a plane far away, moves
//   exactly as the world does and planted feet stay planted on it.
// - Finish: plate, cast and contact shadow in a colour picked from the plate, the toon hero, a rim on the light side, grade,
//   diffusion, grain. All in this page, so the live view is the render.
import * as THREE from 'three';
import data from '../walk/walkAnime.json';
import { buildRig } from '../anim/rig.js';
import { updateToon, setLightDir } from '../toon.js';
import { SHOT as S } from './shotSpec.js';
import { makePost } from './post.js';
import { makeHairKeys } from './hairKeys.js';

const FPS = 24, N = data.N;
const WALK_FRAMES = S.walkFrames, CU_FRAMES = S.closeFrames, FRAMES = WALK_FRAMES + CU_FRAMES, DUR = FRAMES / FPS;
const RELAXED = { relaxed: 1 };
const D2R = Math.PI / 180;

const arm = (r) => ({ Fu: new THREE.Quaternion(r[0], r[1], r[2], r[3]), theta: r[4], twist: r[5], wrist: new THREE.Quaternion(r[6], r[7], r[8], r[9]), hand: RELAXED, swing: null });

/** Pose of drawing frame i of the cycle. No blending between frames: a drawing is a key. */
function cyclePose(i) {
  i = ((i % N) + N) % N;
  const b = data.body[i], p = data.pelvis[i];
  const mk = (k) => { const r = data.legs[k][i]; return { ankle: new THREE.Vector3(r[0], r[1], r[2]), roll: r[3], toe: r[4], lag: r[5], stance: r[6] }; };
  return {
    root: { pos: new THREE.Vector3(p[0], p[1], p[2]), quat: new THREE.Quaternion(p[3], p[4], p[5], p[6]).normalize() },
    legs: { L: mk('L'), R: mk('R') }, arms: { L: arm(data.arms.L[i]), R: arm(data.arms.R[i]) },
    spineYaw: b[0], spinePitch: b[1] + S.lean, spineRoll: b[2], yaw: b[3] + S.headYaw, pitch: b[4] + S.headPitch, roll: b[5],
    breath: 0.4, gazeX: S.gazeX, gazeY: 0.04, open: 1, arc: 0, cell: 'relaxed', brow: S.brow, browBend: S.browBend, ha: 0, shrug: 0,
  };
}
const BLINK = { at: S.blinkAt, shape: [0.3, 0, 0.45] }; // on twos: closing, closed, opening

export function setupAnimeWalk({ hero, scene, camera, renderer, query }) {
  const snap = query.has('snap');
  const layout = query.get('layout') === '1'; // grey guide for painting the plate
  const noPost = query.get('raw') === '1';
  const compare = query.get('compare');
  scene.background = null;
  for (const o of [...scene.children]) if (o !== hero) scene.remove(o); // the lab's oval shadow
  hero.rotation.y = 0;
  let shown = -1, loaded = 0;
  const rig = buildRig(hero, { arms: true, legs: true });
  const hairKeys = makeHairKeys(rig);

  // ---- flat finish: no soft side gradients on limbs, one hard cel edge
  hero.traverse((o) => {
    const u = o.material?.userData?.uniforms;
    if (u) { if (!u.uIsFace?.value) u.uSoft.value = 0.006; u.uSide.value = 0; }
  });

  // ---- world: he walks along +z through the origin. The camera stands far back on a long lens, 3/4 to his path.
  const camPos = new THREE.Vector3(S.camDist * Math.sin(S.camAz * D2R), S.camH, S.camDist * Math.cos(S.camAz * D2R));
  camera.position.copy(camPos);
  camera.near = 1; camera.far = 200;
  const startZ = -S.v() * (WALK_FRAMES / FPS) * S.startShare;
  const heroAt = (t) => startZ + data.v * t;
  const target = new THREE.Vector3();
  function setCamera(t) { // ones
    const u = Math.min(1, t / (WALK_FRAMES / FPS));
    const z = heroAt(t) + S.lead + (S.leadEnd - S.lead) * u; // he gains a little on the frame: the camera follows, it does not lock
    target.set(0, S.lookH + (S.lookHEnd - S.lookH) * u, z);
    camera.fov = S.fov + (S.fovEnd - S.fov) * (u * u * (3 - 2 * u) * 0.5 + u * 0.5);
    camera.lookAt(target);
    camera.updateProjectionMatrix();
    camera.updateMatrixWorld(true);
  }

  // ---- plate: a plane far behind everything, square on the camera's rest direction. Pure rotation and zoom, so it is exact.
  const bgScene = new THREE.Scene();
  const plateTex = new THREE.TextureLoader().load(S.plate + '?' + (S.plateRev || 0), () => { ready(); }, undefined, () => { ready(); });
  plateTex.colorSpace = THREE.SRGBColorSpace;
  plateTex.anisotropy = renderer.capabilities.getMaxAnisotropy();
  const PD = 100;
  const plateH = 2 * PD * Math.tan((S.plateFov * D2R) / 2);
  const plate = new THREE.Mesh(new THREE.PlaneGeometry(plateH * S.plateAspect, plateH), new THREE.MeshBasicMaterial({ map: plateTex, depthTest: false, depthWrite: false }));
  {
    const aim = new THREE.Vector3(0, S.plateLookH, S.plateLookZ).sub(camPos).normalize();
    plate.position.copy(camPos).addScaledVector(aim, PD);
    plate.lookAt(camPos);
  }
  bgScene.add(plate);

  // layout guide (only with ?layout=1): ground, lane lines, the far wall, a pole of his height
  if (layout) {
    plate.visible = false;
    bgScene.background = new THREE.Color(0xbfd3e6);
    const g = new THREE.Mesh(new THREE.PlaneGeometry(60, 120), new THREE.MeshBasicMaterial({ color: 0x9a9a9a }));
    g.rotation.x = -Math.PI / 2; bgScene.add(g);
    for (let x = -S.wallX; x <= 6; x += 1) { const l = new THREE.Mesh(new THREE.PlaneGeometry(0.03, 120), new THREE.MeshBasicMaterial({ color: 0x777777 })); l.rotation.x = -Math.PI / 2; l.position.set(x, 0.002, 0); bgScene.add(l); }
    for (let z = -40; z <= 40; z += 1) { const l = new THREE.Mesh(new THREE.PlaneGeometry(60, 0.03), new THREE.MeshBasicMaterial({ color: 0x777777 })); l.rotation.x = -Math.PI / 2; l.position.set(0, 0.002, z); bgScene.add(l); }
    const wall = new THREE.Mesh(new THREE.BoxGeometry(0.3, 2.0, 120), new THREE.MeshBasicMaterial({ color: 0xd9cdb8 })); wall.position.set(-S.wallX, 1.0, 0); bgScene.add(wall);
    const house = new THREE.Mesh(new THREE.BoxGeometry(6, 7, 120), new THREE.MeshBasicMaterial({ color: 0xe7dcc8 })); house.position.set(-S.wallX - 5, 3.5, 0); bgScene.add(house);
    for (let z = -14; z <= 14; z += 4) { const gate = new THREE.Mesh(new THREE.BoxGeometry(0.34, 2.1, 1.0), new THREE.MeshBasicMaterial({ color: 0x6d5a48 })); gate.position.set(-S.wallX, 1.05, z); bgScene.add(gate); }
    const pole = new THREE.Mesh(new THREE.BoxGeometry(0.08, 1.75, 0.08), new THREE.MeshBasicMaterial({ color: 0xff2222 })); pole.position.set(0, 0.875, 0); bgScene.add(pole);
  }

  // ---- close-up after the cut: an approved drawn face, slow push, through the same finish
  const cuScene = new THREE.Scene();
  const cuCam = new THREE.OrthographicCamera(-0.5, 0.5, 0.5, -0.5, 0, 1);
  const cuTex = new THREE.TextureLoader().load(S.closeup.src, () => { ready(); }, undefined, () => { ready(); });
  cuTex.colorSpace = THREE.SRGBColorSpace;
  const cuQuad = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: cuTex, depthTest: false }));
  cuScene.add(cuQuad);
  function setCloseup(u) { // u 0..1 over the close-up, on ones
    const c = S.closeup, img = cuTex.image; if (!img) return;
    const zoom = c.zoom + (c.zoomEnd - c.zoom) * u;
    // frame is 9:16; the image is cropped to cover it around (cx, cy) in image fractions
    const fa = 9 / 16, ia = img.width / img.height;
    const h = (ia > fa ? 1 : ia / fa) * zoom, w = h * (ia / fa);
    cuQuad.scale.set(w, h, 1);
    const cx = c.cx + (c.cxEnd - c.cx) * u, cy = c.cy + (c.cyEnd - c.cy) * u;
    cuQuad.position.set((0.5 - cx) * w, (cy - 0.5) * h, -0.5);
  }

  // ---- shadows: his flattened silhouette on the ground along the light, plus a tight contact patch under each foot
  const shadowMat = new THREE.MeshBasicMaterial({ color: 0xffffff });
  const L = new THREE.Vector3(...S.light).normalize();
  const proj = new THREE.Matrix4().set(1, -L.x / L.y, 0, 0, 0, 0, 0, 0.004, 0, -L.z / L.y, 1, 0, 0, 0, 0, 1);
  const contactScene = new THREE.Scene();
  const blob = () => {
    const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d');
    const gr = g.createRadialGradient(64, 64, 6, 64, 64, 62); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.55, 'rgba(255,255,255,0.75)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
    return new THREE.CanvasTexture(c);
  };
  const blobTex = blob();
  const contacts = { L: null, R: null };
  for (const k of ['L', 'R']) {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(0.19, 0.36), new THREE.MeshBasicMaterial({ map: blobTex, transparent: true, depthTest: false, blending: THREE.AdditiveBlending }));
    m.rotation.x = -Math.PI / 2; contactScene.add(m); contacts[k] = m;
  }
  const footRoll = { L: hero.getObjectByName('footRollL'), R: hero.getObjectByName('footRollR') };
  const _v = new THREE.Vector3();

  const post = makePost(renderer, S);
  if (typeof window !== 'undefined') window.__post = post;

  function ready() { loaded++; if (loaded >= 2) { window.__ready = true; seek(shown < 0 ? 0 : shown / FPS); } }

  /** Renders frame floor(t * 24) of the shot. Pure: the same t gives the same picture. */
  function seek(t) {
    const f = Math.min(FRAMES - 1, Math.max(0, Math.floor((((t % DUR) + DUR) % DUR) * FPS + 1e-6)));
    shown = f;
    if (f >= WALK_FRAMES && !layout) {
      setCloseup((f - WALK_FRAMES) / Math.max(1, CU_FRAMES - 1));
      post.render({ bgScene: cuScene, bgCamera: cuCam, frame: f, closeup: true });
      return f;
    }
    const fd = f - (f % 2), td = fd / FPS; // the drawing: twos
    const pose = cyclePose(fd + S.phase);
    for (const b of BLINK.at) { const k = (fd - b) / 2; if (k >= 0 && k < BLINK.shape.length && Number.isInteger(k)) pose.open = BLINK.shape[k]; }
    hero.position.set(0, 0, heroAt(td));
    rig.apply(pose);
    hairKeys.apply(fd, (i) => cyclePose(i + S.phase));
    setCamera(f / FPS);
    rig.finish(camera, pose);
    setLightDir(...S.light);
    updateToon(camera);
    // contact patches: strong when the sole is down, gone as it lifts
    for (const k of ['L', 'R']) {
      footRoll[k].updateWorldMatrix(true, false);
      _v.set(0, -0.08, 0.02).applyMatrix4(footRoll[k].matrixWorld);
      const lift = Math.max(0, _v.y - 0.004);
      const m = contacts[k];
      m.position.set(_v.x, 0.001, _v.z);
      m.material.opacity = Math.max(0, 1 - lift / 0.07);
    }
    post.render({
      bgScene, bgCamera: camera, frame: f, raw: noPost || layout,
      drawChar: () => { renderer.render(scene, camera); },
      drawShadow: () => {
        hero.matrixAutoUpdate = false;
        const keep = hero.matrix.clone();
        hero.matrix.premultiply(proj); hero.matrixWorld.copy(hero.matrix);
        for (const c of hero.children) c.updateMatrixWorld(true);
        scene.overrideMaterial = shadowMat;
        renderer.render(scene, camera);
        scene.overrideMaterial = null;
        hero.matrix.copy(keep); hero.matrixAutoUpdate = true; hero.updateMatrixWorld(true);
        renderer.autoClear = false; renderer.render(contactScene, camera); renderer.autoClear = true;
      },
      hideChar: layout,
    });
    return f;
  }
  window.__seek = seek;
  window.__clip = { fps: FPS, dur: DUR, frames: FRAMES, walkFrames: WALK_FRAMES };
  window.__shot = {
    S, data,
    /** screen position (px, 1080x1920) of a point on the sole of foot k, and its world position: the planted-feet check */
    sole(k) {
      footRoll[k].updateWorldMatrix(true, false);
      const w = new THREE.Vector3(0, -0.08, 0.122).applyMatrix4(footRoll[k].matrixWorld);
      const s = w.clone().project(camera);
      return { world: w.toArray(), px: [(s.x * 0.5 + 0.5) * 1080, (1 - (s.y * 0.5 + 0.5)) * 1920] };
    },
    /** where a ground point lands on screen now (the plate's side of the same check) */
    ground(x, z) { const s = new THREE.Vector3(x, 0, z).project(camera); return [(s.x * 0.5 + 0.5) * 1080, (1 - (s.y * 0.5 + 0.5)) * 1920]; },
    /** the layout guide as the plate sees it (square): a PNG data URL. Needs ?layout=1. */
    plateGuide(px = 1254) {
      const c = new THREE.PerspectiveCamera(S.plateFov, S.plateAspect, 1, 200);
      c.position.copy(camPos); c.lookAt(0, S.plateLookH, S.plateLookZ); c.updateMatrixWorld(true);
      renderer.setRenderTarget(null); renderer.setSize(px * S.plateAspect, px, false);
      renderer.render(bgScene, c);
      const url = renderer.domElement.toDataURL('image/png');
      renderer.setSize(1080, 1920, false);
      return url;
    },
    stance(k, f) { const fd = f - (f % 2); return data.legs[k][(((fd + S.phase) % N) + N) % N][6]; },
  };
  seek(0);
  if (snap) return { tick() {} };

  // ---- live controls
  const css = document.createElement('style');
  css.textContent = `#animui{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:center;width:min(720px,94vw)}
  #animui button{font:inherit;color:#111;background:#eaa81a;border:0;border-radius:4px;padding:3px 12px;cursor:pointer;min-width:48px}
  #animui input{flex:1;min-width:200px;accent-color:#eaa81a}#animui a{color:#eee}#animui span{font-variant-numeric:tabular-nums;min-width:86px;text-align:right}
  canvas{height:calc(100vh - 176px)}`;
  document.head.append(css);
  const ui = document.createElement('div');
  ui.id = 'animui';
  ui.innerHTML = `<button id="pp">pause</button><button id="st">step</button><input id="sc" type="range" min="0" max="${FRAMES - 1}" step="1" value="0"><span id="tc"></span><a href="?shot=anime-walk">shot</a><a href="?shot=anime-walk&raw=1">no finish</a><a href="?shot=anime-walk-compare">compare</a>`;
  document.getElementById('views').after(ui);
  const pp = ui.querySelector('#pp'), sc = ui.querySelector('#sc'), tc = ui.querySelector('#tc');
  let playing = true, clock0 = performance.now(), held = 0;
  const label = () => { sc.value = shown; tc.textContent = `f ${shown}  ${(shown / FPS).toFixed(2)} s`; };
  const setPlaying = (on) => { playing = on; pp.textContent = on ? 'pause' : 'play'; if (on) clock0 = performance.now() - held * 1000; };
  pp.onclick = () => setPlaying(!playing);
  ui.querySelector('#st').onclick = () => { setPlaying(false); held = ((shown + 1) % FRAMES) / FPS; seek(held); label(); };
  addEventListener('keydown', (e) => { if (e.code === 'Space') { e.preventDefault(); setPlaying(!playing); } });
  sc.oninput = () => { setPlaying(false); held = +sc.value / FPS; seek(held); label(); };
  void compare;
  return {
    tick() {
      if (!playing) return;
      held = ((performance.now() - clock0) / 1000) % DUR;
      const fr = Math.floor(held * FPS);
      if (fr !== shown) { seek(held); label(); }
    },
  };
}
