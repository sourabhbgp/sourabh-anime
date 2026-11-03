// The anim view: seeks the rig to any time (window.__seek), plays the clip in a loop on the live page, scrubber, play/pause.
// Live playback only decides WHICH time to show; every frame is still poseAt(t), so a render matches what plays here.
import { FPS, DUR, FRAMES, LAUGH_T, poseAt } from './clip.js';
import { buildRig } from './rig.js';
import { bakeHair } from './hairBake.js';
import { updateToon } from '../toon.js';

export function setupAnim({ hero, scene, camera, renderer, query }) {
  const twos = query.get('twos') === '1';
  const snap = query.has('snap');
  const rig = buildRig(hero);
  const hair = bakeHair(rig);
  camera.updateMatrixWorld();

  let shown = -1;
  /** Render exactly the pose of time t (seconds). Pure: the same t always gives the same picture. */
  function seek(t) {
    let fr = Math.floor((((t % DUR) + DUR) % DUR) * FPS + 1e-6) % FRAMES;
    if (twos) fr -= fr % 2; // 12 drawings per second: the character holds on twos
    const tt = fr / FPS;
    const pose = poseAt(tt, fr);
    rig.apply(pose);
    if (!query.has('nosway')) hair.apply(tt); // ?nosway: debug, hair stays at rest
    rig.finish(camera, pose);
    updateToon(camera);
    renderer.render(scene, camera);
    shown = fr;
    return fr;
  }
  window.__seek = seek;
  window.__clip = { fps: FPS, dur: DUR, frames: FRAMES, twos, hairSwingDeg: hair.stats() };
  seek(0);

  if (snap) return { tick() {} };

  // ---- live page controls
  const css = document.createElement('style');
  css.textContent = `#animui{display:flex;gap:10px;align-items:center;width:min(560px,92vw)}
  #animui button{font:inherit;color:#111;background:#eaa81a;border:0;border-radius:4px;padding:3px 12px;cursor:pointer;min-width:64px}
  #animui input{flex:1;accent-color:#eaa81a}#animui a{color:#eee}#animui span{font-variant-numeric:tabular-nums;min-width:58px;text-align:right}
  canvas{height:calc(100vh - 146px)}`;
  document.head.append(css);
  const ui = document.createElement('div');
  ui.id = 'animui';
  const other = new URLSearchParams(query);
  if (twos) other.delete('twos'); else other.set('twos', '1');
  ui.innerHTML = `<button id="pp">pause</button><button id="lg">laugh</button><input id="sc" type="range" min="0" max="${FRAMES - 1}" step="1" value="0"><span id="tc"></span><a href="?${other}">${twos ? 'smooth 24' : 'on twos'}</a>`;
  document.getElementById('views').after(ui);
  const pp = ui.querySelector('#pp'), sc = ui.querySelector('#sc'), tc = ui.querySelector('#tc');
  let playing = true, clock0 = performance.now(), held = 0;
  const label = () => { sc.value = shown; tc.textContent = (shown / FPS).toFixed(2) + ' s'; };
  const setPlaying = (on) => {
    playing = on; pp.textContent = on ? 'pause' : 'play';
    if (on) clock0 = performance.now() - held * 1000;
  };
  pp.onclick = () => setPlaying(!playing);
  addEventListener('keydown', (e) => { if (e.code === 'Space') { e.preventDefault(); setPlaying(!playing); } });
  ui.querySelector('#lg').onclick = () => { held = LAUGH_T; seek(held); label(); setPlaying(true); };
  sc.oninput = () => { setPlaying(false); held = +sc.value / FPS; seek(held); label(); };

  return {
    tick() {
      if (!playing) return;
      held = ((performance.now() - clock0) / 1000) % DUR;
      let fr = Math.floor(held * FPS);
      if (twos) fr -= fr % 2;
      if (fr !== shown) { seek(held); label(); }
    },
  };
}
