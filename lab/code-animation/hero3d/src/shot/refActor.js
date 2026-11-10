// The benchmark character for the compare page: Unity-chan and her own walk clip. STUDY ONLY (shots/anime-walk/refs/LICENCES.md):
// (c) Unity Technologies Japan/UCL. Her files stay in public/refwalk/unitychan/ (gitignored); never in a published render, and
// her walk is never put on our hero. Flat unlit textures here: this is for judging motion and silhouette, not her shader.
import * as THREE from 'three';
import { FBXLoader } from 'three/addons/loaders/FBXLoader.js';
import { TGALoader } from 'three/addons/loaders/TGALoader.js';

const DIR = '/refwalk/unitychan/';

export async function loadUnityChan(scene) {
  const loader = new FBXLoader();
  const [model, walkFbx] = await Promise.all([loader.loadAsync(DIR + 'unitychan.fbx'), loader.loadAsync(DIR + 'unitychan_WALK00_F.fbx')]);
  // the FBX names Maya texture slots three.js skips, so the maps are set here by material name
  const TEX = { face: 'face_00', eyebase: 'eyeline_00', eye_L1: 'eye_iris_L_00', eye_R1: 'eye_iris_R_00', eyeline: 'eyeline_00', hair: 'hair_01', body: 'body_01', skin1: 'skin_01' };
  const CUT = new Set(['eyebase', 'eye_L1', 'eye_R1', 'eyeline']);
  const tga = new TGALoader(), maps = {};
  await Promise.all([...new Set(Object.values(TEX))].map(async (n) => { const t = await tga.loadAsync(DIR + 'tex/' + n + '.tga'); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; maps[n] = t; }));
  const mats = new Map();
  model.traverse((o) => {
    if (!o.isMesh) return;
    o.frustumCulled = false;
    const conv = (m) => {
      if (!mats.has(m.name)) mats.set(m.name, TEX[m.name]
        ? new THREE.MeshBasicMaterial({ map: maps[TEX[m.name]], side: THREE.DoubleSide, alphaTest: CUT.has(m.name) ? 0.5 : 0, name: m.name })
        : new THREE.MeshBasicMaterial({ visible: false, name: m.name })); // cheek blush: a soft blend the flat pass cannot hold
      return mats.get(m.name);
    };
    o.material = Array.isArray(o.material) ? o.material.map(conv) : conv(o.material);
  });

  const group = new THREE.Group();
  group.name = 'unitychan';
  group.add(model);
  scene.add(group);
  model.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(model);
  if (box.max.y - box.min.y > 10) model.scale.multiplyScalar(0.01); // centimetres
  const clip = walkFbx.animations[0];
  const mixer = new THREE.AnimationMixer(model);
  mixer.clipAction(clip).play();
  const bones = {};
  model.traverse((o) => { if (/LeftFoot$/.test(o.name)) bones.L = bones.L || o; if (/RightFoot$/.test(o.name)) bones.R = bones.R || o; });
  const pos = (k) => { const v = new THREE.Vector3(); bones[k].updateWorldMatrix(true, false); return v.setFromMatrixPosition(bones[k].matrixWorld); };
  // her pace: how fast the planted (lower) foot runs backward under her, so she can be moved forward without sliding
  const N = 80, dt = clip.duration / N, rows = [];
  group.position.set(0, 0, 0);
  for (let i = 0; i < N; i++) { mixer.setTime(i * dt); rows.push({ L: pos('L'), R: pos('R') }); }
  const footRest = Math.min(...rows.flatMap((r) => [r.L.y, r.R.y]));
  const sp = [];
  for (let i = 0; i < N; i++) { const a = rows[i], b = rows[(i + 1) % N]; const k = a.L.y < a.R.y ? 'L' : 'R'; if (a[k].y - footRest < 0.02 && b[k].y - footRest < 0.02) sp.push(-(b[k].z - a[k].z) / dt); }
  sp.sort((x, y) => x - y);
  const v = sp.length ? sp[Math.floor(sp.length / 2)] : 1;
  const height = (box.max.y - box.min.y) * model.scale.y;
  console.log(`unitychan: clip ${clip.duration.toFixed(3)} s, pace ${v.toFixed(2)} m/s, height ${height.toFixed(2)} m`);
  return {
    group, v, dur: clip.duration, footRest,
    /** frame f of the shot, drawings held `hold` frames, started at world z = startZ */
    seek(f, hold, startZ) {
      const t = (f - (f % hold)) / 24;
      mixer.setTime(t);
      group.position.set(0, 0, startZ + v * t);
      group.updateMatrixWorld(true);
    },
    foot: pos,
  };
}
