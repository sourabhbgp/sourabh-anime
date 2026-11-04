"""Reel eight, Scenes 1 to 3 v2 as a HyperFrames project (the reel skill's video phase), from the v2 shot list.

Run from the repo root:
  lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/make_hf_v2.py
then: cd projects/everyday-ai-totli-zabaan-hi/video && npx --yes hyperframes@0.8.78 lint
      npx --yes hyperframes@0.8.78 render --quality high --output ../render/s1-s3-v2.mp4

Writes projects/everyday-ai-totli-zabaan-hi/video/:
  assets/img/<shot>-<panel>.jpg   every panel pre-framed at 1440x2560 (cover crop of the Real-ESRGAN upscale, the v1
                                  whole-frame registration inside two-pose shots, the S1-09 4 degree tilt baked in)
  assets/img/plate-s305.jpg       the tall S3-05 plate (05a and 05b's own pixels pasted), for the cord tilt
  assets/clips/dive.mp4           the opening dive (S1-01 -> S1-02 -> the room, 0 to 2.95 s), pre-rendered by
                                  render_s1s3_v2.py: the one part HyperFrames cannot do (the glass mask, the haze)
  assets/audio/mix.wav            audio-s1-s3/mix-A.wav as approved
  compositions/s1s3.html          every other shot: a still in a zoom wrapper (GSAP, power1.inOut, about a focus
                                  point), 0.3 s fades between shots, crossfades for two-pose beats, hard cuts only on
                                  the pill box hit (12.41) and the light-off (54.61)
  index.html, hyperframes.json, package.json, meta.json
"""
import json, os, shutil, subprocess, sys
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import render_s1s3 as R
import render_s1s3_v2 as V

PRJ = R.PRJ
VID = os.path.join(PRJ, 'video')
IMG = os.path.join(VID, 'assets/img'); CLIP = os.path.join(VID, 'assets/clips'); AUD = os.path.join(VID, 'assets/audio')
SID = 's1s3'
DUR = V.N / V.FPS
K = 4.0 / 3.0                       # assets at 1440x2560
DIVE_END = 2.95                     # the dive clip covers 0 to 2.95 s (S1-04 fades in over it at 2.80 +- 0.15)

