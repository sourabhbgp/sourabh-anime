import sys; sys.path.insert(0,'video/s1r7/workB'); from guides import *
J=[]; a=lambda i,refs,p:J.append(dict(id='b7-'+i,out=Q+f'out/{i}.png',aspect='1:1',refs=refs,prompt=p))
t="Image 1 is a finished 2D anime film frame: a boy kneels on a rug, seen from the front, his hands %s and empty. The LITTLE finger of each hand is only a thin sliver under the ring finger. Image 2 is a drawing of the same hands a moment %s, it shows how a full little finger looks. Draw only the little finger of each hand new: a full finger, a little shorter and thinner than the ring finger, directly below it, bent in the same way, with its own nail and ink outline, joining the lower edge of the palm. All other fingers, the thumbs, palms, wrists and arms stay exactly where they are."
a('mn',[Q6+'in/hm-sq.png',Q+'out/o2.png'],t%('open','earlier')+CNT); a('e1n',[Q6+'out/e1.png',Q+'out/e2n.png'],t%('slightly closed','later')+CNT)
json.dump(dict(jobs=J),open(W7+'jobs-3.json','w'),indent=1)
