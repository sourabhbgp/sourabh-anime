"""03: in-between faces and the hand drawing back. Run from projects/reel16-kitne-aaye"""
import pickle,cv2,numpy as np,json,os
R='/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/'; W=R+'video/s1r2/workA/'; REL='projects/reel16-kitne-aaye/video/s1r2/workA/'
L=pickle.load(open(R+'video/s1/workA/L03.pkl','rb')); Q=pickle.load(open(R+'video/s1/workR2/layers.pkl','rb')); raw=cv2.imread(R+'board/frames/S1-03.png').astype(np.float32)
def put(im,*ds):
    o=im.copy()
    for d in ds: x,y,X,Y=d['box']; m=d['m'][:,:,None]; o[y:Y,x:X]=o[y:Y,x:X]*(1-m)+d['img']*m
    return o
def crop(n,im,b): x,y,X,Y=b; cv2.imwrite(W+f'in/{n}.png',cv2.resize(im[y:Y,x:X].clip(0,255).astype(np.uint8),(1254,1254),interpolation=cv2.INTER_LANCZOS4))
FB=(170,430,570,830); HB=(270,1040,690,1460)
crop('f-grin',put(L['base'],L['b3_A']),FB); crop('f-stop',put(L['base'],L['B_ey'],L['A_mo']),FB); crop('f-down',put(L['base'],Q['03_mouth']),FB); crop('f-up',put(L['base'],Q['03_mouth'],Q['03_eyes_up']),FB); crop('f-hurt',L['base'],FB); crop('hand0',raw,HB)
J=[]
def j(i,refs,p): J.append(dict(id='r2A-'+i,out=REL+f'out/{i}.png',aspect='1:1',prompt=p,refs=[REL+f'in/{r}.png' for r in refs]))
LOCK="every line of the head, hair, ears, nose, jaw, cheek outline, neck, clothes and background stays at exactly the same place and size, same crop, same flat cel colours, same ink line weight. Do not move, turn or zoom anything. Dry eyes, no tears, no red, no blush, no text. "
BOY="a boy of 18 with spiky black hair; his picture-left eye is golden yellow and his picture-right eye is dark brown, keep these two colours. "
j('03-IB',['f-grin','f-stop'],"Edit image 1, a crop of a 2D anime film frame: "+BOY+"Image 2 is a later drawing of the same held shot. Draw the in-between drawing that lies exactly halfway between image 1 and image 2. "+LOCK+"Change ONLY the eyebrows and the eyelids of image 1: both eyebrows halfway down between the high happy arches of image 1 and the lower slanted brows of image 2, the upper lids halfway between the two. The irises look in the same direction as in both images. The open smile stays exactly as it is.")
j('03-EM',['f-down','f-up'],"Edit image 1, a crop of a 2D anime film frame: "+BOY+"Image 2 is a later drawing of the same held shot: he has lifted his eyes. Draw the in-between drawing exactly halfway. "+LOCK+"Change ONLY the eyes: both irises halfway between their place in image 1 (looking down at the table) and in image 2 (looking to the picture right and a little up), upper lids halfway. Eyebrows and the small closed smile stay exactly as they are.")
HL=("Edit image 1, a crop of a 2D anime film frame, the next drawing of the same held animation shot. The boy kneels behind a low wooden table and his right arm comes from the navy sleeve with the yellow band; his hand lies flat, fingers spread, on the corner of a lined test sheet. "
 "The sheet, its written lines, the table, the navy sleeve with its yellow band, the elbow and the upper arm stay at exactly the same place and size, same crop, same flat cel colours, same ink line weight. Do not move or zoom the picture. ")
HE="He stops showing the sheet: he has drawn his hand back, away from us and off the sheet, about a hand's width towards the picture top, so it now rests on the bare brown wood just behind the sheet's far edge, close below his elbow, and his fingers have folded in: a loose, soft, half closed hand lying on the wood, knuckles towards us, four fingers curled under side by side with the thumb resting beside the index finger on the picture left, not a hard fist, not tense. Where the hand lay before, the sheet is complete: plain cream paper, its straight far edge and left margin line, blue written lines continue. The hand is a natural size, not bigger than before. Exactly four fingers and one thumb. No text, no other change."
j('03-H3a',['hand0'],HL+HE); j('03-H3b',['hand0'],HL+HE)
json.dump(dict(jobs=J),open(W+'jobs-1.json','w'),indent=1)
