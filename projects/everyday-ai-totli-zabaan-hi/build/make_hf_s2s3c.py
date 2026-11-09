"""Reel eight, Scenes 2 and 3, version C (2026-11-04): render/s2-s3-C.mp4 (its own HyperFrames project video-s2s3-C/),
built in the pattern Sourabh approved on Scene 1 C ("looks better than before, around 70 %... transition is better"):
every plate at its drawn framing; his two lines start on him and the camera travels to her in one slow eased move inside
the least zoom that gives room (1.25), then holds her; camera otherwise still (Scene 2: one tilt on her reach; Scene 3:
the cord tilt); straight cuts; one dissolve for the time cut (dusk to night); no crossfade between poses.

Times are JOINED mix seconds (audio-s1-test/cues-S1S3C.json, one mix for Scenes 1 to 3); this project starts at T0 =
33.90 (Scene 2), so render/s1-s3-C.mp4 = render/s1-test-C.mp4 + this, with the joined mix under both.
Run from the repo root:
  lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/make_hf_s2s3c.py
  cd projects/everyday-ai-totli-zabaan-hi/video-s2s3-C && npx --yes hyperframes@0.8.78 lint
  npx --yes hyperframes@0.8.78 render --quality high --output ../render/s2-s3-C.mp4
or everything (audio, both renders, the join, QA): bash projects/everyday-ai-totli-zabaan-hi/build/s1s3c_all.sh
NOTE: the times inside the beat strings below are Scene 1 C seconds (before the +0.95 s C2 shift); the shot table in
render/S1-TEST-NOTES.md (Scenes 2 and 3, version C) has the final joined times.
"""
import json, os, shutil, subprocess, sys
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.argv = sys.argv[:1] + ['C']
import make_hf_s1test as M1          # version C's export(), mapping(), cam_xy() (Scene 1 C config)
R = M1.R

PRJ = R.PRJ
VID = os.path.join(PRJ, 'video-s2s3-C')
IMG = os.path.join(VID, 'assets/img'); AUD = os.path.join(VID, 'assets/audio')
JOINED = os.path.join(PRJ, 'audio-s1-test/mix-S1S3C.wav')
T0 = 33.90                          # Scene 2 starts here in the joined mix
DUR_J = 73.66                       # the joined mix (cues-S1S3C.json dur)
DUR = round(DUR_J - T0, 3)
SID = 's2s3c'
K = 4.0 / 3.0

