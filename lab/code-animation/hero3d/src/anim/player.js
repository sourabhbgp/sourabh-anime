// The anim view: seeks the rig to any time (window.__seek), plays the clip in a loop on the live page, scrubber, play/pause.
// Live playback only decides WHICH time to show; every frame is still poseAt(t), so a render matches what plays here.
import { buildRig } from './rig.js';
import { bakeHair } from './hairBake.js';
import { updateToon } from '../toon.js';

export function setupAnim({ clip, hero, scene, camera, renderer, query }) {
  const { FPS, DUR, FRAMES, poseAt, buttons } = clip;
  const twos = query.get('twos') === '1';
  const snap = query.has('snap');
  const rig = buildRig(hero, { arms: !!poseAt(0, 0).arms, legs: !!poseAt(0, 0).legs });
  const hair = bakeHair(rig, clip);
  if (query.has('cam')) { camera.position.set(...query.get('cam').split(',').map(Number)); camera.lookAt(0, 1.42, 0.1); } // debug: check contact from another side
  camera.updateMatrixWorld();

  let shown = -1;
  /** Render exactly the pose of time t (seconds). Pure: the same t always gives the same picture. */
  function seek(t) {
    let fr = Math.floor((((t % DUR) + DUR) % DUR) * FPS + 1e-6) % FRAMES;
    if (twos) fr -= fr % 2; // 12 drawings per second: the character holds on twos
    const tt = fr / FPS;
    const pose = poseAt(tt, fr);
    rig.apply(pose);
    clip.onSeek?.(tt);
    if (!query.has('nosway')) hair.apply(tt); // ?nosway: debug, hair stays at rest
    rig.finish(camera, pose);
    updateToon(camera);
    renderer.render(scene, camera);
    shown = fr;
    return fr;
  }
  window.__seek = seek;
  window.__lift = () => rig.armRig ? [rig.armRig.liftAngle('L'), rig.armRig.liftAngle('R')] : null; // arm-lift angle, for the fade check
  window.__clip = { fps: FPS, dur: DUR, frames: FRAMES, twos, hairSwingDeg: hair.stats() };
  seek(0);

  if (snap) return { tick() {} };

  // ---- live page controls
  const css = document.createElement('style');
  css.textContent = `#animui{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:center;width:min(720px,94vw)}
  #animui button{font:inherit;color:#111;background:#eaa81a;border:0;border-radius:4px;padding:3px 12px;cursor:pointer;min-width:48px}
  #animui input{flex:1;min-width:200px;accent-color:#eaa81a}#animui a{color:#eee}#animui span{font-variant-numeric:tabular-nums;min-width:58px;text-align:right}
  canvas{height:calc(100vh - 176px)}`;
  document.head.append(css);
  const ui = document.createElement('div');
  ui.id = 'animui';
  const other = new URLSearchParams(query);
  if (twos) other.delete('twos'); else other.set('twos', '1');
  ui.innerHTML = `<button id="pp">pause</button>${buttons.map(([n], i) => `<button data-b="${i}">${n}</button>`).join('')}<input id="sc" type="range" min="0" max="${FRAMES - 1}" step="1" value="0"><span id="tc"></span><a href="?${other}">${twos ? 'smooth 24' : 'on twos'}</a>`;
  document.getElementById('views').after(ui);
  clip.onUi?.(ui);
  const pp = ui.querySelector('#pp'), sc = ui.querySelector('#sc'), tc = ui.querySelector('#tc');
  let playing = true, clock0 = performance.now(), held = 0;
  const label = () => { sc.value = shown; tc.textContent = (shown / FPS).toFixed(2) + ' s'; };
  const setPlaying = (on) => {
    playing = on; pp.textContent = on ? 'pause' : 'play';
    if (on) clock0 = performance.now() - held * 1000;
  };
  pp.onclick = () => setPlaying(!playing);
  addEventListener('keydown', (e) => { if (e.code === 'Space') { e.preventDefault(); setPlaying(!playing); } });
  ui.querySelectorAll('[data-b]').forEach((b) => { b.onclick = () => { held = buttons[+b.dataset.b][1]; seek(held); label(); setPlaying(true); }; });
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
