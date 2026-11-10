// The anime-walk shot (?shot=anime-walk): the hero walks down a lane in 3/4 view, finished as TV anime. Landscape 16:9, walk only.
// - Drawings, not frames: the baked cycle (tools/mocap/walk-bake-anime.mjs) has M samples; SHOT.timings picks which samples are
//   drawn and how long each is held (twos, threes). Pose AND his place in the world come from the drawing's sample, so a held
//   drawing stays locked to the ground and the planted foot stays on its spot whatever samples are picked.
// - Camera (pan, push) on ones. It never translates, so the painted plate, a plane far away, moves exactly as the world does.
// - ?old=1 plays the walk this replaced (CMU 35_02, src/walk/walk.json) the old way, for the compare page.
// - ?actor=unitychan puts the benchmark character on the same path, camera and plate (study only, see refs/LICENCES.md).
import * as THREE from 'three';
import newData from '../walk/walkAnime.json';
import oldData from '../walk/walk.json';
import { buildRig } from '../anim/rig.js';
import { updateToon, setLightDir } from '../toon.js';
import { SHOT as S } from './shotSpec.js';
import { makePost } from './post.js';
import { makeHairKeys } from './hairKeys.js';

const FPS = 24;
const FRAMES = S.walkFrames, DUR = FRAMES / FPS;
const D2R = Math.PI / 180;

const arm = (r, hand) => ({ Fu: new THREE.Quaternion(r[0], r[1], r[2], r[3]), theta: r[4], twist: r[5], wrist: new THREE.Quaternion(r[6], r[7], r[8], r[9]), hand, swing: null });
function poseFrom(data, i, hand, act) {
  const b = data.body[i], p = data.pelvis[i];
  const mk = (k) => { const r = data.legs[k][i]; return { ankle: new THREE.Vector3(r[0], r[1], r[2]), roll: r[3], toe: r[4], lag: r[5], stance: r[6] }; };
  return {
    root: { pos: new THREE.Vector3(p[0], p[1], p[2]), quat: new THREE.Quaternion(p[3], p[4], p[5], p[6]).normalize() },
    legs: { L: mk('L'), R: mk('R') }, arms: { L: arm(data.arms.L[i], hand), R: arm(data.arms.R[i], hand) },
    spineYaw: b[0], spinePitch: b[1] + act.lean, spineRoll: b[2], yaw: b[3] + act.headYaw, pitch: b[4] + act.headPitch, roll: b[5],
    breath: 0.4, gazeX: S.gazeX, gazeY: 0.04, open: 1, arc: 0, cell: 'relaxed', brow: S.brow, browBend: S.browBend, ha: 0, shrug: 0,
  };
}

/** The walk as a list of drawings over one cycle: samples (rising, may run past M), frames each is held, metres per sample. */
function newWalk(timing) {
  const d = newData, M = d.M, T = S.timings[timing] || S.timings[S.timing];
  const steps = [d.keys.R, d.keys.L]; // the cycle is drawn from the right heel strike
  const samples = [];
  let base = steps[0].strike;
  steps.forEach((k, si) => {
    const n = T.perStep[si], span = k.span;
    const u = Array.from({ length: n }, (_, j) => j / n);
    // keys before even in-betweens: the drawing nearest to the down and passing poses becomes that pose exactly
    for (const key of [k.down, k.pass]) {
      const ku = (((key - k.strike) % M) + M) % M / span;
      let best = 1; for (let j = 1; j < n; j++) if (Math.abs(u[j] - ku) < Math.abs(u[best] - ku)) best = j;
      if (Math.abs(u[best] - ku) < 0.3 / n) u[best] = ku; // only when it is close: uneven gaps between drawings read as a hitch
    }
    u.sort((a, b) => a - b);
    for (const x of u) samples.push(base + Math.round(x * span));
    base += span;
  });
  return { name: timing, M, stride: d.stride, samples, hold: T.hold, pose: (i) => poseFrom(d, ((i % M) + M) % M, S.hand, S), data: d, legs: d.legs };
}
function oldWalk() { // as it was: every second frame of the 28 frame CMU cycle, relaxed hands, the old lean
  const d = oldData, M = d.N;
  return { name: 'old', M, stride: d.v * M / d.fps, samples: Array.from({ length: M / 2 }, (_, j) => j * 2), hold: 2, pose: (i) => poseFrom(d, ((i % M) + M) % M, { relaxed: 1 }, { lean: 1.5, headYaw: 0, headPitch: -2 }), data: d, legs: d.legs };
}

