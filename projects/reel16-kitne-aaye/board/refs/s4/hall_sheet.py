import os,json
from PIL import Image
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board')
V=['v1-t1c','v2-t1b','v3-t1']; g=22; c=Image.new('RGB',(941*3+2*g,1672),(224,222,222))
for i,v in enumerate(V):
    a=Image.open(f'refs/s4/{v}.png').convert('RGB').resize((941,1672),Image.LANCZOS); a.save(f'refs/s4/S4-hall-dusk-v{i+1}.png'); c.paste(a,(i*(941+g),0))
c.save('refs/s4/S4-hall-dusk.png'); c.resize((1430,836)).save('/private/tmp/claude-501/s/297108560245/scratchpad/hall.png')