# name, registration cut, start (joined s), [(panel, land s, crossfade s)], crop, look, z0, z1, None, join, beat
# (the same tuple as make_hf_s1test.py, so M1.export/mapping work unchanged)
SHOTS = [
    # ---- Scene 2, no words: reach, shortfall, once more, giving up; one ma
    ('S2a', 'S2-01', 33.90, [('S2-01b', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'her hand comes over the mattress edge toward the tablets (34.00)'),
    ('S2b', 'S2-02', 35.25, [('S2-02a', 0, 0)], 1.00, (0.5, 0.5), 1.20, 1.20, None, 'cut',
     'the reach: she leans as far as the rail lets her (strain 35.45, rail 36.75); the camera tilts from her face down '
     'her arm to the tablets out of reach'),
    ('S2c', 'S2-03', 38.40, [('S2-03b', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'a few cm short: her fingertips and the tablet (one breath 38.55, nail tick 39.10)'),
    ('S2d', 'S2-04', 39.80, [('S2-04a', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'once more: she draws a breath and holds it (39.85)'),
    ('S2e', 'S2-04', 41.30, [('S2-04b', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'the effort gives out (41.30), cut on the exhale'),
    ('S2f', 'S2-05', 42.55, [('S2-05b', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'she lies back, hand on her chest (lie 43.10): the ma, 3.4 s, room only'),
    # ---- Scene 3
    ('S3a', 'S3-01', 45.99, [('S3-01b', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'she tries to drink (lift 46.25), her hand shaking'),
    ('S3b', 'S3-02', 47.20, [('S3-02a', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'the spill (tip 47.25, splash, the glass on the rim 47.73)'),
    ('S3c', 'S3-03', 48.50, [('S3-03a', 0, 0)], 1.00, (0.5, 0.5), 1.25, 1.25, None, 'cut',
     'he comes in (door 48.50): "Ohho, Mummy! Phir gira diya?" starts on him (phone in hand), travels down-left to her, '
     'holds her about 0.9 s after the line'),
    ('S3d', 'S3-03', 51.85, [('S3-03b', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'he dabs the blanket and stands the glass back, empty (dabs 51.90, 53.00; glass 53.15)'),
    ('S3e', 'S3-04', 53.15, [('S3-04a', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'his phone at 2 % (chirps 53.35, 53.82)'),
    ('S3f', 'S3-05', 54.40, [('S3-05b', 55.50, 0), ('S3-05c', 56.73, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'the cord tilt down the bell cable to his hand on its plug (lands 55.50, the plug out), the plug on the tile; his '
     'charger in its place (56.73, cut)'),
    ('S3g', 'S3-07', 57.95, [('S3-07a', 0, 0), ('S3-07b', 60.65, 1.40)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'her face after he took the bell\'s plug; he goes (58.65, off screen); the time cut: a light-only dissolve to night '
     '(59.25 to 60.65), the far dog'),
    ('S3h', 'S3-08', 61.55, [('S3-08a', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'he is back, dressed for the party (in 61.60)'),
    ('S3i', 'S3-09', 62.80, [('S3-09a', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'his phone off the charger (62.80): the charger stays, the bell\'s plug on the floor (cable tap 63.75)'),
    ('S3j', 'S3-10', 64.35, [('S3-10a', 0, 0), ('S3-10b', 65.57, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'her call held: pat 64.35, "Be.. ba..", the hard pat on "ba" (65.57, cut), "bai.. bai.."'),
    ('S3k', 'S3-08', 67.48, [('S3-08b', 0, 0)], 1.00, (0.5, 0.5), 1.25, 1.25, None, 'cut',
     '"Haan haan, bye!" starts on him at the door, phone in hand; the camera travels to her as she stops mid-word'),
    ('S3l', 'S3-11', 70.06, [('S3-11c', 0, 0)], 1.00, (0.5, 0.5), 1.00, 1.00, None, 'cut',
     'the light off (hard cut on the switch): the dark room, the empty doorway, her hand by the dead bell; 3.6 s '
     '(front door 70.76, his bike 71.31); room runs on into Scene 4'),
]
# travels: shot -> (zoom, look at start, look at end (panel fractions), move start, move end), eased power2.inOut
CAM = {
    'S2b': (1.10, (0.42, 0.42), (0.60, 0.60), 35.45, 38.10),   # 1.10: at 1.20 she is 0.59 of the height (fails)
    'S3c': (1.25, (0.62, 0.40), (0.40, 0.55), 48.85, 50.95),
    'S3k': (1.25, (0.60, 0.40), (0.40, 0.55), 67.55, 69.60),
}
TILT = (54.45, 55.50)               # the cord tilt (the S3-05 tall plate, R.tilt_cam), lands on 05b at the plug pull
DISS = {'S3g': (59.25, 60.65)}      # the time cut: light-only dissolve 07a -> 07b

# Scene 1 C2 (the plate push, +0.95 s) moves everything above by S1_SHIFT: the times above are as built on Scene 1 C
S1_SHIFT = 0.95
T0 = round(T0 + S1_SHIFT, 2); DUR_J = round(DUR_J + S1_SHIFT, 2); DUR = round(DUR_J - T0, 3)
# C5 (S2ONLY=1): Scene 2 alone after Scene 1 C5 (35.90 s), on the Scenes 1 and 2 mix (mix-S1S2C5.wav); Scene 3 parked
C5 = os.environ.get('S2ONLY') == '1'
if C5:
    S1_SHIFT += 1.05
    SHOTS = [s for s in SHOTS if s[0].startswith('S2')]
    T0 = 35.90; DUR_J = 47.99; DUR = round(DUR_J - T0, 3)
    VID = os.path.join(PRJ, 'video-s2-C5'); IMG = os.path.join(VID, 'assets/img'); AUD = os.path.join(VID, 'assets/audio')
    JOINED = os.path.join(PRJ, 'audio-s1-test/mix-S1S2C5.wav'); SID = 's2c5'
    if os.environ.get('S1BASE') == 'C6':          # Scene 1 C6 ends 2.65 s earlier (the wide look dropped)
        S1_SHIFT -= 2.65; T0 = 33.25; DUR_J = 45.34; DUR = round(DUR_J - T0, 3)
        VID = os.path.join(PRJ, 'video-s2-C6'); IMG = os.path.join(VID, 'assets/img'); AUD = os.path.join(VID, 'assets/audio')
        JOINED = os.path.join(PRJ, 'audio-s1-test/mix-S1S2C6.wav'); SID = 's2c6'
SHOTS = [s[:2] + (round(s[2] + S1_SHIFT, 2), [(p, round(l + S1_SHIFT, 2) if l else 0, x) for p, l, x in s[3]]) + s[4:]
         for s in SHOTS]
CAM = {k: (z, l0, l1, round(t0 + S1_SHIFT, 2), round(t1 + S1_SHIFT, 2)) for k, (z, l0, l1, t0, t1) in CAM.items()}
TILT = tuple(round(t + S1_SHIFT, 2) for t in TILT)
DISS = {k: tuple(round(t + S1_SHIFT, 2) for t in v) for k, v in DISS.items()}


def main():
    shutil.rmtree(IMG, ignore_errors=True)
    for d in (IMG, AUD, os.path.join(VID, 'compositions')):
        os.makedirs(d, exist_ok=True)
    R.ensure_upscaled()
    R.setup_registration()
    R.setup_plate()
    R.TILT0, R.TILT1 = R.F(TILT[0]), R.F(TILT[1])
    A = R.tilt_cam(R.TILT0); B = R.tilt_cam(R.TILT1)
    P, u = R.up('plate'); ph, pw = R.orig('plate').shape[:2]
    cv2.imwrite(os.path.join(IMG, 'plate-s305.jpg'), cv2.resize(P, (pw * 2, ph * 2), interpolation=cv2.INTER_AREA),
                [cv2.IMWRITE_JPEG_QUALITY, 95])
    # the joined mix from T0 (the room runs on from Scene 1)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{T0:.3f}', '-i', JOINED, '-t', f'{DUR:.3f}', '-c:a', 'pcm_s24le',
                    os.path.join(AUD, 'mix.wav')], check=True)
    shots = []
    for k, sh in enumerate(SHOTS):
        name, cut, a, panels, crop, look, z0, z1, mend, join, beat = sh
        b = SHOTS[k + 1][2] if k + 1 < len(SHOTS) else DUR_J
        imgs = []
        for p, land, xf in panels:
            fn = f'{name}-{p}.jpg'
            g, mag = M1.export(sh, p, os.path.join(IMG, fn))
            assert g <= 2 * 2560, (name, p, g)
            imgs.append(dict(file=fn, panel=p, land=land, xf=xf, mag=mag))
        s = dict(name=name, a=a, b=b, z0=z0, z1=z1, crop=crop, look=look, imgs=imgs, beat=beat, length=round(b - a, 2))
        if name in CAM:
            z, l0, l1, c0, c1 = CAM[name]
            s['cam'] = dict(z=z, look0=l0, look1=l1, xy0=M1.cam_xy(z, l0), xy1=M1.cam_xy(z, l1), t0=c0, t1=c1)
        shots.append(s)
        print(name, a, round(b - a, 2), [(i['panel'], i['mag']) for i in imgs])
    L = lambda t: t - T0            # composition-local time
    html, tl = [], []
    for s in shots:
        sid = f'{SID}-{s["name"].lower()}'
        layers = []
        if s['name'] == 'S3f':      # the tilt plate under the panels until the plug pull
            layers.append(f'<img class="plate" id="{sid}-plate" src="assets/img/plate-s305.jpg" alt="" '
                          f'style="width:{pw * A[0, 0]:.2f}px; height:{ph * A[1, 1]:.2f}px" />')
        for i, im in enumerate(s['imgs']):
            im['id'] = f'{sid}-p{i}'
            layers.append(f'<div class="pl" id="{im["id"]}"><img class="panel" src="assets/img/{im["file"]}" alt="" /></div>')
        html.append(f'<div class="shot" id="{sid}"><div class="kb" id="{sid}-kb" style="transform-origin:540px 960px">'
                    + ''.join(layers) + '</div></div>')
        tl.append(f'// {s["name"]}: {s["beat"]}')
        tl.append(f'init(P("{sid}"), {{ opacity: {1 if L(s["a"]) <= 0 else 0} }});')
        if L(s['a']) > 0:
            tl.append(f'tl.set(P("{sid}"), {{ opacity: 1 }}, {L(s["a"]):.3f});')
        tl.append(f'tl.set(P("{sid}"), {{ opacity: 0 }}, {L(s["b"]) + 0.04:.3f});')
        if 'cam' in s:
            c = s['cam']; v0, v1 = c['xy0'], c['xy1']
            tl.append(f'init(P("{sid}-kb"), {{ scale: {c["z"]}, x: {v0[0]:.2f}, y: {v0[1]:.2f} }});')
            tl.append(f'tl.fromTo(P("{sid}-kb"), {{ scale: {c["z"]}, x: {v0[0]:.2f}, y: {v0[1]:.2f} }}, {{ scale: {c["z"]}, '
                      f'x: {v1[0]:.2f}, y: {v1[1]:.2f}, duration: {c["t1"] - c["t0"]:.3f}, ease: "power2.inOut", '
                      f'immediateRender: false }}, {L(c["t0"]):.3f});')
        else:
            tl.append(f'init(P("{sid}-kb"), {{ scale: 1 }});')
        for i, im in enumerate(s['imgs']):
            if s['name'] == 'S3f':
                tl.append(f'init(P("{im["id"]}"), {{ opacity: 0 }});')
                tl.append(f'tl.set(P("{im["id"]}"), {{ opacity: 1 }}, {L(im["land"]):.3f});')
                continue
            if i == 0:
                continue
            tl.append(f'init(P("{im["id"]}"), {{ opacity: 0 }});')
            if s['name'] in DISS:
                d0, d1 = DISS[s['name']]
                tl.append(f'tl.to(P("{im["id"]}"), {{ opacity: 1, duration: {d1 - d0:.3f}, ease: "sine.inOut" }}, {L(d0):.3f});')
            else:
                tl.append(f'tl.set(P("{im["id"]}"), {{ opacity: 1 }}, {L(im["land"]):.3f});')
        if s['name'] == 'S3f':
            pid = f'{sid}-plate'
            tl.append(f'init(P("{pid}"), {{ x: {A[0, 2]:.2f}, y: {A[1, 2]:.2f} }});')
            tl.append(f'tl.fromTo(P("{pid}"), {{ x: {A[0, 2]:.2f}, y: {A[1, 2]:.2f} }}, {{ x: {B[0, 2]:.2f}, y: {B[1, 2]:.2f}, '
                      f'duration: {TILT[1] - TILT[0]:.3f}, ease: "power2.inOut", immediateRender: false }}, {L(TILT[0]):.3f});')
            s['tilt'] = dict(A=A.round(3).tolist(), B=B.round(3).tolist(), t0=TILT[0], t1=TILT[1])
    s3a = next((s['a'] for s in shots if s['name'] == 'S3a'), DUR_J + 1)
    # Scene 1 C's after-the-door grade (dim, cool, less colour) carries through Scene 2 (her alone) and lifts on the hard
    # cut into Scene 3 (a new beat, the evening)
    GRADE = ' '.join(f'init(P("{SID}-{g}"), {{ opacity: 1 }}); tl.set(P("{SID}-{g}"), {{ opacity: 0 }}, {L(s3a):.3f});'
                     for g in ('dim', 'cool', 'desat'))
    comp = f'''<!doctype html>
<html>
  <head>
    <meta charset="UTF-8" />
  </head>
  <body>
    <template>
      <style>
        [id="{SID}-root"] {{ position: absolute; inset: 0; background: #000; }}
        .stage {{ position: absolute; inset: 0; overflow: hidden; }}
        .shot, .kb {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
        .shot {{ overflow: hidden; }}
        .pl {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
        .kb img.panel {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; display: block; }}
        .kb img.plate {{ position: absolute; left: 0; top: 0; display: block; }}
        .gr {{ position: absolute; inset: 0; pointer-events: none; }}
        .dim {{ background: rgba(0, 0, 0, 0.14); }}
        .cool {{ background: rgba(40, 70, 130, 0.14); mix-blend-mode: multiply; }}
        .desat {{ background: rgba(128, 128, 128, 0.22); mix-blend-mode: saturation; }}
      </style>
      <div id="{SID}-root" data-composition-id="{SID}" data-width="1080" data-height="1920">
        <div class="stage">
{chr(10).join(html)}
        </div>
        <!-- Scene 1 C's after-the-door grade: full through Scene 2 (seamless join), off from Scene 3 -->
        <div class="gr cool" id="{SID}-cool"></div>
        <div class="gr desat" id="{SID}-desat"></div>
        <div class="gr dim" id="{SID}-dim"></div>
      </div>
      <script>
        window.__timelines = window.__timelines || {{}};
        (function () {{
          const P = (id) => document.querySelector('[id="' + id + '"]');
          const tl = gsap.timeline({{ paused: true }});
          const init = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};
          {(chr(10) + "          ").join(tl)}
          {GRADE}
          tl.set({{}}, {{}}, {DUR:.3f});
          window.__timelines["{SID}"] = tl;
        }})();
      </script>
    </template>
  </body>
</html>
'''
    open(os.path.join(VID, 'compositions', f'{SID}.html'), 'w').write(comp)
    index = open(os.path.join(PRJ, 'video-s1test-C', 'index.html')).read()
    index = index.replace('s1test', SID).replace('32.500', f'{DUR:.3f}').replace('33.900', f'{DUR:.3f}')
    index = index.replace('s1 test C', 's2-s3 C')
    open(os.path.join(VID, 'index.html'), 'w').write(index)
    for f in ('hyperframes.json', 'package.json'):
        shutil.copyfile(os.path.join(PRJ, 'video', f), os.path.join(VID, f))
    json.dump(dict(id=os.path.basename(VID), name=os.path.basename(VID), createdAt='2026-11-04T00:00:00.000Z'),
              open(os.path.join(VID, 'meta.json'), 'w'))
    json.dump(shots, open(os.path.join(HERE, (('s2-C6-shots.json' if os.environ.get('S1BASE') == 'C6' else 's2-C5-shots.json') if C5 else 's2-s3-C-shots.json')), 'w'), indent=1, default=str)

if __name__ == '__main__':
    main()
