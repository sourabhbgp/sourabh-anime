// The mocap view's clip: reads a baked table (tools/mocap/assemble.mjs) and returns the pose shape rig.apply expects.
// Pure function of time, nothing simulated here. ?take=<name> picks another table in clips/, ?anime=1 the key pose version.
// Mouths and blinks are reused from the hands clip: its talking stretch is laid over this clip's talk beat.
import * as THREE from 'three';
import { HANDS_CLIP, BEAT_T } from '../anim/handsClip.js';

const TAKES = import.meta.glob('./clips/*.json', { eager: true, import: 'default' });
const HANDS_TALK = BEAT_T.find(([n]) => n === 'talk')[1] + 0.7; // first talking frame of the hands clip is 12.0 s
const clamp = (x, a, b) => Math.min(b, Math.max(a, x));

export function makeMocapClip(query) {
  const data = TAKES[`./clips/${query.get('take') || 'assembled'}.json`];
  const FPS = data.fps, FRAMES = data.frames, DUR = FRAMES / FPS;
  const tab = data[query.get('anime') === '1' ? 'anime' : 'raw'];
  const names = data.handPoses;
  const talk = data.talk; // [start, end] seconds
  const cache = new Array(FRAMES);

  function arm(side, f) {
    const r = tab[side][f];
    const hand = {};
    names.forEach((n, i) => { if (r[10 + i] > 0.002) hand[n] = r[10 + i]; });
    return {
      Fu: new THREE.Quaternion(r[0], r[1], r[2], r[3]), theta: r[4], twist: r[5],
      wrist: new THREE.Quaternion(r[6], r[7], r[8], r[9]), hand, swing: null,
    };
  }
  function face(f) {
    if (cache[f]) return cache[f];
    const t = f / FPS, hd = HANDS_CLIP.DUR;
    const th = (((t - talk[0] + HANDS_TALK) % hd) + hd) % hd;
    const h = HANDS_CLIP.poseAt(th, Math.round(th * FPS));
    const talking = t >= talk[0] && t < talk[1];
    return (cache[f] = { open: h.open, cell: talking ? h.cell : (data.mouth?.find(([a, b]) => t >= a && t < b)?.[2] ?? 'neutral'), brow: talking ? h.brow : 0 });
  }

  function poseAt(t) {
    t = ((t % DUR) + DUR) % DUR;
    const x = t * FPS, f = Math.min(FRAMES - 1, Math.floor(x + 1e-6)), g = Math.min(FRAMES - 1, f + 1), u = x - f;
    const a = tab.body[f], b = tab.body[g], m = (i) => a[i] + (b[i] - a[i]) * u; // the hair bake samples between frames
    const yaw = m(3), pitch = m(4), roll = m(5);
    const fc = face(f);
    return {
      spineYaw: m(0), spinePitch: m(1), spineRoll: m(2), yaw, pitch, roll, breath: 0.45 + 0.45 * Math.sin(2 * Math.PI * t / 3.6),
      gazeX: clamp(-0.6 * yaw / 38, -0.9, 0.9), gazeY: clamp(0.6 * pitch / 22, -0.6, 0.7), open: fc.open, arc: 0, cell: fc.cell,
      brow: fc.brow, browBend: 0, ha: 0, shrug: m(6), arms: { L: arm('L', f), R: arm('R', f) },
    };
  }
  return { FPS, DUR, FRAMES, poseAt, buttons: data.beats };
}
