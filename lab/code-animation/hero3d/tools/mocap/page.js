// Runs inside headless Chrome. Seeks a constant-rate video frame by frame (never real time), runs PoseLandmarker on the whole
// frame and HandLandmarker on a crop around each wrist. A hand at body distance is too small for the palm detector on the
// whole frame; the crop also tells us which arm a hand belongs to, so MediaPipe's handedness label is never used.
import { FilesetResolver, PoseLandmarker, HandLandmarker } from '/pkg/vision_bundle.mjs';

const P = { wristL: 15, wristR: 16, elbowL: 13, elbowR: 14, pinkyL: 17, pinkyR: 18, indexL: 19, indexR: 20 };
const CROP = 320;
const r4 = (x) => Math.round(x * 1e4) / 1e4;
const xyz = (l) => [r4(l.x), r4(l.y), r4(l.z)];

async function makeTasks(delegate) {
  const vision = await FilesetResolver.forVisionTasks('/pkg/wasm');
  const pose = await PoseLandmarker.createFromOptions(vision, {
    baseOptions: { modelAssetPath: '/models/pose_landmarker_heavy.task', delegate },
    runningMode: 'VIDEO', numPoses: 1, minPoseDetectionConfidence: 0.5, minPosePresenceConfidence: 0.5, minTrackingConfidence: 0.5,
  });
  const hand = await HandLandmarker.createFromOptions(vision, {
    baseOptions: { modelAssetPath: '/models/hand_landmarker.task', delegate },
    runningMode: 'IMAGE', numHands: 2, minHandDetectionConfidence: 0.3, minHandPresenceConfidence: 0.3,
  });
  return { pose, hand };
}

function drawDebug(ctx, W, H, pl, hands) {
  ctx.lineWidth = 3;
  const line = (a, b, c) => { ctx.strokeStyle = c; ctx.beginPath(); ctx.moveTo(a.x * W, a.y * H); ctx.lineTo(b.x * W, b.y * H); ctx.stroke(); };
  if (pl) {
    for (const [a, b] of [[11, 12], [11, 23], [12, 24], [23, 24]]) line(pl[a], pl[b], '#fff');
    for (const [a, b] of [[11, 13], [13, 15]]) line(pl[a], pl[b], '#0f0'); // performer's left arm
    for (const [a, b] of [[12, 14], [14, 16]]) line(pl[a], pl[b], '#f0f'); // performer's right arm
  }
  for (const [k, h] of Object.entries(hands)) {
    if (!h) continue;
    ctx.fillStyle = k === 'L' ? '#0f0' : '#f0f';
    for (const p of h.i) { ctx.beginPath(); ctx.arc(p[0] * W, p[1] * H, 3, 0, 7); ctx.fill(); }
  }
}

window.runCapture = async ({ fps, debugEvery }) => {
  const video = document.getElementById('v');
  await new Promise((r) => { if (video.readyState >= 1) r(); else video.onloadedmetadata = r; });
  const W = video.videoWidth, H = video.videoHeight;
  const n = Math.floor(video.duration * fps + 1e-3);
  const cv = new OffscreenCanvas(W, H), ctx = cv.getContext('2d', { willReadFrequently: true });
  const crop = new OffscreenCanvas(CROP, CROP), cctx = crop.getContext('2d', { willReadFrequently: true });
  let delegate = 'GPU', tasks;
  try { tasks = await makeTasks('GPU'); } catch (e) { delegate = 'CPU'; console.log('GPU failed: ' + e); tasks = await makeTasks('CPU'); }
  console.log(`delegate ${delegate}, ${W}x${H}, ${n} frames at ${fps}`);

  function handAt(side, pl) {
    const w = pl[P['wrist' + side]], e = pl[P['elbow' + side]], a = pl[P['index' + side]], b = pl[P['pinky' + side]];
    const mx = ((a.x + b.x) / 2 - w.x) * W, my = ((a.y + b.y) / 2 - w.y) * H;
    const fore = Math.hypot((w.x - e.x) * W, (w.y - e.y) * H);
    const size = Math.max(4 * Math.hypot(mx, my), 0.95 * fore, 110);
    const cx = w.x * W + mx * 1.1, cy = w.y * H + my * 1.1, x0 = cx - size / 2, y0 = cy - size / 2;
    cctx.fillStyle = '#000'; cctx.fillRect(0, 0, CROP, CROP);
    cctx.drawImage(cv, x0, y0, size, size, 0, 0, CROP, CROP);
    const res = tasks.hand.detect(crop);
    let best = null, bestD = 1e9;
    res.landmarks.forEach((lm, i) => {
      const hx = x0 + lm[0].x * size, hy = y0 + lm[0].y * size;
      const d = Math.hypot(hx - w.x * W, hy - w.y * H) / size;
      if (d < bestD) { bestD = d; best = i; }
    });
    if (best === null || bestD > 0.4) return null; // that hand is not the one on this wrist
    return {
      s: r4(res.handedness[best][0].score), d: r4(bestD),
      w: res.worldLandmarks[best].map(xyz),
      i: res.landmarks[best].map((l) => [r4((x0 + l.x * size) / W), r4((y0 + l.y * size) / H)]),
    };
  }

  const frames = [], shots = [], t0 = performance.now();
  for (let i = 0; i < n; i++) {
    video.currentTime = (i + 0.5) / fps;
    await new Promise((r) => { video.onseeked = r; });
    ctx.drawImage(video, 0, 0);
    const res = tasks.pose.detectForVideo(cv, Math.round(i * 1000 / fps));
    const pl = res.landmarks[0], pw = res.worldLandmarks[0];
    const f = { pose: null, L: null, R: null };
    if (pl) {
      f.pose = { w: pw.map(xyz), i: pl.map((l) => [r4(l.x), r4(l.y)]), v: pl.map((l) => r4(l.visibility ?? 0)), p: pl.map((l) => r4(l.presence ?? 0)) };
      f.L = handAt('L', pl); f.R = handAt('R', pl);
    }
    frames.push(f);
    if (debugEvery && i % debugEvery === 0) {
      drawDebug(ctx, W, H, pl, f);
      const blob = await cv.convertToBlob({ type: 'image/jpeg', quality: 0.8 });
      const buf = new Uint8Array(await blob.arrayBuffer());
      let s = ''; for (let k = 0; k < buf.length; k += 8192) s += String.fromCharCode(...buf.subarray(k, k + 8192));
      await window.__saveShot(i, btoa(s));
    }
    if (i % 60 === 0) console.log(`frame ${i}/${n} ${((performance.now() - t0) / (i + 1)).toFixed(0)} ms per frame`);
  }
  const ms = (performance.now() - t0) / n;
  return { meta: { fps, n, W, H, delegate, msPerFrame: Math.round(ms) }, frames };
};
window.__pageReady = true;
