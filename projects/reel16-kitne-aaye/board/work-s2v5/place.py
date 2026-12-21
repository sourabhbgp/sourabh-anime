"""Place the scene 2 v5 stills: 2x Real-ESRGAN (realesr-animevideov3, deterministic, so locked pixels stay locked),
slots in konte.json (cuts S2-E1, S2-E2, S2-E3, S2-H), pictures into frames/ by tmp + rename with a note json first."""
import json, os, subprocess, datetime
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board')
ESR = os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan')
MOD = os.path.expanduser('~/tools/realesrgan/models')
SPEC = 'Spec: director/PLAN-S2-V5.md'
# (frame id, source in work-s2v5, plain name, scene time and what it is)
CUTS = {
 'S2-E1': (5.45, [
  ('S2-view-2x', '../frames/S2-view.png', 'The empty fixed view, 2x', 'The approved empty hall view upscaled 2x (the master below is redrawn from it).'),
  ('S2-E1-pick', 'out/E1-pick.png', 'Last bite from a clean plate', '0.00 to 0.90. Melt in from scene 1. Plate wiped clean, Papa just home, Mummy knitting.'),
  ('S2-E1-bitemid', 'out/E1-bitemid.png', 'Hand comes up', '0.90 to 1.10. In-between.'),
  ('S2-E1-bite', 'out/E1-bite.png', 'The last bite', '1.10 to 1.30.'),
  ('S2-E1-master', 'out/E1-master.png', 'Evening 1 master', 'The master: every later still is this picture with only named parts changed. Chewing: alternate with S2-E1-chew 1.30 to 3.05.'),
  ('S2-E1-chew', 'out/E1-chew.png', 'He chews', '1.30 to 3.05, alternating with the master.'),
  ('S2-E1-papa-talk', 'out/E1-papa-talk.png', 'Papa asks', 'Papa mouth open: "Aur, taiyaari kaisi chal rahi hai?" 1.25 to 3.25 (lip flap with S2-E1-master face).'),
  ('S2-E1-turnhalf', 'out/E1-turnhalf.png', 'He turns', '3.05 to 3.25, and again 4.85 to 5.05 turning back.'),
  ('S2-E1-turn', 'out/E1-turn.png', 'Thumb up, small smile', '3.25 to 4.85. Profile to Papa, closed smile.'),
  ('S2-E1-badhiya', 'out/E1-badhiya.png', 'Badhiya, Papa', '3.45 to 4.25, lip flap with S2-E1-turn.'),
  ('S2-E1-nod', 'out/E1-nod.png', 'Papa nods', '4.45, a few frames.'),
 ]),
 'S2-E2': (3.10, [
  ('S2-E2-base', 'out/E2-base.png', 'Evening 2', '5.45 to 7.35. Melt in. Striped shirt, half-eaten plate, longer knitting, deep blue.'),
  ('S2-E2-papa-talk', 'out/E2-papa-talk.png', 'Aur, taiyaari?', '6.50 to 7.30, lip flap with S2-E2-base.'),
  ('S2-E2-armlow', 'out/E2-armlow.png', 'Arm starts up', '7.35. In-between.'),
  ('S2-E2-armmid1', 'out/E2-armmid1.png', 'Arm rising', '7.42. In-between.'),
  ('S2-E2-armmid2', 'out/E2-armmid2.png', 'Arm almost up', '7.50. In-between.'),
  ('S2-E2-thumb', 'out/E2-thumb.png', 'Only the thumb answers', '7.60 to 8.55. Eyes stay on the book.'),
  ('S2-E2-nod', 'out/E2-nod.png', 'Papa nods', '7.90.'),
  ('S2-E2-blink', 'out/E2-blink.png', 'One blink', '8.20.'),
 ]),
 'S2-E3': (3.10, [
  ('S2-E3-base', 'out/E3-base.png', 'Evening 3, thumb already up', '8.55 to 9.75. Melt in; the thumb is the same drawing as evening 2, so it stays up through the melt. Sweater, full plate, shawl, night.'),
  ('S2-E3-papa-chin', 'out/E3-papa-chin.png', 'Papa lifts his chin', '9.75 to 10.45. The question without words.'),
  ('S2-E3-papa-smile', 'out/E3-papa-smile.png', 'Papa is pleased', '10.50 to 11.00. Small nod.'),
  ('S2-E3-exit1', 'out/E3-exit1.png', 'Papa goes', '11.00 to 11.35.'),
  ('S2-E3-exit2', 'out/E3-exit2.png', 'Papa almost gone', '11.35 to 11.65.'),
 ]),
 'S2-H': (5.25, [
  ('S2-H-thumb-up', 'out/H-thumb-up.png', 'Thumb up, nobody there', '11.65 to 12.55. The picture of the scene.'),
  ('S2-H-down1', 'out/H-down1.png', 'Thumb comes down 1', '12.55. Camera comes down with it.'),
  ('S2-H-down2', 'out/H-down2.png', 'Thumb comes down 2', '12.80.'),
  ('S2-H-down3', 'out/H-down3.png', 'Thumb comes down 3', '13.10.'),
  ('S2-H-down4', 'out/H-down4.png', 'Hand on the table', '13.35 to 13.55, beside the plate.'),
  ('S2-H-blink', 'out/H-blink.png', 'Blink', '13.70; under it the eyes go to the plate.'),
  ('S2-H-eyes-plate', 'out/H-eyes-plate.png', 'Eyes on the plate', '13.75 to 14.05.'),
  ('S2-H-push1', 'out/H-push1.png', 'Fingers on the rim', '14.05 to 14.30.'),
  ('S2-H-push2', 'out/H-push2.png', 'He pushes the plate', '14.30 to 14.55.'),
  ('S2-H-push3', 'out/H-push3.png', 'Plate pushed away, eyes on the food', '14.55 to 16.90. Breath at 16.0. Last frame for scene 3.'),
 ]),
}
os.makedirs('work-s2v5/x2', exist_ok=True)
# 1. konte slots
p = 'konte.json'; raw = open(p, encoding='utf-8').read(); k = json.loads(raw)
k['cuts'] = [c for c in k['cuts'] if c['id'] not in CUTS]
for cid, (secs, rows) in CUTS.items():
    k['cuts'].append({'id': cid, 'secs': secs, 'panels': [
        {'img': f'frames/{fid}.png', 'name': name, 'note': f'{note} {SPEC}'} for fid, src, name, note in rows]})
open('.konte.tmp', 'w', encoding='utf-8').write(json.dumps(k, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
os.replace('.konte.tmp', p)
# 2. pictures
for cid, (secs, rows) in CUTS.items():
    for fid, src, name, note in rows:
        srcp = src if src.startswith('../') else f'work-s2v5/{src}'
        srcp = os.path.normpath(os.path.join('work-s2v5', src)) if src.startswith('../') else srcp
        x2 = f'work-s2v5/x2/{fid}.png'
        subprocess.run([ESR, '-i', srcp, '-o', x2, '-m', MOD, '-n', 'realesr-animevideov3', '-s', '2'], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        json.dump({'by': 's2v5-frames-artist', 'note': f'{name}. {note}', 'source': 'Codex image_gen edits composited on one master, 2x'},
                  open(f'frames/{fid}.json', 'w'))
        tmp = f'frames/.{fid}.tmp.png'
        os.replace(x2, tmp); os.replace(tmp, f'frames/{fid}.png')
        print(fid)
json.dump({'agent': 's2v5-frames-artist', 'doing': 'scene 2 v5 stills placed, report next',
           'at': datetime.datetime.now().astimezone().isoformat(timespec='seconds')}, open('studio/agents/s2v5-frames-artist.json', 'w'))
