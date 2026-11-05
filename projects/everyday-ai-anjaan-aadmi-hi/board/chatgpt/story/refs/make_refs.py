from PIL import Image
import shutil, os
M = '/Users/sourabh/Desktop/sourabh-anime/'
P = '/Users/sourabh/Desktop/sourabh-anime-reel09/projects/everyday-ai-anjaan-aadmi-hi/'
R = P + 'board/chatgpt/story/refs/'
shutil.copy(M + 'brand/characters/lead/master-face-phase2.png', R + '1-son-face.png')
shutil.copy(M + 'lab/lead-phase2/dataset/36.png', R + '2-son-tired-bored.png')
shutil.copy(M + 'lab/lead-phase2/dataset/26.png', R + '3-son-sulky-side-glance.png')
f = Image.open(P + 'media/art/refs/50k-frame-37s.png').convert('RGB')
f.save(R + '4-style-night-desk.png')
c = f.crop((0, 770, 135, 965))
c.resize((c.width * 3, c.height * 3), Image.LANCZOS).save(R + '5a-mother-monitor.png')
Image.open(M + 'projects/everyday-ai-mummy-birthday-hi/media/art/grid03.png').convert('RGB').crop((0, 0, 464, 824)).save(R + '5b-mother-panel.png')
Image.open(M + 'brand/characters/family-sheet-papa.png').convert('RGB').crop((0, 20, 392, 990)).save(R + '6-father.png')
for n in sorted(os.listdir(R)):
    print(n, os.path.getsize(R + n))
