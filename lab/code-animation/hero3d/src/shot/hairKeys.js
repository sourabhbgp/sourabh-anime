// Overlap, keyed (rulebook rule 5): hair clumps, the tee hem, the sleeve ends and the shorts legs answer the body one drawing
// late, and small. No simulation and no state: at load every drawing of the cycle is posed once, the body's move between the
// two drawings BEFORE each drawing is read, and the answer goes in a table. Playback copies the table, so any frame can be
// asked for in any order and a held drawing is held exactly.
//   hair    each clump nods against the head's rise and fall (the main term) and trails its side and fore-aft move a little.
//           Sizes are set per family as a share of the rulebook range (never a clamp); fringe least, back most and latest.
//           A change smaller than half a pixel is not drawn: the clump holds its last key (half a pixel reads as boil).
//   hem     still falling when the hips have turned upward, trails the side sway and the hips' turn.
//   sleeves the open cuff hangs back toward where the arm was one drawing ago: most at mid swing, nothing at the ends.
//   shorts  the leg tube trails the thigh a touch while it swings forward, and sits on the thigh in stance.
import * as THREE from 'three';

const Y = new THREE.Vector3(0, 1, 0), ID = new THREE.Quaternion(), D2R = Math.PI / 180;
const sstep = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

// Per family: biggest swing of any clump, degrees peak to peak (two thirds of the rulebook's upper limit: an overlap that
// reaches its limit is a flip), and how much of the answer comes two drawings late instead of one (the longest clump latest).
const FAMILY = [
  [/^fringe/, { max: 2.6, late2: 0 }],
  [/^top/, { max: 4.0, late2: 0.15 }],
  [/^side/, { max: 5.3, late2: 0.25 }],
  [/^back/, { max: 5.3, late2: 0.3 }],
  [/./, { max: 4.0, late2: 0.15 }],
];
export const OVERLAP = {
  side: 0.45,        // share of the head's side and fore-aft move the clumps trail (the bob is 1)
  spread: 0.5,       // 1 = each clump as its shape answers, 0 = every clump of a family the same size
  holdPx: 0.5,       // a tip move smaller than this is held, not drawn
  hemCm: 1.6,        // hem lift, peak to peak (rulebook 0.5 to 3)
  hemSideCm: 1.0,    // hem trailing the side sway, peak to peak (rulebook up to about 1.5)
  hemTurn: 0.6,      // share of the hips' turn between two drawings that the hem is behind
  sleeve: [0.4, 0.25], // how far the cuff is behind: share of the arm's move into this drawing, and of its move into the one before (it swings through late)
  shorts: 0.15,      // the same for the shorts leg, on the forward swing only
};

