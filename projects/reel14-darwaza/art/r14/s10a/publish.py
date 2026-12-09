import json, os, shutil
O = 'art/r14/s10a/out/'
N = 'r14 lost-A (S0-mummy68-lost): '
BOARD = {
 'S10-04': 'fresh redraw: half rising from the chair, right hand on the arm, left hand twisting the pallu; bright child-like eyes on the hall door; bruise',
 'S10-09a': 'fresh redraw: joy, eyes low at his chest (the child she expects), head tilted too far, open delighted smile',
 'S10-09i': 'features only on 09a (head locked): eyes rising, smile fading, lips closed',
 'S10-09b': 'features only on 09a (head locked): polite closed smile, brows puzzled, eyes up landing a little past him',
 'S10-11a': 'her redrawn fresh; the set and Beta are the approved 11a pixels (masked back); eyes past him, hand on the pallu',
 'S10-11b': 'edit of new 11a: right hand out flat, palm down at his belt (itna sa), eyes on her hand, soft laugh; Beta = approved 11b pixels',
 'S10-11-a1': 'arm in-between 1 of 3 on the new 11a plate (arm region only)',
 'S10-11-a2': 'arm in-between 2 of 3 on the new 11a plate (arm region only)',
 'S10-11-a3': 'arm in-between 3 of 3 on the new 11a plate (arm region only)',
 'S10-11-h1': 'new 11a + his approved h1 head (his head box copied, unchanged)',
 'S10-11-h2': 'new 11a + his approved h2 head (his head box copied, unchanged)',
 'S10-12a': 'fresh redraw: scolds the bell, eyes to the door frame not him, finger up loosely, blouse on both shoulders',
 'S10-12a-f1': 'finger drop 1 of 3 on the 12a plate (hand region only)',
 'S10-12a-f2': 'finger drop 2 of 3 on the 12a plate (hand region only)',
 'S10-12a-f3': 'finger drop 3 of 3: hand down on the pallu edge (hand region only)',
 'S10-12b-n': 'features only on f3 (head locked): eyes lowered to the lane, shy closed smile',
 'S10-12b': 'same drawing as 12b-n (the build uses 12b-n; 12b kept in step)',
}
MOUTHS = [f'{b}-{k}' for b in ('S10-04', 'S10-09b', 'S10-11b', 'S10-12a', 'S10-12b') for k in 'ao']
os.makedirs('video/r14/art', exist_ok=True)
for i, note in BOARD.items():
    json.dump({'note': N + note, 'status': 'needs_approval', 'by': 'art-r14-s10-lost-A', 'source': 'Codex'}, open(f'board/frames/{i}.json', 'w'))
    t = f'board/frames/.{i}.tmp.png'; shutil.copyfile(O + i + '.png', t); os.replace(t, f'board/frames/{i}.png')
for i in list(BOARD) + MOUTHS:
    t = f'video/r14/art/.{i}.tmp.png'; shutil.copyfile(O + i + '.png', t); os.replace(t, f'video/r14/art/{i}.png')
print('board', len(BOARD), 'video', len(BOARD) + len(MOUTHS))
