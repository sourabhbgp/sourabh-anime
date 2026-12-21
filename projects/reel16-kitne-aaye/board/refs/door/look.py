import sys
from PIL import Image
S='/private/tmp/claude-501/s/124437612513/scratchpad/'
n=sys.argv[2:]; c=min(4,len(n)); r=(len(n)+c-1)//c; w=2000//c
W=Image.new('RGB',(2000,r*w))
for i,k in enumerate(n):
    q=Image.open(k if '.' in k else k+'.png').convert('RGB'); q.thumbnail((w-6,w-6)); W.paste(q,((i%c)*w,(i//c)*w))
W.save(S+sys.argv[1])