/** n: drawings in one cycle; poseAt(d): the pose of drawing d (any integer, cyclic); pxPerM: his size on screen. */
export function makeHairKeys(rig, { n, poseAt, pxPerM = 300 }) {
  const hero = rig.hero, by = (name) => hero.getObjectByName(name);
  const hair = rig.hair, pelvis = by('pelvis'), teeLift = by('teeLift');
  const joints = hair.userData.springs.joints.map((j) => {
    const tip = j.bone.userData.tip.clone(), len = tip.length(), dir = tip.clone().normalize();
    const axis = new THREE.Vector3().crossVectors(tip, Y);
    const flat = axis.length() / len; // 1 = a clump lying level (nods most), 0 = one standing straight up or hanging straight down
    const nod = new THREE.Vector3().crossVectors(axis.normalize(), dir).normalize(); // the way the tip goes when the head drops under it
    const out = j.bone.position.clone().add(tip).sub(new THREE.Vector3(0, 0, -0.01)).normalize(); // outward from the head centre at the tip...
    out.addScaledVector(dir, -out.dot(dir)).normalize(); // ...as far as the clump can swing that way
    return { bone: j.bone, tip, len, dir, nod, out, k: 0.35 + 0.65 * flat, fam: FAMILY.find(([re]) => re.test(j.bone.name))[1], fringe: /^fringe/.test(j.bone.name) };
  });
  const backLen = joints.filter((j) => /^back/.test(j.bone.name)).map((j) => j.len), b0 = Math.min(...backLen), b1 = Math.max(...backLen);
  for (const j of joints) j.late2 = j.fam.late2 + (/^back/.test(j.bone.name) && b1 > b0 ? 0.2 * (j.len - b0) / (b1 - b0) : 0);
  const sides = ['L', 'R'].map((t) => ({ t, sh: by('shoulder' + t), lag: by('sleeveLag' + t), hip: by('hip' + t), thigh: by('thigh' + t), leg: by('shortsLeg' + t) }));

  // ---- 1. read the body on every drawing of the cycle, with nothing overlapping yet
  for (const j of joints) j.bone.quaternion.identity();
  for (const s of sides) { if (s.lag) s.lag.userData.trail = null; if (s.leg) s.leg.userData.trail = null; }
  if (teeLift) { teeLift.scale.y = 1; teeLift.position.x = 0; teeLift.rotation.set(0, 0, 0); }
  const e = new THREE.Euler(), q = new THREE.Quaternion(), v = new THREE.Vector3();
  const body = [];
  for (let d = 0; d < n; d++) {
    rig.apply(poseAt(d));
    hero.updateMatrixWorld(true);
    const r = { tips: joints.map((j) => j.bone.localToWorld(j.tip.clone())), hairQ: hair.getWorldQuaternion(new THREE.Quaternion()), pelvis: pelvis.getWorldPosition(new THREE.Vector3()) };
    r.yaw = e.setFromQuaternion(pelvis.getWorldQuaternion(q), 'YXZ').y;
    r.hem = teeLift ? teeLift.getWorldPosition(v).y : 0;
    r.sh = sides.map((s) => s.sh.quaternion.clone());
    r.thigh = sides.map((s) => s.hip.quaternion.clone().multiply(s.thigh.quaternion)); // the thigh in the pelvis frame
    r.fwd = r.thigh.map((t) => { v.set(0, -1, 0).applyQuaternion(t); return Math.atan2(v.z, -v.y); });
    body.push(r);
  }
  const B = (d) => body[((d % n) + n) % n];
  const wrap = (a) => Math.atan2(Math.sin(a), Math.cos(a));

  // ---- 2. hair: where each tip wants to be, as a small vector at right angles to the clump (radians once scaled)
  const want = joints.map((j, i) => {
    const row = [];
    for (let d = 0; d < n; d++) {
      const m1 = v.subVectors(B(d - 1).tips[i], B(d - 2).tips[i]).clone(), m2 = v.subVectors(B(d - 2).tips[i], B(d - 3).tips[i]);
      const m = m1.multiplyScalar(1 - j.late2).addScaledVector(m2, j.late2).applyQuaternion(q.copy(B(d).hairQ).invert()); // the head's late move at this tip, in the head's frame
      const w = j.nod.clone().multiplyScalar(-m.y * j.k); // head drops: the tip is left above it
      const flatMove = new THREE.Vector3(m.x, 0, m.z).multiplyScalar(-OVERLAP.side);
      w.add(flatMove.addScaledVector(j.dir, -flatMove.dot(j.dir))); // trailing sideways, never along its own length
      if (j.fringe) { const inward = w.dot(j.out); if (inward < 0) w.addScaledVector(j.out, -inward); } // fringe slides along the face, never sinks into it
      row.push(w);
    }
    return row;
  });
  const span = (row) => { let s = 0; for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) s = Math.max(s, row[a].distanceTo(row[b])); return s; };
  const spans = want.map(span);
  const hold = OVERLAP.holdPx / pxPerM; // metres at the tip
  const hairKey = joints.map((j, i) => {
    const famMax = Math.max(...joints.map((o, k) => (o.fam === j.fam ? spans[k] : 0)));
    if (spans[i] < 1e-9 || famMax < 1e-9) return want[i].map(() => new THREE.Quaternion());
    const scale = j.fam.max * D2R * Math.pow(spans[i] / famMax, OVERLAP.spread) / spans[i];
    const row = want[i].map((w) => w.clone().multiplyScalar(scale));
    // keyed: a change too small to draw is a hold. Two rounds, so the loop closes on the same keys.
    let last = row[0];
    for (let pass = 0; pass < 2; pass++) for (let d = 0; d < n; d++) { if (row[d].distanceTo(last) * j.len < hold) row[d] = last; else last = row[d]; }
    return row.map((w) => new THREE.Quaternion().setFromUnitVectors(j.dir, j.dir.clone().add(w).normalize()));
  });

  // ---- 3. hem: lift, side trail, turn
  const p2p = (a) => Math.max(...a) - Math.min(...a);
  const hemLen = Math.max(0.05, body.reduce((s, r) => s + r.hem, 0) / n - 0.755); // hem bone to the hem, metres
  const rise = body.map((_, d) => -(B(d - 1).pelvis.y - B(d - 2).pelvis.y)), drift = body.map((_, d) => -(B(d - 1).pelvis.x - B(d - 2).pelvis.x));
  const kRise = OVERLAP.hemCm / 100 / hemLen / (p2p(rise) || 1), kDrift = OVERLAP.hemSideCm / 100 / (p2p(drift) || 1);
  const hemKey = body.map((_, d) => ({ sy: 1 + rise[d] * kRise, x: drift[d] * kDrift, ry: -OVERLAP.hemTurn * wrap(B(d - 1).yaw - B(d - 2).yaw) }));

  // ---- 4. sleeves and shorts: part of the way back to where the limb was one drawing ago
  const back = (now, before, share) => new THREE.Quaternion().copy(ID).slerp(q.copy(before).multiply(v4.copy(now).invert()), share);
  const v4 = new THREE.Quaternion();
  const sleeveKey = sides.map((s, i) => body.map((_, d) => back(B(d).sh[i], B(d - 1).sh[i], OVERLAP.sleeve[0]).multiply(back(B(d - 1).sh[i], B(d - 2).sh[i], OVERLAP.sleeve[1]))));
  const shortsKey = sides.map((s, i) => body.map((_, d) => back(B(d).thigh[i], B(d - 1).thigh[i], OVERLAP.shorts * sstep(0, 0.05, wrap(B(d).fwd[i] - B(d - 1).fwd[i])))));

  return {
    n,
    /** D: the drawing's number since the start of the shot. Call after rig.apply(). */
    apply(D) {
      const d = ((D % n) + n) % n;
      joints.forEach((j, i) => j.bone.quaternion.copy(hairKey[i][d]));
      if (teeLift) { const h = hemKey[d]; teeLift.scale.y = h.sy; teeLift.position.x = h.x; teeLift.rotation.set(0, h.ry, 0); }
      sides.forEach((s, i) => {
        if (s.lag) s.lag.userData.trail = sleeveKey[i][d]; // read by body.js when the pelvis updates
        if (s.leg) s.leg.userData.trail = shortsKey[i][d]; // read by legs.js
      });
    },
  };
}