export function setupAnimeWalk({ hero, scene, camera, renderer, query }) {
  const snap = query.has('snap') || query.has('embed');
  const layout = query.get('layout') === '1'; // grey guide for painting the plate
  const noPost = query.get('nofinish') === '1';
  const plain = query.get('plain') === '1'; // flat grey ground instead of the plate: for reading the motion
  const actorName = query.get('actor');
  const walk = query.get('old') === '1' ? oldWalk() : newWalk(query.get('timing') || S.timing);
  const nD = walk.samples.length, cycleFrames = nD * walk.hold, ds = walk.stride / walk.M, vAvg = walk.stride / (cycleFrames / FPS);
  camera.aspect = S.w / S.h;
  scene.background = null;
  for (const o of [...scene.children]) if (o !== hero) scene.remove(o); // the lab's oval shadow
  hero.rotation.y = 0;
  let shown = -1, loaded = 0, need = 1;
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
  let pace = vAvg, startZ = -pace * DUR * S.startShare; // the benchmark character sets her own pace when she loads
  const target = new THREE.Vector3();
  function setCamera(t, cam = camera) { // ones: follows his average pace, not the stepped drawings
    const u = Math.min(1, t / DUR);
    const z = startZ + pace * t + S.lead + (S.leadEnd - S.lead) * u; // he gains a little on the frame: the camera follows, it does not lock
    target.set(0, S.lookH + (S.lookHEnd - S.lookH) * u, z);
    cam.fov = S.fov + (S.fovEnd - S.fov) * (u * u * (3 - 2 * u) * 0.5 + u * 0.5);
    cam.lookAt(target);
    cam.updateProjectionMatrix();
    cam.updateMatrixWorld(true);
  }

  /** Drawing shown at shot frame f: its number since the start, its sample, and how far he has walked. */
  function drawingAt(f) {
    const D = Math.floor(f / walk.hold), cyc = Math.floor(D / nD), d = D - cyc * nD;
    const a = cyc * walk.M + walk.samples[d];
    return { D, sample: a, z: startZ + (a - walk.samples[0]) * ds };
  }
  const drawingNo = (D) => { const cyc = Math.floor(D / nD), d = D - cyc * nD; return cyc * walk.M + walk.samples[d]; };

  // ---- plate: a plane far behind everything, square on the camera's rest direction. Pure rotation and zoom, so it is exact.
  const bgScene = new THREE.Scene();
  const plateTex = new THREE.TextureLoader().load(S.plate + '?' + (S.plateRev || 0), () => { ready(); }, undefined, () => { ready(); });
  plateTex.colorSpace = THREE.SRGBColorSpace;
  plateTex.anisotropy = renderer.capabilities.getMaxAnisotropy();
  const PD = 100;
  const plateH = 2 * PD * Math.tan((S.plateFov * D2R) / 2), plateW = plateH * S.plateAspect;
  const plateGroup = new THREE.Group();
  const plate = new THREE.Mesh(new THREE.PlaneGeometry(plateW, plateH), new THREE.MeshBasicMaterial({ map: plateTex, depthTest: false, depthWrite: false }));
  plateGroup.add(plate);
  { // PLACEHOLDER padding for landscape: the plate mirrored to each side, darkened and labelled, until a 16:9 plate is painted
    const label = document.createElement('canvas'); label.width = 1024; label.height = 128;
    const g = label.getContext('2d'); g.fillStyle = 'rgba(0,0,0,0.55)'; g.fillRect(0, 0, 1024, 128);
    g.fillStyle = '#ffd24a'; g.font = 'bold 56px system-ui, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('PLACEHOLDER: mirrored plate edge', 512, 64);
    const labelTex = new THREE.CanvasTexture(label); labelTex.colorSpace = THREE.SRGBColorSpace;
    for (const sx of [-1, 0, 1]) for (const sy of [-1, 0, 1]) {
      if (!sx && !sy) continue;
      const m = new THREE.Mesh(new THREE.PlaneGeometry(plateW, plateH), new THREE.MeshBasicMaterial({ map: plateTex, color: 0x8f8f9c, depthTest: false, depthWrite: false, side: THREE.DoubleSide }));
      m.scale.set(sx ? -1 : 1, sy ? -1 : 1, 1); m.position.set(sx * plateW, sy * plateH, 0); plateGroup.add(m);
      if (!sx || sy) continue;
      const l = new THREE.Mesh(new THREE.PlaneGeometry(plateW * 0.5, plateW * 0.0625), new THREE.MeshBasicMaterial({ map: labelTex, transparent: true, depthTest: false, depthWrite: false }));
      l.position.set(sx * plateW * 0.8, plateH * 0.3, 0.1); l.renderOrder = 2; plateGroup.add(l);
    }
  }
  {
    const aim = new THREE.Vector3(0, S.plateLookH, S.plateLookZ).sub(camPos).normalize();
    plateGroup.position.copy(camPos).addScaledVector(aim, PD);
    plateGroup.lookAt(camPos);
  }
  bgScene.add(plateGroup);

  // layout guide (?layout=1) or a plain ground (?plain=1)
  if (layout || plain) {
    plateGroup.visible = false;
    bgScene.background = new THREE.Color(plain ? 0xd8d4cc : 0xbfd3e6);
    const g = new THREE.Mesh(new THREE.PlaneGeometry(60, 120), new THREE.MeshBasicMaterial({ color: plain ? 0xbdb8ae : 0x9a9a9a }));
    g.rotation.x = -Math.PI / 2; bgScene.add(g);
    const lineCol = plain ? 0xa9a399 : 0x777777;
    for (let x = -S.wallX; x <= 6; x += 1) { const l = new THREE.Mesh(new THREE.PlaneGeometry(0.03, 120), new THREE.MeshBasicMaterial({ color: lineCol })); l.rotation.x = -Math.PI / 2; l.position.set(x, 0.002, 0); bgScene.add(l); }
    for (let z = -40; z <= 40; z += 1) { const l = new THREE.Mesh(new THREE.PlaneGeometry(60, 0.03), new THREE.MeshBasicMaterial({ color: lineCol })); l.rotation.x = -Math.PI / 2; l.position.set(0, 0.002, z); bgScene.add(l); }
    if (layout) {
      const wall = new THREE.Mesh(new THREE.BoxGeometry(0.3, 2.0, 120), new THREE.MeshBasicMaterial({ color: 0xd9cdb8 })); wall.position.set(-S.wallX, 1.0, 0); bgScene.add(wall);
      const house = new THREE.Mesh(new THREE.BoxGeometry(6, 7, 120), new THREE.MeshBasicMaterial({ color: 0xe7dcc8 })); house.position.set(-S.wallX - 5, 3.5, 0); bgScene.add(house);
      for (let z = -14; z <= 14; z += 4) { const gate = new THREE.Mesh(new THREE.BoxGeometry(0.34, 2.1, 1.0), new THREE.MeshBasicMaterial({ color: 0x6d5a48 })); gate.position.set(-S.wallX, 1.05, z); bgScene.add(gate); }
      const pole = new THREE.Mesh(new THREE.BoxGeometry(0.08, 1.75, 0.08), new THREE.MeshBasicMaterial({ color: 0xff2222 })); pole.position.set(0, 0.875, 0); bgScene.add(pole);
    }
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

  // ---- the benchmark character (study only): same path, camera, plate and hold as ours; her own walk, never ours
  let other = null;
  if (actorName === 'unitychan') {
    need++;
    hero.visible = false;
    import('./refActor.js').then((m) => m.loadUnityChan(scene)).then((a) => { other = a; pace = a.v; startZ = -pace * DUR * S.startShare; ready(); }).catch((e) => { console.error('unitychan failed', e); ready(); });
  }
  const actor = () => (other ? other.group : hero);

  function ready() { loaded++; if (loaded >= need) { window.__ready = true; seek(shown < 0 ? 0 : shown / FPS); } }

  /** Renders frame floor(t * 24) of the shot. Pure: the same t gives the same picture. */
  function seek(t) {
    const f = Math.min(FRAMES - 1, Math.max(0, Math.floor((((t % DUR) + DUR) % DUR) * FPS + 1e-6)));
    shown = f;
    const dr = drawingAt(f);
    const pose = walk.pose(dr.sample);
    for (const b of S.blinkAt) { const k = Math.floor((f - b) / 2); if (k >= 0 && k < 3) pose.open = [0.3, 0, 0.45][k]; } // closing, closed, opening
    hero.position.set(0, 0, dr.z);
    rig.apply(pose);
    hairKeys.apply(pose.root.pos, walk.pose(drawingNo(dr.D - 1)).root.pos, walk.pose(drawingNo(dr.D - 2)).root.pos);
    if (other) other.seek(f, query.get('ones') === '1' ? 1 : walk.hold, startZ);
    setCamera(f / FPS);
    rig.finish(camera, pose);
    setLightDir(...S.light);
    updateToon(camera);
    // contact patches: strong when the sole is down, gone as it lifts
    for (const k of ['L', 'R']) {
      const m = contacts[k];
      if (other) { const p = other.foot(k); m.position.set(p.x, 0.001, p.z); m.material.opacity = Math.max(0, 1 - Math.max(0, p.y - other.footRest) / 0.07); continue; }
      footRoll[k].updateWorldMatrix(true, false);
      _v.set(0, -0.08, 0.02).applyMatrix4(footRoll[k].matrixWorld);
      const lift = Math.max(0, _v.y - 0.004);
      m.position.set(_v.x, 0.001, _v.z);
      m.material.opacity = Math.max(0, 1 - lift / 0.07);
    }
    post.render({
      bgScene, bgCamera: camera, frame: f, raw: noPost || layout,
      drawChar: () => { renderer.render(scene, camera); },
      drawShadow: () => {
        const a = actor();
        a.updateMatrix();
        a.matrixAutoUpdate = false;
        const keep = a.matrix.clone();
        a.matrix.premultiply(proj); a.matrixWorld.copy(a.matrix);
        for (const c of a.children) c.updateMatrixWorld(true);
        scene.overrideMaterial = shadowMat;
        renderer.render(scene, camera);
        scene.overrideMaterial = null;
        a.matrix.copy(keep); a.matrixAutoUpdate = true; a.updateMatrixWorld(true);
        renderer.autoClear = false; renderer.render(contactScene, camera); renderer.autoClear = true;
      },
      hideChar: layout,
    });
    return f;
  }
  const toPx = (s) => [(s.x * 0.5 + 0.5) * S.w, (1 - (s.y * 0.5 + 0.5)) * S.h];
  window.__seek = seek;
  window.__clip = { fps: FPS, dur: DUR, frames: FRAMES, walkFrames: FRAMES };
  window.__shot = {
    S, data: walk.data, walk: { name: walk.name, samples: walk.samples, hold: walk.hold, M: walk.M, stride: walk.stride, cycleFrames, v: vAvg },
    drawingAt,
    /** screen position (px, 1920x1080) and world position of the ball and heel points on the sole of foot k: the planted-feet check */
    sole(k) {
      footRoll[k].updateWorldMatrix(true, false);
      const out = {};
      for (const [n, z] of [['ball', 0.122], ['heel', -0.08]]) { const w = new THREE.Vector3(0, -0.08, z).applyMatrix4(footRoll[k].matrixWorld); out[n] = { world: w.toArray(), px: toPx(w.clone().project(camera)) }; }
      return out;
    },
    /** where a ground point lands on screen now (the plate's side of the same check) */
    ground(x, z) { return toPx(new THREE.Vector3(x, 0, z).project(camera)); },
    /** knee bend of leg k as the rig shows it now, degrees (0 = straight) */
    knee(k) {
      const P = (n) => new THREE.Vector3().setFromMatrixPosition(hero.getObjectByName(n + k).matrixWorld);
      hero.updateMatrixWorld(true);
      const h = P('thigh'), n = P('shin'), a = P('foot');
      return 180 - h.sub(n).angleTo(a.sub(n)) / D2R;
    },
    /** any world point on screen */
    point(x, y, z) { return toPx(new THREE.Vector3(x, y, z).project(camera)); },
    /** stance state of foot k in the drawing shown at frame f: 0 swing, 1 heel pivot, 2 flat, 3 ball pivot */
    stance(k, f) { return walk.legs[k][((drawingAt(f).sample % walk.M) + walk.M) % walk.M][6]; },
    /** the plate a landscape shot needs: angles the frame reaches over the whole shot, measured from the plate's centre line */
    plateNeed() {
      const c = new THREE.PerspectiveCamera(S.fov, S.w / S.h, 1, 200); c.position.copy(camPos);
      const inv = plateGroup.matrixWorld.clone().invert();
      let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9, ppd = 0;
      for (let f = 0; f < FRAMES; f++) {
        setCamera(f / FPS, c);
        ppd = Math.max(ppd, S.h / c.fov);
        for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) {
          const d = new THREE.Vector3(sx, sy, 0.5).unproject(c).sub(camPos).normalize();
          const p = camPos.clone().addScaledVector(d, 1).applyMatrix4(inv); // direction in plate space: plate faces +z toward the camera
          const q = p.sub(new THREE.Vector3(0, 0, PD)); // from the camera, in plate axes
          const ax = Math.atan2(q.x, -q.z) / D2R, ay = Math.atan2(q.y, -q.z) / D2R;
          x0 = Math.min(x0, ax); x1 = Math.max(x1, ax); y0 = Math.min(y0, ay); y1 = Math.max(y1, ay);
        }
      }
      setCamera(shown / FPS);
      return { left: x0, right: x1, down: y0, up: y1, pxPerDegAtTightest: ppd };
    },
    /** the layout guide as the plate sees it: a PNG data URL. Needs ?layout=1. fovV and aspect default to the current plate. */
    plateGuide(px = 1254, fovV = S.plateFov, aspect = S.plateAspect, yaw = 0, pitch = 0) {
      const c = new THREE.PerspectiveCamera(fovV, aspect, 1, 200);
      c.position.copy(camPos); c.lookAt(0, S.plateLookH, S.plateLookZ); c.rotateY(yaw * D2R); c.rotateX(pitch * D2R); c.updateMatrixWorld(true);
      renderer.setRenderTarget(null); renderer.setSize(px * aspect, px, false);
      renderer.render(bgScene, c);
      const url = renderer.domElement.toDataURL('image/png');
      renderer.setSize(S.w, S.h, false);
      return url;
    },
  };
  seek(0);
  if (snap) return { tick() {} };

  // ---- live controls
  const css = document.createElement('style');
  css.textContent = `#animui{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:center;width:min(900px,94vw)}
  #animui button{font:inherit;color:#111;background:#eaa81a;border:0;border-radius:4px;padding:3px 12px;cursor:pointer;min-width:48px}
  #animui input{flex:1;min-width:200px;accent-color:#eaa81a}#animui a{color:#eee}#animui a.on{color:#eaa81a;font-weight:bold}#animui span{font-variant-numeric:tabular-nums;min-width:86px;text-align:right}`;
  document.head.append(css);
  const ui = document.createElement('div');
  ui.id = 'animui';
  const cur = walk.name;
  const tl = (n, label) => `<a class="${cur === n ? 'on' : ''}" href="?shot=anime-walk&timing=${n}">${label}</a>`;
  ui.innerHTML = `<button id="pp">pause</button><button id="st">step</button><input id="sc" type="range" min="0" max="${FRAMES - 1}" step="1" value="0"><span id="tc"></span>`
    + tl('threes', 'threes') + tl('twos', 'twos') + tl('threes6', 'threes slow') + tl('twos6', 'twos fast')
    + `<a href="?shot=anime-walk&plain=1&nofinish=1">plain</a><a href="?shot=anime-walk&nofinish=1">no finish</a><a href="/compare.html">compare</a>`;
  document.getElementById('views').after(ui);
  const pp = ui.querySelector('#pp'), sc = ui.querySelector('#sc'), tc = ui.querySelector('#tc');
  let playing = true, clock0 = performance.now(), held = 0;
  const label = () => { sc.value = shown; tc.textContent = `f ${shown}  ${(shown / FPS).toFixed(2)} s`; };
  const setPlaying = (on) => { playing = on; pp.textContent = on ? 'pause' : 'play'; if (on) clock0 = performance.now() - held * 1000; };
  pp.onclick = () => setPlaying(!playing);
  ui.querySelector('#st').onclick = () => { setPlaying(false); held = ((shown + 1) % FRAMES) / FPS; seek(held); label(); };
  addEventListener('keydown', (e) => { if (e.code === 'Space') { e.preventDefault(); setPlaying(!playing); } });
  sc.oninput = () => { setPlaying(false); held = +sc.value / FPS; seek(held); label(); };
  return {
    tick() {
      if (!playing) return;
      held = ((performance.now() - clock0) / 1000) % DUR;
      const fr = Math.floor(held * FPS);
      if (fr !== shown) { seek(held); label(); }
    },
  };
}