def export_panel(k, panel, path):
    M = V.base(k, panel, 0).copy()
    M = np.vstack([M, [0, 0, 1]]); M = (np.diag([K, K, 1]) @ M)[:2]
    im, u = R.up(panel)
    Mu = M.copy(); Mu[:, :2] = Mu[:, :2] / u
    eff = float(np.sqrt(abs(np.linalg.det(Mu[:, :2]))))
    src = cv2.GaussianBlur(im, (0, 0), 0.45 * np.sqrt(1 / eff ** 2 - 1)) if eff < 0.98 else im
    out = cv2.warpAffine(src, Mu, (1440, 2560), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    cov = cv2.warpAffine(np.full(im.shape[:2], 255, np.uint8), Mu, (1440, 2560), flags=cv2.INTER_LINEAR)
    gaps = int((cov < 250).sum())
    cv2.imwrite(path, out, [cv2.IMWRITE_JPEG_QUALITY, 95])
    return gaps

def export_plate():
    P, u = R.up('plate')                              # the composite (setup_plate ran)
    ph, pw = R.orig('plate').shape[:2]
    out = cv2.resize(P, (pw * 2, ph * 2), interpolation=cv2.INTER_AREA)
    cv2.imwrite(os.path.join(IMG, 'plate-s305.jpg'), out, [cv2.IMWRITE_JPEG_QUALITY, 95])
    A = R.tilt_cam(V.TILT0); B = R.tilt_cam(V.TILT1)
    return A, B

def render_dive_clip():
    path = os.path.join(CLIP, 'dive.mp4')
    n = int(round(DIVE_END * V.FPS))
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920',
                            '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '10', '-preset', 'slow', '-pix_fmt',
                            'yuv420p', '-g', '1', path], stdin=subprocess.PIPE)
    for t in range(n):
        act = [k for k in range(3) if V.span(k)[0] <= t < V.span(k)[1]]
        out = None
        for k in sorted(act, key=lambda x: (0 if V.SHOTS[x][0] == 'S1-03' else 1, x)):
            a, b = V.bounds(k); a0, b1 = V.span(k)
            w = 1.0
            if V.SHOTS[k][0] != 'S1-03' and V.SHOTS[k][7] == 'fade' and t <= a + V.XF // 2:
                w = R.smooth((t - (a - V.XF // 2) + 1) / float(V.XF + 1))
            if V.SHOTS[k][0] == 'S1-02' and t >= V.F(1.60) - V.XF // 2:
                w = 1 - R.smooth((t - (V.F(1.60) - V.XF // 2) + 1) / float(V.XF + 1))
            im, g, u = V.render_shot(k, t)
            out = im if out is None else out * (1 - w) + im * w
        enc.stdin.write(np.clip(out * 255 + 0.5, 0, 255).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait(); assert enc.returncode == 0
    return n

def css_matrix(M2, imgscale):
    """2x3 (plate ORIGINAL px -> screen) for an <img> whose pixels are imgscale x the original"""
    a, c, e = M2[0]; b, d, f = M2[1]
    return a / imgscale, b / imgscale, c / imgscale, d / imgscale, e, f

def main():
    for d in (IMG, CLIP, AUD, os.path.join(VID, 'compositions')):
        os.makedirs(d, exist_ok=True)
    R.setup()
    shutil.copyfile(R.WAV, os.path.join(AUD, 'mix.wav'))
    print('dive clip frames', render_dive_clip())
    A, B = export_plate()
    shots = []
    for k, (name, v1, a_s, panels, z0, z1, q, join) in enumerate(V.SHOTS):
        if k < 3:
            continue
        a0, b1 = V.span(k)
        imgs = []
        for p, land, L in panels:
            if p == 'tilt':
                imgs.append(dict(kind='tilt', file='plate-s305.jpg'))
                continue
            fn = f'{name}-{p}.jpg'
            g = export_panel(k, p, os.path.join(IMG, fn))
            assert g <= 2 * 2560, (name, p, g)     # at most a 1 px edge row (rounding), replicated
            lf = V.TILT1 if p == 'S3-05b' else V.F(land)
            imgs.append(dict(kind='img', file=fn, panel=p, land=lf / V.FPS, xf=L / V.FPS))
        shots.append(dict(k=k, name=name, a=V.F(a_s) / V.FPS, a0=a0 / V.FPS, b1=b1 / V.FPS, z0=z0, z1=z1, q=q,
                          join=join, imgs=imgs))
        R.evict(set())
    # ---------------------------------------------------------------- composition
    html = []
    tl = []
    for s in shots:
        sid = f'{SID}-{s["name"].lower()}'
        layers = []
        for i, im in enumerate(s['imgs']):
            iid = f'{sid}-p{i}'
            if im['kind'] == 'tilt':
                ph, pw = R.orig('plate').shape[:2]     # the tilt is a pure translation (05a and 05b scale 1.111 / 1.110)
                layers.append(f'<img class="plate" id="{iid}" src="assets/img/{im["file"]}" alt="" '
                              f'style="width:{pw * A[0, 0]:.2f}px; height:{ph * A[1, 1]:.2f}px" />')
                im['id'] = iid
                continue
            layers.append(f'<img class="panel" id="{iid}" src="assets/img/{im["file"]}" alt="" />')
            im['id'] = iid
        qx, qy = s['q']
        html.append(f'<div class="shot" id="{sid}"><div class="kb" id="{sid}-kb" style="transform-origin:'
                    f'{qx * 1080:.0f}px {qy * 1920:.0f}px">' + ''.join(layers) + '</div></div>')
        # timeline
        tl.append(f'// {s["name"]}')
        fade_in = s['join'] == 'fade'
        tl.append(f'init(P("{sid}"), {{ opacity: 0 }});')
        if fade_in:
            tl.append(f'tl.to(P("{sid}"), {{ opacity: 1, duration: {V.XF / V.FPS:.3f}, ease: "sine.inOut" }}, '
                      f'{s["a"] - (V.XF // 2) / V.FPS:.3f});')
        else:
            tl.append(f'tl.set(P("{sid}"), {{ opacity: 1 }}, {s["a"]:.3f});')
        tl.append(f'tl.set(P("{sid}"), {{ opacity: 0 }}, {s["b1"] + 0.04:.3f});')
        tl.append(f'init(P("{sid}-kb"), {{ scale: {s["z0"]} }});')
        tl.append(f'tl.fromTo(P("{sid}-kb"), {{ scale: {s["z0"]} }}, {{ scale: {s["z1"]}, duration: '
                  f'{s["b1"] - s["a0"]:.3f}, ease: "power1.inOut", immediateRender: false }}, {s["a0"]:.3f});')
        for i, im in enumerate(s['imgs']):
            if i == 0:
                continue
            if im['kind'] == 'img' and s['name'] == 'S3-07':
                t0, t1 = V.DISS07[0] / V.FPS, V.DISS07[1] / V.FPS
                tl.append(f'init(P("{im["id"]}"), {{ opacity: 0 }});')
                tl.append(f'tl.to(P("{im["id"]}"), {{ opacity: 1, duration: {t1 - t0:.3f}, ease: "sine.inOut" }}, {t0:.3f});')
                continue
            tl.append(f'init(P("{im["id"]}"), {{ opacity: 0 }});')
            if im['xf'] > 0:
                tl.append(f'tl.to(P("{im["id"]}"), {{ opacity: 1, duration: {im["xf"]:.3f}, ease: "sine.inOut" }}, '
                          f'{im["land"] - im["xf"]:.3f});')
            else:
                tl.append(f'tl.set(P("{im["id"]}"), {{ opacity: 1 }}, {im["land"]:.3f});')
        if s['name'] == 'S3-05':
            pid = s['imgs'][0]['id']
            tl.append(f'init(P("{pid}"), {{ x: {A[0, 2]:.2f}, y: {A[1, 2]:.2f} }});')
            tl.append(f'tl.fromTo(P("{pid}"), {{ x: {A[0, 2]:.2f}, y: {A[1, 2]:.2f} }}, {{ x: {B[0, 2]:.2f}, y: '
                      f'{B[1, 2]:.2f}, duration: {(V.TILT1 - V.TILT0) / V.FPS:.3f}, ease: "power2.inOut", '
                      f'immediateRender: false }}, {V.TILT0 / V.FPS:.3f});')
    comp = f'''<!doctype html>
<html>
  <head>
    <meta charset="UTF-8" />
  </head>
  <body>
    <template>
      <style>
        [id="{SID}-root"] {{ position: absolute; inset: 0; }}
        .stage {{ position: absolute; inset: 0; overflow: hidden; }}
        .shot, .kb {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
        .shot {{ overflow: hidden; }}
        .kb img.panel {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; display: block; }}
        .kb img.plate {{ position: absolute; left: 0; top: 0; display: block; }}
        .dive {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      </style>
      <div id="{SID}-root" data-composition-id="{SID}" data-width="1080" data-height="1920">
        <div class="stage">
<video class="dive clip" id="{SID}-dive" src="assets/clips/dive.mp4" data-start="0" data-duration="{DIVE_END:.3f}" data-track-index="0" muted playsinline></video>
{chr(10).join(html)}
        </div>
      </div>
      <script>
        window.__timelines = window.__timelines || {{}};
        (function () {{
          const P = (id) => document.querySelector('[id="' + id + '"]');
          const tl = gsap.timeline({{ paused: true }});
          const init = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};
          {(chr(10) + "          ").join(tl)}
          tl.set({{}}, {{}}, {DUR:.3f});
          window.__timelines["{SID}"] = tl;
        }})();
      </script>
    </template>
  </body>
</html>
'''
    open(os.path.join(VID, 'compositions', f'{SID}.html'), 'w').write(comp)
    index = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>everyday-ai-totli-zabaan-hi s1-s3 v2</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
#root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR:.3f}" data-width="1080" data-height="1920">
<div id="sc-{SID}" data-composition-id="{SID}" data-composition-src="compositions/{SID}.html" data-start="0" data-duration="{DUR:.3f}" data-track-index="2" data-width="1080" data-height="1920"></div>
<audio id="mix" src="assets/audio/mix.wav" data-start="0" data-duration="{DUR:.3f}" data-track-index="20" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
window.__timelines["main"] = tl;
</script>
</body>
</html>
'''
    open(os.path.join(VID, 'index.html'), 'w').write(index)
    bd = os.path.join(PRJ, '..', 'everyday-ai-mummy-birthday-hi', 'video')
    for f in ('hyperframes.json', 'package.json'):
        shutil.copyfile(os.path.join(bd, f), os.path.join(VID, f))
    json.dump(dict(id='video', name='video', createdAt='2026-11-03T00:00:00.000Z'), open(os.path.join(VID, 'meta.json'), 'w'))
    json.dump(shots, open(os.path.join(HERE, 's1-s3-v2-shots.json'), 'w'), indent=1, default=str)
    print('shots', len(shots), 'plate A', A.round(3).tolist(), 'B', B.round(3).tolist())

if __name__ == '__main__':
    main()
