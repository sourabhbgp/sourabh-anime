import json, os, shutil, sys
B='board/frames'; V='video/r14/art'; A='art/r14/s8'
M={ # id: (source, note)
 'S8-01a': ('comp/m1A.png','r14 S8 LIFT, drawing A (f0-11): her right forearm reaches down into the open trunk, hand hidden behind the rim; in-place edit on plate S8-01b, tone-matched paste'),
 'S8-01i1':('comp/m1i1.png','r14 S8 LIFT, in-between 1 (f12-15): the hand rises above the packed things, the pair half out, hanging from two hooked fingers'),
 'S8-01i2':('comp/m1i2.png','r14 S8 LIFT, in-between 2 (f16-20): the pair clear of the trunk, hanging steeply, dust falling'),
 'S8-01b': ('norm/k1B2.png','r14 S8 LIFT, key B = plate (f21-53 hold): the pair hangs from her index and middle fingers in the heels against the plain lid; shoe 1.10x her hand'),
 'S8-03a': ('comp/m3a.png','r14 S8 SET, drawing A (f150-161): her right hand sets the pair down at the S2-04 spot, two fingers in the heels, near heel a finger out of parallel'),
 'S8-03b': ('comp/m3b.png','r14 S8 SET, fingers out (f162-167): the hand lifts just off the heels'),
 'S8-03n': ('comp/m3n.png','r14 S8 SET, the nudge (f168-176): one fingertip pushes the near heel so the pair is exactly parallel'),
 'S8-03d': ('comp/m3d.png','r14 S8 SET, hand leaving (f177-185) up and out to the right'),
 'S8-03c': ('norm/k3C.png','r14 S8 SET, key C = plate (f186-233 hold): the pair alone at the S2-04 camera and spot, toes wiped, her slipper and hem at the corner'),
 'S8-04':  ('norm/k042.png','r14 S8 gate redrawn (edit of the old S8-04 camera) from S0-mummy68-lost: bun half fallen, pallu off her left shoulder, left hand worrying the pallu edge, eyes past the boys down the lane, red bump with scab; mouth closed'),
 'S8-04-a':('comp/m04a.png','r14 S8-04 mouth "aa" (lip flap), pasted on the new S8-04 only in the mouth box'),
 'S8-04-o':('comp/m04o-v2.png','r14 S8-04 mouth "o" (lip flap), pasted on the new S8-04 only in the mouth box'),
 'S8-02a': ('comp/S8-02a.png','r14 S8 POLISH, key A = plate (f54-?; rubs on threes): left hand inside the shoe like a mitten, right fist with her pallu end on the (dusty) toe, head bowed, humming smile'),
 'S8-02i': ('comp/S8-02i.png','r14 S8 POLISH, rub in-between: fist halfway back along the shoe'),
 'S8-02b': ('comp/S8-02b.png','r14 S8 POLISH, rub pose B: fist back at the heel, the dusty toe shows'),
 'S8-02c': ('comp/S8-02c.png','r14 S8 POLISH, key C (f108-149 hold): toe clean with one shine, fist resting at the heel, head level, eyes open and bright on the open doorway, child-like closed smile'),
 'S8-02c-bl':('comp/S8-02c-bl.png','r14 S8 POLISH, blink (f102-107) on key C, eyes only: the head lift from A to C happens inside it'),
}
ids=sys.argv[1:] or list(M)
for i in ids:
    src,note=M[i]; src=os.path.join(A,src)
    assert os.path.exists(src), src
    json.dump({"by":"art-r14-s8","note":note,"source":"Codex image_gen, in-place edit on the shot's locked plate"},open(f'{B}/{i}.json','w'))
    shutil.copy(src,f'{B}/.{i}.tmp.png'); os.replace(f'{B}/.{i}.tmp.png',f'{B}/{i}.png')
    shutil.copy(src,f'{V}/.{i}.tmp.png'); os.replace(f'{V}/.{i}.tmp.png',f'{V}/{i}.png')
    print('installed',i)
