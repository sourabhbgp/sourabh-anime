"""Fix round 1: new stills under new names (<id>-r1), 2x Real-ESRGAN, konte slots switched to them; the two nod
slots removed (nod left out). Unchanged stills keep their frames."""
import json, os, subprocess
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board')
ESR = os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan'); MOD = os.path.expanduser('~/tools/realesrgan/models')
CH = {  # old frame id -> (1x source, what changed)
 'S2-E1-turnhalf': ('E1-turnhalf', 'resting hand removed from the table (A1); near eye brown (B2)'),
 'S2-E1-turn': ('E1-turn', 'resting hand removed (A1); visible eye brown (B2)'),
 'S2-E1-badhiya': ('E1-badhiya', 'resting hand removed (A1); visible eye brown (B2)'),
 'S2-E2-armlow': ('E2-armlow', 'table edge cleaned (B1)'), 'S2-E2-armmid1': ('E2-armmid1', 'ghost fingers and rug stroke removed (B1)'),
 'S2-E2-armmid2': ('E2-armmid2', 'ghost fingers removed (B1)'), 'S2-E2-thumb': ('E2-thumb', 'ghost fingers removed (B1)'),
 'S2-E2-blink': ('E2-blink', 'ghost fingers removed (B1)'),
 'S2-E3-base': ('E3-base', 'night grade (B4); ghost fingers (B1); belt hem (C)'),
 'S2-E3-papa-chin': ('E3-papa-chin', 'night grade (B4); ghost fingers (B1); belt hem (C)'),
 'S2-E3-papa-smile': ('E3-papa-smile', 'night grade (B4); ghost fingers (B1); belt hem (C)'),
 'S2-E3-exit1': ('E3-exit1', 'almirah behind him kept as the hold has it (B3); night grade; ghost fingers'),
 'S2-E3-exit2': ('E3-exit2', 'almirah kept as the hold has it (B3); night grade; ghost fingers'),
 'S2-H-thumb-up': ('H-thumb-up', 'night grade (B4); ghost fingers (B1)'), 'S2-H-down1': ('H-down1', 'night grade; ghost fingers'),
 'S2-H-down2': ('H-down2', 'night grade; ghost fingers'), 'S2-H-down3': ('H-down3', 'night grade; ghost fingers'),
 'S2-H-down4': ('H-down4', 'night grade; ghost fingers'),
 'S2-H-blink': ('H-blink', 'rebuilt: H-down4 with only eyes and brows closed, shawl intact (A2)'),
 'S2-H-eyes-plate': ('H-eyes-plate', 'night grade; ghost fingers'),
 'S2-H-push1': ('H-push1', 'new: hand at the far rim, plate not moved yet'),
 'S2-H-push2': ('H-push2', 'new: plate pushed half (38 px, 2.3 % of height)'),
 'S2-H-push3': ('H-push3', 'new: plate pushed a hand width (75 px, 4.5 % of height), hand at the far rim'),
}
DROP = {'S2-E1-nod', 'S2-E2-nod'}
p = 'konte.json'; raw = open(p, encoding='utf-8').read(); k = json.loads(raw)
for c in k['cuts']:
    if c['id'] not in ('S2-E1', 'S2-E2', 'S2-E3', 'S2-H'):
        continue
    new = []
    for pn in c['panels']:
        fid = pn['img'][len('frames/'):-4]
        if fid in DROP:
            continue
        if fid in CH:
            pn = dict(pn, img=f'frames/{fid}-r1.png', note=pn['note'] + f' Fix round 1: {CH[fid][1]}.')
        new.append(pn)
    c['panels'] = new
os.makedirs('work-s2v5/x2r1', exist_ok=True)
for fid, (src, what) in CH.items():
    x2 = f'work-s2v5/x2r1/{fid}-r1.png'
    subprocess.run([ESR, '-i', f'work-s2v5/out-r1/{src}.png', '-o', x2, '-m', MOD, '-n', 'realesr-animevideov3', '-s', '2'],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    json.dump({'by': 's2v5-frames-artist', 'note': f'Fix round 1 of {fid}: {what}', 'source': 'composite on the master, 2x'},
              open(f'frames/{fid}-r1.json', 'w'))
    os.replace(x2, f'frames/.{fid}-r1.tmp.png'); os.replace(f'frames/.{fid}-r1.tmp.png', f'frames/{fid}-r1.png')
open('.konte.tmp', 'w', encoding='utf-8').write(json.dumps(k, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
os.replace('.konte.tmp', p)
print('placed', len(CH))
