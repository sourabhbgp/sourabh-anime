// Minimal BVH reader and forward kinematics. Pure, runs in Node.
import fs from 'node:fs';
import * as THREE from 'three';

export function readBVH(file) {
  const tok = fs.readFileSync(file, 'utf8').split(/\s+/).filter(Boolean);
  let i = 0;
  const joints = [], stack = [];
  let cur = null;
  while (tok[i] !== 'MOTION') {
    const t = tok[i++];
    if (t === 'ROOT' || t === 'JOINT') {
      const j = { name: tok[i++], parent: stack.length ? stack[stack.length - 1] : -1, offset: [0, 0, 0], channels: [], ch0: 0 };
      joints.push(j); cur = j;
    } else if (t === 'End') { i++; cur = null; stack.push(-2); } // End Site: skip its block
    else if (t === '{') { if (cur) stack.push(joints.indexOf(cur)); }
    else if (t === '}') stack.pop();
    else if (t === 'OFFSET') { const o = [+tok[i], +tok[i + 1], +tok[i + 2]]; i += 3; if (cur) cur.offset = o; }
    else if (t === 'CHANNELS') { const n = +tok[i++]; cur.channels = tok.slice(i, i + n); i += n; }
  }
  i += 2; // MOTION Frames:
  const n = +tok[i++];
  i += 2; // Frame Time:
  const dt = +tok[i++];
  let ch = 0;
  for (const j of joints) { j.ch0 = ch; ch += j.channels.length; }
  const data = new Float32Array(n * ch);
  for (let k = 0; k < n * ch; k++) data[k] = +tok[i + k];
  const byName = Object.fromEntries(joints.map((j, k) => [j.name, k]));
  return { joints, byName, n, dt, ch, data };
}

const AX = { X: new THREE.Vector3(1, 0, 0), Y: new THREE.Vector3(0, 1, 0), Z: new THREE.Vector3(0, 0, 1) };
const D = Math.PI / 180;

/** World position and rotation of every joint at frame f. */
export function fk(b, f) {
  const P = [], Q = [];
  const r = new THREE.Quaternion();
  b.joints.forEach((j, k) => {
    const q = new THREE.Quaternion(), p = new THREE.Vector3(...j.offset);
    const base = f * b.ch;
    j.channels.forEach((c, m) => {
      const v = b.data[base + j.ch0 + m];
      if (c.endsWith('position')) { if (j.parent < 0) p['xyz'['XYZ'.indexOf(c[0])]] += v; }
      else q.multiply(r.setFromAxisAngle(AX[c[0]], v * D));
    });
    if (j.parent >= 0) { p.applyQuaternion(Q[j.parent]).add(P[j.parent]); q.premultiply(Q[j.parent]); }
    P.push(p); Q.push(q);
  });
  return { P, Q };
}
