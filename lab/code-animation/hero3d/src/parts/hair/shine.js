// Anime hair shine ("angel ring"): one band across the front-top crest with a smooth upper edge and a
// toothed lower edge (the classic cel highlight), projected onto the clumps by raycasting toward the
// head centre, so it rides each clump and breaks where one clump overlaps another.
// Idea: the angel-ring highlight of Unity Toon Shader / MToon-style anime shaders; built here as
// geometry instead of a texture, so it needs no UVs and each piece sways with its clump in Phase 2.
import * as THREE from 'three';

/**
 * targets: clump meshes (world matrices up to date). shell: Shell.
 * Returns [{ pivot, geometry }] with geometry in that pivot's local space.
 */
export function buildShineBand(targets, shell, {
  az0 = -60, az1 = 60, el = 66, band = 2.2, teeth = 9, toothLen = 6, samples = 240, lift = 0.0009,
} = {}) {
  const ray = new THREE.Raycaster();
  const cast = (az, e) => {
    const onShell = shell.point(az, e);
    const dir = shell.c.clone().sub(onShell).normalize();
    ray.set(onShell.clone().sub(dir.clone().multiplyScalar(0.08)), dir);
    const h = ray.intersectObjects(targets, false)[0];
    if (!h) return null;
    const n = h.face.normal.clone().transformDirection(h.object.matrixWorld);
    return { p: h.point.clone().add(n.multiplyScalar(lift)), obj: h.object };
  };
  const cols = [];
  for (let i = 0; i <= samples; i++) {
    const u = i / samples;
    const az = az0 + (az1 - az0) * u;
    const ends = Math.pow(Math.sin(Math.PI * u), 0.6); // band thins out at both ends
    const sag = 4 * Math.pow((u - 0.5) * 2, 2); // follows the head's curve: lower at the sides
    const top = el - sag;
    // teeth: saw wave, tooth length varies so it does not look stamped
    const ph = (u * teeth) % 1;
    const tooth = Math.pow(1 - Math.abs(ph - 0.5) * 2, 1.6) * toothLen * (0.65 + 0.35 * Math.sin(u * 23.0));
    const bottom = top - (band + tooth) * ends;
    const a = cast(az, top), b = cast(az, bottom);
    cols.push(a && b && a.obj === b.obj ? { a: a.p, b: b.p, obj: a.obj } : null);
  }
  // split into runs on the same clump
  const runs = [];
  let cur = null;
  for (const c of cols) {
    if (!c) { cur = null; continue; }
    if (!cur || cur.obj !== c.obj) { cur = { obj: c.obj, pts: [] }; runs.push(cur); }
    cur.pts.push(c);
  }
  const out = [];
  for (const r of runs) {
    if (r.pts.length < 2) continue;
    const pivot = r.obj.parent;
    const inv = pivot.matrixWorld.clone().invert();
    const pos = [], idx = [];
    r.pts.forEach((c, i) => {
      const p1 = c.a.clone().applyMatrix4(inv), p2 = c.b.clone().applyMatrix4(inv);
      pos.push(p1.x, p1.y, p1.z, p2.x, p2.y, p2.z);
      if (i > 0) { const q = (i - 1) * 2; idx.push(q, q + 2, q + 1, q + 1, q + 2, q + 3); }
    });
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    g.setIndex(idx);
    out.push({ pivot, geometry: g });
  }
  return out;
}
