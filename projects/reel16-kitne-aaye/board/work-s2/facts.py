"""Stage sheet of scene 2 in words: pasted into every prompt, so who sits where and who wears what never drifts."""
import json,sys,os
B='projects/reel16-kitne-aaye/board/'; F=B+'frames/'; W=B+'work-s2/'
STYLE=("Same TV-anime drawing as the attached pictures: clean dark ink outline of even weight, flat cel colour, one or two shade tones, simplified detail. Not painterly, not 3D, not photo-real. No text, no letters, no numbers, no logo, no watermark anywhere. ")
MUMMY=("MUMMY is the woman of the attached sheet: an adult of about 38 to 40, face a little long, fuller jaw, realistic eye size, small dark red bindi, red sindoor in the parting, small gold round earrings, black bead chain with three gold beads, dark hair with grey strands at both temples and loose flyaway hairs, one thick braid over her LEFT shoulder (picture right when she faces us), soft plum cotton saree with a narrow cream border over her left shoulder, mustard short-sleeved blouse, one pair of thin gold bangles on each wrist. She is rested, lively and funny, never tired, never saintly, never sad. ")
PAPA=("PAPA is the man of the attached sheet: about 45, curly dark hair combed back, grey temples, thin rectangular glasses, thick dark moustache, smile lines, plain blue-grey kurta with the sleeves rolled to the elbow, dark trousers, barefoot, brown leather watch on his LEFT wrist only. ")
SIS=("THE SISTER is the 8 year old girl of the attached sheet: round face, dark brown eyes, neat dark plait with a mustard ribbon, blue frock with small pale flowers, grey leggings. No bat and no ball in her hands. ")
BOY=("THE BOY is the attached lead, same face and same spiky black hair, about 18, slim, navy t-shirt with mustard collar and mustard cuffs, dark jeans, grey socks. His RIGHT eye (picture left when he faces us or faces picture right) is GOLD, his left eye is dark brown. ")
CUP=("THE CUP is the attached cream enamel cup with a thin shiny steel rim, full of milky chai, one round handle pointing to picture RIGHT, and one small dark chip just under the rim, to the left of the handle, on the side facing us. There is only one cup. NO STEAM anywhere in the drawing. ")
HANDS=("Every hand has exactly five fingers with the thumb on the correct side and is joined to its own arm and shoulder; nobody has a third hand. ")
def job(id,prompt,refs,aspect='9:16',**k):
    out=W+id+'.png'; d={'jobs':[dict(id=id,prompt=prompt,out=out,refs=refs,aspect=aspect,**k)]}
    p='/Users/sourabh/Desktop/sourabh-anime/'+W+'jobs-'+id+'.json'; json.dump(d,open(p,'w'),indent=1); print(p)
