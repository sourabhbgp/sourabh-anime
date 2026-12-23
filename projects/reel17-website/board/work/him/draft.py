import json,shutil,sys; sys.path.insert(0,'projects/reel17-website/board/work/him'); from fmt import FORMAT
H='projects/reel17-website/board/work/him/'
T=[(0,'S1-02'),(102,'S1-02b'),(119,'S1-03'),(205,'S1-04'),(306,'S1-05'),(387,'S1-05b'),(455,'S1-05'),(496,'S1-06'),(588,'S1-07'),(664,'S1-02'),(675,'S1-02b')]
for i in {b for _,b in T}: shutil.copy(H+f'../{i}-him.png',H+f'layers/{i}.png')
fr=[]
for f in range(684):
    p=[b for a,b in T if a<=f][-1]
    fr.append(dict(f=f,pose=p,him=dict(x=0,y=0,scale=1,pivot=[757,730]),room_push=1.0,layers=[dict(file=f'layers/{p}.png',x=0,y=0,scale=1,opacity=1)]))
json.dump(dict(format=FORMAT,status='draft',canvas=[1080,1920],fps=30,frame_count=684,frames=fr),open(H+'frames.json','w'),indent=0)
