// OWNER: hair agent. Anime hair from separate swept clumps over a scalp cap.
// Structure (Phase 2 sways these):
//   hair (Group, origin at ANCHORS.headCenter: parent it to the head's headLocal group)
//     hair_cap (Mesh): black scalp under the clumps, sunk inside the skull below the hairline
//     <clump name> (Group, origin = clump root on the scalp, userData.tip = tip in pivot space)
//        <name>:mesh (toon, proxy normals) -> ink shell (true normals), <name>:shineN (flat band piece)
// Techniques adapted from public sources (see notes/hair.md for links):
//   proxy ("spherized") normals for clean cel shadows on hair: the normal-transfer trick used in
//   anime 3D (Guilty Gear Xrd GDC 2015, BNPR "Abnormal" normal sphering); the head agent uses it too.
//   shine band: an "angel ring" (Unity Toon Shader / MToon idea) built as geometry on the clumps.
import * as THREE from 'three';
import { toon, flat, outline } from '../toon.js';
import { ANCHORS, COLORS, LINE } from '../spec.js';
import { sdfHead, projectFromCentre } from './head/sdf.js';
import { Shell, clumpGeometry } from './hair/clump.js';
import { buildShineBand } from './hair/shine.js';
import { SHELL, CLUMPS, SHINE_BAND, hairOffset, hairlineY } from './hair/layout.js';
import { makeSprings } from './hair/spring.js';

const HC = ANCHORS.headCenter;

// Cap: a star-shaped sphere projected on the hair surface; below the hairline it sinks under the skin.
function capGeometry(shell) {
  // anim view: finer mesh, or the cap's edge against the skin shows as stairs on the forehead once the head turns
  const fine = typeof location !== 'undefined' && /view=(anim|hands)/.test(location.search);
  const g = fine ? new THREE.SphereGeometry(1, 288, 216) : new THREE.SphereGeometry(1, 128, 96);
  const p = g.attributes.position;
  const v = new THREE.Vector3();
  const cl = [shell.c.x - HC[0], shell.c.y - HC[1], shell.c.z - HC[2]];
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i).normalize();
    const d = [v.x, v.y, v.z];
    const skin = projectFromCentre(sdfHead, cl, d);
    const hairS = projectFromCentre(shell.f, cl, d);
    const az = Math.atan2(v.x, v.z) * 180 / Math.PI;
    const wy = hairS[1] + HC[1];
    const k = THREE.MathUtils.smoothstep(wy, hairlineY(az) - 0.014, hairlineY(az) + 0.004);
    // lit cap sits just under the clump roots; below the hairline 4 mm inside the skin
    const rs = Math.hypot(skin[0] - cl[0], skin[1] - cl[1], skin[2] - cl[2]) - 0.004;
    const rh = Math.hypot(hairS[0] - cl[0], hairS[1] - cl[1], hairS[2] - cl[2]) - 0.002;
    const r = rs + (rh - rs) * k;
    p.setXYZ(i, d[0] * r, d[1] * r, d[2] * r);
  }
  g.deleteAttribute('uv');
  g.computeVertexNormals();
  return g;
}

// Proxy normals: blend each vertex normal toward the hair surface normal so the cel shadow reads as
// one big clean shape over the whole head, not a blotch per clump. amount 0 = true, 1 = proxy.
function proxyNormals(geo, shell, rootWorld, amount) {
  const out = geo.clone();
  const p = out.attributes.position, n = out.attributes.normal;
  const v = new THREE.Vector3(), nn = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i).add(rootWorld);
    const sn = v.clone().sub(shell.c).normalize(); // centre-out direction: smooth, like a sphere proxy
    nn.fromBufferAttribute(n, i).lerp(sn, amount).normalize();
    n.setXYZ(i, nn.x, nn.y, nn.z);
  }
  return out;
}

export function buildHair() {
  const hair = new THREE.Group();
  hair.name = 'hair';
  const hc = new THREE.Vector3(...HC);
  hair.position.copy(hc);

  const shell = new Shell(SHELL.center, hairOffset);
  const mat = toon(COLORS.hair, { threshold: 0.1 });
  const shineMat = flat(COLORS.hairShine, { side: THREE.DoubleSide });

  const cap = new THREE.Mesh(capGeometry(shell), mat);
  cap.name = 'hair_cap';
  cap.position.copy(shell.c).sub(hc);
  outline(cap, LINE.head);
  hair.add(cap);

  const meshes = [];
  for (const spec of CLUMPS) {
    const c = clumpGeometry(shell, spec);
    const pivot = new THREE.Group();
    pivot.name = spec.name;
    pivot.position.copy(c.root).sub(hc);
    const mesh = new THREE.Mesh(proxyNormals(c.geometry, shell, c.root, 0.65), mat);
    mesh.name = spec.name + ':mesh';
    // ink shell from the TRUE normals so thin clump edges keep an even line
    const ink = outline(new THREE.Mesh(c.geometry), LINE.detail).children[0];
    mesh.add(ink);
    pivot.add(mesh);
    meshes.push(mesh);
    pivot.userData.clump = { az: spec.az, el: spec.el, len: spec.len };
    pivot.userData.tip = c.path[c.path.length - 1].clone().sub(c.root);
    hair.add(pivot);
  }

  // shine band, projected onto the clumps (needs world matrices)
  hair.updateMatrixWorld(true);
  buildShineBand(meshes, shell, SHINE_BAND).forEach(({ pivot, geometry }, i) => {
    const sh = new THREE.Mesh(geometry, shineMat);
    sh.name = pivot.name + ':shine' + i;
    pivot.add(sh);
  });

  // Phase 2: hair.userData.springs.update(dt) sways every clump (spring bones, see hair/spring.js).
  hair.userData.springs = makeSprings(hair.children.filter((o) => o.userData.clump));
  return hair;
}
