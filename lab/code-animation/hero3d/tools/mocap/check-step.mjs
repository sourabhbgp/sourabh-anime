// Per-frame detail around a suspect frame: how much of an upper arm step is real bone travel, how much is roll about the bone.
import fs from 'node:fs';
import * as THREE from 'three';
const [side, a, b] = [process.argv[2], +process.argv[3], +process.argv[4]];
const T = JSON.parse(fs.readFileSync('src/mocap/clips/assembled.json')).raw[side];
const q = (r) => new THREE.Quaternion(r[0], r[1], r[2], r[3]);
const dn = new THREE.Vector3(0, -1, 0);
for (let i = a; i <= b; i++) {
  const d0 = dn.clone().applyQuaternion(q(T[i - 1])), d1 = dn.clone().applyQuaternion(q(T[i]));
  console.log(i, 'step', (q(T[i - 1]).angleTo(q(T[i])) * 57.3).toFixed(1), 'bone', (d0.angleTo(d1) * 57.3).toFixed(1), 'theta', (T[i][4] * 57.3).toFixed(0), 'twist', (T[i][5] * 57.3).toFixed(0), 'dU', d1.toArray().map((x) => x.toFixed(2)).join(' '));
}
